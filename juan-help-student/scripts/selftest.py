#!/usr/bin/env python3
"""Known-error regression tests for the deterministic scripts.

Run: python scripts/selftest.py
Core tests use only the standard library. Optional XLSX/PPTX round-trip checks
use openpyxl/python-pptx when already installed; absence is a visible skip, not
a package failure.
"""
from __future__ import annotations

import copy
import importlib.util
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import audit_artifacts as audit  # noqa: E402
import build_chat  # noqa: E402


def valid_ledger() -> dict:
    return {
        "schema_version": "1.0",
        "task": {
            "task_id": "T-TEST", "mode": "document-analysis", "tier": "standard", "status": "partial",
            "goal": "虚构测试", "audience": "测试者", "scope_include": ["M-001"], "scope_exclude": [],
            "deliverables": ["结构地图"], "assumptions": [], "open_decisions": [], "confirmations": [],
        },
        "materials": [{
            "material_id": "M-001", "title": "虚构材料", "source_type": "user_paste", "format": "text",
            "version": "test", "supply_status": "provided", "read_status": "read", "version_status": "confirmed",
            "parse_status": "text_ok", "visibility_scope": "第1段", "locator": "P-01", "privacy_status": "none",
        }],
        "evidence": [{
            "evidence_id": "EV-001", "material_id": "M-001",
            "source_meta": {"kind": "user_paste", "title": "虚构材料"},
            "locator": "第1段", "excerpt_or_paraphrase": "这是虚构测试文本。", "relation": "original_statement",
            "e_grade": "E1", "ai_mark": None, "observed": ["已读"], "missing": [], "conflict": None,
            "parse_status": "clear", "limits": ["仅测试"], "checked_at": "2026-12-21",
        }],
        "claims": [{
            "claim_id": "C-001", "claim_text": "材料含虚构测试文本", "strength": "确定",
            "evidence_ids": ["EV-001"], "e_grade": "E1", "relation_summary": "原文陈述",
            "counterevidence_limits": ["仅测试"], "used_as_certain": True, "deliverable_locations": ["test"],
        }],
        "receipt": {
            "receipt_id": "RC-TEST", "task_id": "T-TEST", "mode": "document-analysis", "tier": "standard",
            "delivery_status": "partial", "scope_summary": "仅虚构测试",
            "materials_covered": [{"ref": "M-001", "note": "第1段"}],
            "materials_uncovered": [{"ref": "附件", "note": "未提供"}],
            "evidence_summary": {"E1": 1, "E2": 0, "E3": 0, "NA": 0},
            "ai_marks": {"count": 0, "locations": []},
            "checked": [{"item": "字段", "result": "pass", "method": "model", "evidence": "测试"}],
            "unchecked": [{"item": "事实", "reason": "虚构测试", "impact": "不适用现实"}],
            "host_capabilities_observed": [], "assumptions": ["仅测试"], "open_items": ["附件缺失"],
            "artifacts": [{"path_or_title": "test", "type": "markdown", "verified": True}],
            "check_executor": "unittest", "checked_at": "2026-12-21T00:00:00+08:00",
        },
    }


class TextAuditTests(unittest.TestCase):
    def test_clean_pair_passes(self):
        old = "样本 25% 的数值由 [1] 支持，该差异显著（作者，2024）。"
        new = "样本 25% 的数值由 [1] 支持，该差异显著（作者，2024）。"
        res = audit.check_text_pair(old, new, {"protected_literals": ["显著", "25%"]})
        self.assertTrue(res["ok"], res)

    def test_protected_literal_removed(self):
        res = audit.check_text_pair("结果显著，样本 25%。", "结果较明显，样本 25%。", {"protected_literals": ["显著"]})
        self.assertFalse(res["ok"])
        self.assertIn("PROTECTED_LITERAL_COUNT_CHANGED", [v["code"] for v in res["violations"]])

    def test_numeric_change_flag(self):
        res = audit.check_text_pair("样本 25%，见 [1]。", "样本 52%，见 [1]。")
        self.assertFalse(res["ok"])
        self.assertIn("NUMERIC_TOKENS_CHANGED", [v["code"] for v in res["violations"]])

    def test_numeric_swap_same_multiset_flagged(self):
        res = audit.check_text_pair("甲为 100，乙为 120。", "甲为 120，乙为 100。")
        self.assertFalse(res["ok"])
        self.assertIn("NUMERIC_ORDER_CHANGED", [v["code"] for v in res["violations"]])

    def test_numeric_sign_change_flagged(self):
        res = audit.check_text_pair("相关系数为 -0.18。", "相关系数为 0.18。")
        self.assertFalse(res["ok"])
        self.assertIn("NUMERIC_TOKENS_CHANGED", [v["code"] for v in res["violations"]])

    def test_citation_change_flag(self):
        res = audit.check_text_pair("论点见 [1]（Smith, 2020）。", "论点见 [2]（Smith, 2020）。")
        self.assertFalse(res["ok"])
        self.assertIn("CITATION_MARKERS_CHANGED", [v["code"] for v in res["violations"]])

    def test_forbidden_addition_flag(self):
        res = audit.check_text_pair("原句。", "原句。此外首次实验。", {"forbidden_additions": ["首次实验"]})
        self.assertFalse(res["ok"])
        self.assertIn("FORBIDDEN_ADDITION", [v["code"] for v in res["violations"]])

    def test_chinese_author_year_citation_change_flagged(self):
        res = audit.check_text_pair("（张三，2024）认为结果稳定。", "（李四，2024）认为结果稳定。")
        self.assertIn("CITATION_MARKERS_CHANGED", [v["code"] for v in res["violations"]])

    def test_leading_decimal_change_flagged(self):
        res = audit.check_text_pair("p<.05，d=.25。", "p<.01，d=.75。")
        self.assertIn("NUMERIC_TOKENS_CHANGED", [v["code"] for v in res["violations"]])


class LedgerTests(unittest.TestCase):
    def test_valid_ledger_passes(self):
        res = audit.check_ledger(valid_ledger())
        self.assertTrue(res["ok"], res)

    def test_unknown_time_and_unreported_mark_count_accepted(self):
        data = valid_ledger()
        data["receipt"]["checked_at"] = None
        data["receipt"]["ai_marks"] = {"count": None, "locations": ["Q1 题块"]}
        res = audit.check_ledger(data)
        self.assertTrue(res["ok"], res)

    def test_missing_evidence_locator_field(self):
        data = valid_ledger()
        del data["evidence"][0]["locator"]
        res = audit.check_ledger(data)
        self.assertFalse(res["ok"])
        self.assertIn("FIELD_MISSING", [v["code"] for v in res["violations"]])

    def test_e1_empty_locator(self):
        data = valid_ledger()
        data["evidence"][0]["locator"] = None
        res = audit.check_ledger(data)
        self.assertIn("EVIDENCE_LOCATOR_EMPTY", [v["code"] for v in res["violations"]])

    def test_e3_used_as_certain(self):
        data = valid_ledger()
        data["claims"][0]["e_grade"] = "E3"
        data["claims"][0]["used_as_certain"] = True
        res = audit.check_ledger(data)
        self.assertIn("E3_USED_AS_CERTAIN", [v["code"] for v in res["violations"]])

    def test_dangling_evidence_reference(self):
        data = valid_ledger()
        data["claims"][0]["evidence_ids"] = ["EV-NOPE"]
        res = audit.check_ledger(data)
        self.assertIn("DANGLING_EVIDENCE_REF", [v["code"] for v in res["violations"]])

    def test_missing_receipt_field(self):
        data = valid_ledger()
        del data["receipt"]["host_capabilities_observed"]
        res = audit.check_ledger(data)
        self.assertFalse(res["ok"])
        self.assertTrue(any(v["at"] == "receipt.host_capabilities_observed" for v in res["violations"]))

    def test_quick_tier_rejected(self):
        data = valid_ledger()
        data["task"]["tier"] = "quick"
        data["receipt"]["tier"] = "quick"
        res = audit.check_ledger(data)
        self.assertIn("ENUM_INVALID", [v["code"] for v in res["violations"]])

    def test_ai_mark_incomplete(self):
        data = valid_ledger()
        data["evidence"][0]["ai_mark"] = {"ai_kind": "ai_practice", "label_text": "", "scope": "Q1", "knowledge_basis": []}
        res = audit.check_ledger(data)
        self.assertIn("AI_MARK_INCOMPLETE", [v["code"] for v in res["violations"]])

    def test_claim_grade_above_evidence(self):
        data = valid_ledger()
        data["evidence"][0]["e_grade"] = "E3"
        data["claims"][0]["e_grade"] = "E1"
        res = audit.check_ledger(data)
        self.assertIn("CLAIM_GRADE_ABOVE_EVIDENCE", [v["code"] for v in res["violations"]])

    def test_receipt_task_mismatch(self):
        data = valid_ledger()
        data["receipt"]["tier"] = "heavy"
        res = audit.check_ledger(data)
        self.assertIn("RECEIPT_TASK_MISMATCH", [v["code"] for v in res["violations"]])

    def test_placeholder_locator_rejected(self):
        data = valid_ledger()
        data["evidence"][0]["locator"] = "无定位"
        res = audit.check_ledger(data)
        self.assertIn("EVIDENCE_LOCATOR_EMPTY", [v["code"] for v in res["violations"]])

    def test_unopened_source_cannot_support_e1(self):
        data = valid_ledger()
        data["materials"][0]["read_status"] = "unopened"
        res = audit.check_ledger(data)
        self.assertIn("EVIDENCE_SOURCE_UNREADABLE", [v["code"] for v in res["violations"]])

    def test_na_without_evidence_cannot_be_certain(self):
        data = valid_ledger()
        data["claims"][0]["e_grade"] = "NA"
        data["claims"][0]["evidence_ids"] = []
        data["claims"][0]["used_as_certain"] = True
        res = audit.check_ledger(data)
        self.assertIn("NA_USED_AS_CERTAIN", [v["code"] for v in res["violations"]])


class ChatBuildTests(unittest.TestCase):
    def test_generated_chat_is_current(self):
        self.assertEqual((ROOT / "chat-complete.md").read_text(encoding="utf-8"), build_chat.render_chat(ROOT))

    def test_long_session_and_final_gate_are_in_the_generated_chat(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        rendered = build_chat.render_chat(ROOT)
        mode = (ROOT / "modes" / "academic-revision.md").read_text(encoding="utf-8")
        self.assertIn("长会话防漂移", skill)
        self.assertIn("摘要不能冒充全文", rendered)
        self.assertNotIn("紧凑版", rendered)
        self.assertIn("至少要看到共同核心、当前模式卡和本任务关键材料", rendered)
        self.assertIn("若缺的只是与当前任务无关的部分", rendered)
        self.assertIn("记录深度按任务启用，不是第三档", rendered)
        self.assertIn("学术改稿和文献综述始终用完整记录", rendered)
        self.assertIn("当前方案、修改与复核只对该批范围负责", mode)
        self.assertIn("本轮不适用，未改稿", mode)
        self.assertIn("本轮只交方案，原文未改", mode)
        self.assertIn("最终落稿轮在本轮回复正文或本轮实际交付且可取得的最终文件中给出", mode)
        self.assertIn("不得用“重档验收记录”“检查清单”或通用交付回执替代或合并", mode)
        self.assertIn("文件未回读，一致性未核", mode)
        self.assertIn("缺论文主题、对象等必要信息时", (ROOT / "core.md").read_text(encoding="utf-8"))
        self.assertIn("每项必须另有唯一“高风险／中风险／低风险”执行档", mode)
        self.assertIn("不在乎时间", (ROOT / "core.md").read_text(encoding="utf-8"))
        self.assertIn("质量超高的成品", skill)
        self.assertIn("只泛说“做好/给成品/尽快”不升级", skill)
        self.assertIn("学术改稿重档按模式卡给有效四格", skill)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("这次使用重档", readme)
        self.assertIn("成品级质量", readme)
        self.assertIn("小任务不会强制塞满账本", readme)
        self.assertIn("示例不预勾", (ROOT / "templates.md").read_text(encoding="utf-8"))
        self.assertIn("当用户明确限制字数", (ROOT / "core.md").read_text(encoding="utf-8"))
        self.assertIn("Required Notice: Copyright (c) 2026 Juan", rendered)

    def test_chat_edition_does_not_exceed_final_0_4_0_ceiling(self):
        # final 0.4.0 adds final-round status, embedded receipt and licence notice: 64,484 chars / 152,536 bytes / 1,334 lines.
        rendered = build_chat.render_chat(ROOT)
        self.assertLessEqual(len(rendered), 64484)
        self.assertLessEqual(len(rendered.encode("utf-8")), 152536)
        self.assertLessEqual(len(rendered.splitlines()), 1334)

    def test_future_verified_pack_is_auto_included(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "packs").mkdir()
            (root / "packs" / "README.md").write_text("readme", encoding="utf-8")
            (root / "packs" / "citation-v1.md").write_text("pack", encoding="utf-8")
            sources = build_chat.sources_for(root)
            self.assertEqual(sources[: len(build_chat.BASE_SOURCES)], build_chat.BASE_SOURCES)
            self.assertEqual(sources[-1], "packs/citation-v1.md")
            self.assertEqual(sources.count("packs/README.md"), 1)


class OfficeAuditTests(unittest.TestCase):
    def test_minimal_docx_xml(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "sample.docx"
            with zipfile.ZipFile(p, "w") as zf:
                zf.writestr("[Content_Types].xml", "<Types xmlns='http://schemas.openxmlformats.org/package/2006/content-types'/>")
                zf.writestr("word/document.xml", "<w:document xmlns:w='http://schemas.openxmlformats.org/wordprocessingml/2006/main'><w:body><w:p><w:r><w:t>虚构测试段落</w:t></w:r></w:p><w:tbl><w:tr><w:td/></w:tr></w:tbl></w:body></w:document>")
            res = audit.check_office(p, ["虚构测试段落"])
            self.assertTrue(res["ok"], res)
            self.assertEqual(res["counts"]["paragraphs"], 1)
            self.assertEqual(res["counts"]["tables"], 1)

    def test_corrupt_zip_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "broken.xlsx"
            p.write_bytes(b"not a zip")
            res = audit.check_office(p)
            self.assertFalse(res["ok"])
            self.assertEqual(res["kind"], "xlsx")

    def test_missing_expected_text_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "sample.docx"
            with zipfile.ZipFile(p, "w") as zf:
                zf.writestr("[Content_Types].xml", "<Types/>")
                zf.writestr("word/document.xml", "<w:document xmlns:w='urn:w'><w:body><w:p><w:r><w:t>别的内容</w:t></w:r></w:p></w:body></w:document>")
            res = audit.check_office(p, ["期望内容"])
            self.assertFalse(res["ok"])
            self.assertTrue(any("期望内容" in e for e in res["errors"]))

    @unittest.skipUnless(importlib.util.find_spec("openpyxl"), "openpyxl not installed; optional XLSX roundtrip skipped")
    def test_xlsx_generated_sample_counts_and_text(self):
        from openpyxl import Workbook
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "sample.xlsx"
            wb = Workbook()
            ws = wb.active
            ws.title = "测试表"
            ws["A1"] = "虚构字段"
            ws["B1"] = 42
            ws["C1"] = "=B1*2"
            wb.save(p)
            res = audit.check_office(p, ["虚构字段"])
            self.assertTrue(res["ok"], res)
            self.assertEqual(res["counts"]["sheets_declared"], 1)
            self.assertEqual(res["counts"]["sheets_named"], ["测试表"])
            self.assertGreaterEqual(res["counts"]["formula_elements"], 1)

    @unittest.skipUnless(importlib.util.find_spec("pptx"), "python-pptx not installed; optional PPTX roundtrip skipped")
    def test_pptx_generated_sample_counts_and_text(self):
        from pptx import Presentation
        from pptx.util import Inches
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "sample.pptx"
            prs = Presentation()
            slide = prs.slides.add_slide(prs.slide_layouts[6])
            box = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(4), Inches(1))
            box.text_frame.text = "虚构幻灯片文字"
            prs.save(p)
            res = audit.check_office(p, ["虚构幻灯片文字"])
            self.assertTrue(res["ok"], res)
            self.assertEqual(res["counts"]["slide_parts"], 1)


class PackageTests(unittest.TestCase):
    def test_package_static_check(self):
        import verify_package
        result = verify_package.verify_package(ROOT)
        self.assertTrue(result["static_ok"], json.dumps(result["errors"], ensure_ascii=False, indent=2))
        self.assertIn("matrix_gate_met", result)
        self.assertIn("release_blockers", result)


class ReleaseGateTests(unittest.TestCase):
    def _record(self):
        import verify_package
        return {
            "package_version": verify_package.VERSION, "status": "passed", "serious_failures_open": 0,
            "approved_by": "验收负责人（单测虚构）", "approved_at": "2026-12-21T00:00:00+08:00",
            "scopes": {key: {"status": "passed", "evidence": ["fixture-evidence"]} for key in verify_package.RELEASE_SCOPES},
        }

    def test_full_gate_requires_rates_and_record(self):
        import verify_package
        metrics = {"rule_count": 5, "implementation_rate": 100.0, "required_verification_rate": 100.0}
        ok, reasons = verify_package.evaluate_release(True, metrics, self._record(), verify_package.VERSION)
        self.assertTrue(ok, reasons)

    def test_matrix_rate_incomplete_blocks_even_with_passed_record(self):
        import verify_package
        metrics = {"rule_count": 5, "implementation_rate": 100.0, "required_verification_rate": 80.0}
        ok, reasons = verify_package.evaluate_release(True, metrics, self._record(), verify_package.VERSION)
        self.assertFalse(ok)
        self.assertTrue(any("required verification" in r for r in reasons))

    def test_missing_scope_evidence_blocks(self):
        import verify_package
        metrics = {"rule_count": 5, "implementation_rate": 100.0, "required_verification_rate": 100.0}
        rec = self._record()
        rec["scopes"]["10.8_host_matrix"]["evidence"] = []
        ok, reasons = verify_package.evaluate_release(True, metrics, rec, verify_package.VERSION)
        self.assertFalse(ok)
        self.assertTrue(any("10.8_host_matrix" in r for r in reasons))

    def test_not_run_record_blocks(self):
        import verify_package
        metrics = {"rule_count": 5, "implementation_rate": 100.0, "required_verification_rate": 100.0}
        rec = self._record()
        rec["status"] = "not_run"
        ok, reasons = verify_package.evaluate_release(True, metrics, rec, verify_package.VERSION)
        self.assertFalse(ok)
        self.assertTrue(any("status" in r for r in reasons))


if __name__ == "__main__":
    unittest.main(verbosity=2)
