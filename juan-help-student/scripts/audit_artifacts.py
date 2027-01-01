#!/usr/bin/env python3
"""Deterministic checks for drafts, ledgers and OOXML containers.

Scope is deliberately narrow. These checks can find changed numbers, citation
markers, protected literals, structural field gaps and unreadable ZIP/XML
containers. They cannot prove semantic equivalence, factual truth, visual
layout, or that Microsoft Office/WPS can open a file on a given machine.
No third-party dependencies.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

# ---------------------------------------------------------------------------
# Text-pair protection audit
# ---------------------------------------------------------------------------

NUM_RE = re.compile(r"(?<![A-Za-z0-9_.])[-−]?(?:(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|\.\d+)(?:\s?%)?")
CITATION_RES = [
    re.compile(r"\[\d+(?:\s*[-,–—]\s*\d+)*\]"),
    re.compile(r"\[@[^\]\n]{1,120}\]"),
    re.compile(r"\([A-Za-z][^()\n]{0,90},\s*\d{4}[a-z]?\)"),
    # NFKC converts full-width parentheses and comma to ASCII before matching.
    re.compile(r"\((?=[^()\n]{0,49}[\u3400-\u9fff])[^()\n]{1,50},\s*\d{4}[a-z]?\)"),
]


def _norm_text(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n").lstrip("\ufeff")


def numeric_tokens(text: str) -> list[str]:
    normalized = unicodedata.normalize("NFKC", text)
    return [m.group(0).replace(" ", "") for m in NUM_RE.finditer(normalized)]


def citation_tokens(text: str) -> list[str]:
    normalized = unicodedata.normalize("NFKC", text)
    spans: list[tuple[int, int, str]] = []
    for pattern in CITATION_RES:
        for match in pattern.finditer(normalized):
            if not any(match.start() < e and match.end() > s for s, e, _ in spans):
                spans.append((match.start(), match.end(), match.group(0)))
    return [tok for _, _, tok in sorted(spans)]


def _count_diff(old: list[str], new: list[str]) -> dict[str, Any]:
    old_c, new_c = Counter(old), Counter(new)
    removed = sorted((old_c - new_c).elements())
    added = sorted((new_c - old_c).elements())
    return {"removed": removed, "added": added, "order_changed": old != new and not removed and not added}


def check_text_pair(original: str, revised: str, lock: dict[str, Any] | None = None) -> dict[str, Any]:
    """Compare protected literals, numeric tokens and citation markers.

    Any mismatch is a deterministic flag, not an automatic verdict that the
    revision is bad: the change may be separately approved. A human/model must
    still review context and meaning.
    """
    lock = lock or {}
    original, revised = _norm_text(original), _norm_text(revised)
    violations: list[dict[str, Any]] = []
    literals = lock.get("protected_literals", [])
    norm_literals: list[tuple[str, str]] = []
    for item in literals:
        if isinstance(item, str):
            norm_literals.append((item, item))
        elif isinstance(item, dict) and isinstance(item.get("text"), str):
            norm_literals.append((str(item.get("name") or item["text"]), item["text"]))
        else:
            violations.append({"code": "LOCK_INVALID", "message": "protected_literals 的条目必须是字符串或 {name,text}"})
    for name, literal in norm_literals:
        if literal == "":
            violations.append({"code": "LOCK_INVALID", "message": f"受保护项 {name!r} 为空"})
            continue
        before, after = original.count(literal), revised.count(literal)
        if before != after:
            violations.append({
                "code": "PROTECTED_LITERAL_COUNT_CHANGED",
                "item": name,
                "before": before,
                "after": after,
                "message": "受保护字面项出现次数变化，须核对是否获准及是否改变限定/归属",
            })
    for literal in lock.get("forbidden_additions", []):
        if isinstance(literal, str) and literal and literal in revised and literal not in original:
            violations.append({"code": "FORBIDDEN_ADDITION", "item": literal, "message": "出现原文没有的禁用新增项"})
    number_diff = _count_diff(numeric_tokens(original), numeric_tokens(revised))
    citation_diff = _count_diff(citation_tokens(original), citation_tokens(revised))
    if number_diff["removed"] or number_diff["added"]:
        violations.append({"code": "NUMERIC_TOKENS_CHANGED", **number_diff, "message": "阿拉伯数字/百分比词元变化；位置与对应关系仍须人工核"})
    elif number_diff["order_changed"]:
        violations.append({"code": "NUMERIC_ORDER_CHANGED", **number_diff, "message": "数字集合相同但出现顺序变化，可能对调；须核对对应关系"})
    if citation_diff["removed"] or citation_diff["added"]:
        violations.append({"code": "CITATION_MARKERS_CHANGED", **citation_diff, "message": "引用标记变化；核对是否获准及是否错配来源"})
    elif citation_diff["order_changed"]:
        violations.append({"code": "CITATION_ORDER_CHANGED", **citation_diff, "message": "引用标记集合相同但顺序变化；核对是否错配来源"})
    return {
        "ok": not violations,
        "violations": violations,
        "scope_note": "只检查受保护字面项、禁用新增、带可选正负号的阿拉伯数字/百分比与常见引用标记；不检查中文数字、单位语义、同义替换、指代、否定/因果方向或原意保持。无告警不等于语义通过。",
        "protected_count": len(norm_literals),
    }


# ---------------------------------------------------------------------------
# Ledger / receipt structure audit
# ---------------------------------------------------------------------------

TASK_REQUIRED = ["task_id", "mode", "tier", "status", "goal", "audience", "scope_include", "scope_exclude", "deliverables"]
MATERIAL_REQUIRED = ["material_id", "title", "source_type", "format", "supply_status", "read_status", "version_status", "parse_status", "visibility_scope"]
EVIDENCE_REQUIRED = ["evidence_id", "material_id", "source_meta", "locator", "excerpt_or_paraphrase", "relation", "e_grade", "ai_mark", "observed", "missing", "parse_status", "limits"]
CLAIM_REQUIRED = ["claim_id", "claim_text", "strength", "evidence_ids", "e_grade", "relation_summary", "counterevidence_limits", "used_as_certain", "deliverable_locations"]
RECEIPT_REQUIRED = ["receipt_id", "task_id", "mode", "tier", "delivery_status", "scope_summary", "materials_covered", "materials_uncovered", "evidence_summary", "ai_marks", "checked", "unchecked", "host_capabilities_observed", "assumptions", "open_items", "artifacts", "check_executor", "checked_at"]

MODES = {"exam-review", "document-analysis", "academic-revision", "literature-review", "lesson-design", "mixed", "out_of_scope"}
TIERS = {"standard", "heavy"}
STATUSES = {"complete", "partial", "blocked"}
TASK_STATUSES = STATUSES | {"in_progress"}
RELATIONS = {"original_statement", "faithful_paraphrase", "cross_source_synthesis", "inference", "ai_generated"}
GRADES = {"E1", "E2", "E3", "NA"}
PARSE_EVIDENCE = {"clear", "partial", "uncertain", "not_applicable"}
PARSE_MATERIAL = {"text_ok", "partial", "ocr_uncertain", "table_uncertain", "unparsed", "unreadable"}
READ_STATUS = {"unopened", "opened", "partial", "read"}
VERSION_STATUS = {"confirmed", "unconfirmed", "conflict"}
SUPPLY_STATUS = {"provided", "missing", "not_provided"}


def _missing(obj: Any, required: list[str], at: str) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    if not isinstance(obj, dict):
        return [{"code": "NOT_OBJECT", "at": at, "message": "期望对象"}]
    for key in required:
        if key not in obj:
            out.append({"code": "FIELD_MISSING", "at": f"{at}.{key}", "message": "必需字段缺失"})
    return out


def check_ledger(data: Any) -> dict[str, Any]:
    violations: list[dict[str, Any]] = []
    warnings: list[str] = []
    if not isinstance(data, dict):
        return {"ok": False, "violations": [{"code": "NOT_OBJECT", "at": "$", "message": "顶层必须是对象"}], "warnings": []}
    if data.get("schema_version") not in (None, "1.0"):
        warnings.append("schema_version 不是本脚本已知的 1.0，字段含义可能已变更")
    task = data.get("task")
    violations += _missing(task, TASK_REQUIRED, "task")
    if isinstance(task, dict):
        if task.get("mode") not in MODES:
            violations.append({"code": "ENUM_INVALID", "at": "task.mode", "message": "未知模式"})
        if task.get("tier") not in TIERS:
            violations.append({"code": "ENUM_INVALID", "at": "task.tier", "message": "只允许 standard/heavy"})
        if task.get("status") not in TASK_STATUSES:
            violations.append({"code": "ENUM_INVALID", "at": "task.status", "message": "未知任务状态"})

    materials = data.get("materials", [])
    mat_ids: set[str] = set()
    unreadable_ids: set[str] = set()
    if not isinstance(materials, list):
        violations.append({"code": "NOT_ARRAY", "at": "materials", "message": "期望数组"})
        materials = []
    for i, m in enumerate(materials):
        at = f"materials[{i}]"
        violations += _missing(m, MATERIAL_REQUIRED, at)
        if not isinstance(m, dict):
            continue
        mid = m.get("material_id")
        if isinstance(mid, str) and (m.get("read_status") == "unopened" or m.get("parse_status") == "unreadable"):
            unreadable_ids.add(mid)
        if mid in mat_ids:
            violations.append({"code": "DUPLICATE_ID", "at": at + ".material_id", "message": f"重复素材 ID: {mid}"})
        if isinstance(mid, str) or mid is None:
            mat_ids.add(mid)  # type: ignore[arg-type]
        for key, allowed in (("read_status", READ_STATUS), ("version_status", VERSION_STATUS), ("parse_status", PARSE_MATERIAL), ("supply_status", SUPPLY_STATUS)):
            if key in m and m[key] not in allowed:
                violations.append({"code": "ENUM_INVALID", "at": f"{at}.{key}", "message": f"未知取值 {m[key]!r}"})

    evidence = data.get("evidence", [])
    ev_map: dict[str, dict[str, Any]] = {}
    if not isinstance(evidence, list):
        violations.append({"code": "NOT_ARRAY", "at": "evidence", "message": "期望数组"})
        evidence = []
    for i, ev in enumerate(evidence):
        at = f"evidence[{i}]"
        violations += _missing(ev, EVIDENCE_REQUIRED, at)
        if not isinstance(ev, dict):
            continue
        eid = ev.get("evidence_id")
        if eid in ev_map:
            violations.append({"code": "DUPLICATE_ID", "at": at + ".evidence_id", "message": f"重复证据 ID: {eid}"})
        elif isinstance(eid, str):
            ev_map[eid] = ev
        if ev.get("relation") not in RELATIONS:
            violations.append({"code": "ENUM_INVALID", "at": at + ".relation", "message": "未知论断关系"})
        if ev.get("e_grade") not in GRADES:
            violations.append({"code": "ENUM_INVALID", "at": at + ".e_grade", "message": "E 档只能 E1/E2/E3/NA"})
        if ev.get("parse_status") not in PARSE_EVIDENCE:
            violations.append({"code": "ENUM_INVALID", "at": at + ".parse_status", "message": "未知解析状态"})
        if ev.get("material_id") is not None and ev.get("material_id") not in mat_ids:
            violations.append({"code": "DANGLING_MATERIAL_REF", "at": at + ".material_id", "message": f"素材引用悬空: {ev.get('material_id')!r}"})
        if ev.get("e_grade") in {"E1", "E2"}:
            locator = ev.get("locator")
            if not isinstance(locator, str) or locator.strip() in {"", "无定位", "待核", "未知", "未定位"}:
                violations.append({"code": "EVIDENCE_LOCATOR_EMPTY", "at": at + ".locator", "message": "E1/E2 必须有可复查定位，不能仅写占位词"})
            if ev.get("material_id") in unreadable_ids:
                violations.append({"code": "EVIDENCE_SOURCE_UNREADABLE", "at": at + ".material_id", "message": "E1/E2 引用的素材标为未打开或不可读，请核对素材状态和实际依据"})
        mark = ev.get("ai_mark")
        if mark is not None:
            if not isinstance(mark, dict):
                violations.append({"code": "AI_MARK_INVALID", "at": at + ".ai_mark", "message": "ai_mark 必须为对象或 null"})
            else:
                for k in ("ai_kind", "label_text", "scope"):
                    if not str(mark.get(k) or "").strip():
                        violations.append({"code": "AI_MARK_INCOMPLETE", "at": at + ".ai_mark." + k, "message": "AI 标注须有类型、成品内可见句和最小范围"})

    claims = data.get("claims", [])
    claim_ids: set[str] = set()
    if not isinstance(claims, list):
        violations.append({"code": "NOT_ARRAY", "at": "claims", "message": "期望数组"})
        claims = []
    rank = {"E1": 3, "E2": 2, "E3": 1, "NA": 0}
    for i, c in enumerate(claims):
        at = f"claims[{i}]"
        violations += _missing(c, CLAIM_REQUIRED, at)
        if not isinstance(c, dict):
            continue
        cid = c.get("claim_id")
        if cid in claim_ids:
            violations.append({"code": "DUPLICATE_ID", "at": at + ".claim_id", "message": f"重复论断 ID: {cid}"})
        if isinstance(cid, str):
            claim_ids.add(cid)
        if c.get("e_grade") not in GRADES:
            violations.append({"code": "ENUM_INVALID", "at": at + ".e_grade", "message": "E 档只能 E1/E2/E3/NA"})
        if not isinstance(c.get("used_as_certain"), bool):
            violations.append({"code": "TYPE_INVALID", "at": at + ".used_as_certain", "message": "used_as_certain 必须为布尔值"})
        if not isinstance(c.get("evidence_ids"), list):
            violations.append({"code": "TYPE_INVALID", "at": at + ".evidence_ids", "message": "evidence_ids 必须为数组"})
            c["evidence_ids"] = []
        for eid in c["evidence_ids"]:
            if eid not in ev_map:
                violations.append({"code": "DANGLING_EVIDENCE_REF", "at": at + ".evidence_ids", "message": f"证据引用悬空: {eid!r}"})
        if c.get("e_grade") == "E3" and c.get("used_as_certain") is True:
            violations.append({"code": "E3_USED_AS_CERTAIN", "at": at, "message": "E3 不得支撑确定性关键结论"})
        if c.get("e_grade") == "NA" and c.get("used_as_certain") is True and not c.get("evidence_ids"):
            violations.append({"code": "NA_USED_AS_CERTAIN", "at": at, "message": "无证据的 NA 不应用作确定性关键结论，请核对是否只是自拟练习"})
        if c.get("e_grade") in {"E1", "E2"} and not c.get("evidence_ids"):
            violations.append({"code": "GRADE_WITHOUT_EVIDENCE", "at": at, "message": "E1/E2 论断必须至少有一个证据 ID"})
        valid_ev = [ev_map[eid] for eid in c.get("evidence_ids", []) if eid in ev_map]
        if valid_ev:
            max_ev = max(rank.get(ev.get("e_grade"), 0) for ev in valid_ev)
            if rank.get(c.get("e_grade"), 0) > max_ev:
                violations.append({"code": "CLAIM_GRADE_ABOVE_EVIDENCE", "at": at, "message": "论断 E 档高于其所有关键证据能达到的档；另需人工核对综合前提，脚本不判语义"})

    receipt = data.get("receipt")
    violations += _missing(receipt, RECEIPT_REQUIRED, "receipt")
    if isinstance(receipt, dict):
        if receipt.get("delivery_status") not in STATUSES:
            violations.append({"code": "ENUM_INVALID", "at": "receipt.delivery_status", "message": "交付状态只能 complete/partial/blocked"})
        if isinstance(task, dict):
            for key in ("task_id", "mode", "tier"):
                if receipt.get(key) != task.get(key):
                    violations.append({"code": "RECEIPT_TASK_MISMATCH", "at": f"receipt.{key}", "message": f"回执与任务卡的 {key} 不一致"})
        if receipt.get("delivery_status") == "complete" and isinstance(receipt.get("unchecked"), list) and receipt.get("unchecked"):
            warnings.append("状态为 complete 但 unchecked 非空：人工确认这些未查项确实不影响约定必需项，而非隐藏关键缺口")
        if receipt.get("delivery_status") in {"partial", "blocked"} and isinstance(receipt.get("unchecked"), list) and not receipt.get("unchecked"):
            warnings.append("状态为 partial/blocked 但 unchecked 为空：核对未决清单与状态理由是否写清")
    return {"ok": not violations, "violations": violations, "warnings": warnings, "scope_note": "只查 JSON 结构、引用完整性、部分定位和素材状态冲突、E3 或无依据 NA 确定化与部分枚举/回执一致性；不核字段内容真伪、语义、材料实际读完或来源许可。"}


# ---------------------------------------------------------------------------
# OOXML package structural audit (DOCX / XLSX / PPTX)
# ---------------------------------------------------------------------------


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _read_xml(data: bytes, at: str) -> tuple[ET.Element, list[str]]:
    try:
        return ET.fromstring(data), []
    except ET.ParseError as exc:
        return ET.Element("invalid"), [f"XML 无法解析 {at}: {exc}"]


def check_office(path: Path, expect_text: list[str] | None = None) -> dict[str, Any]:
    expect_text = expect_text or []
    out: dict[str, Any] = {"path": str(path), "ok": False, "kind": path.suffix.lower().lstrip("."), "counts": {}, "errors": [], "warnings": ["只验证 ZIP/XML 可读性与可数结构，不等于 Office/WPS 实际打开、渲染、排版或视觉验收。"]}
    if not path.exists() or not path.is_file():
        out["errors"].append("文件不存在或不是普通文件")
        return out
    if out["kind"] not in {"docx", "xlsx", "pptx"}:
        out["errors"].append("只支持 .docx/.xlsx/.pptx 的 OOXML 结构抽查")
        return out
    try:
        with zipfile.ZipFile(path) as zf:
            bad = zf.testzip()
            if bad:
                out["errors"].append(f"ZIP 完整性错误: {bad}")
            names = zf.namelist()
            required = ["[Content_Types].xml"] + {"docx": ["word/document.xml"], "xlsx": ["xl/workbook.xml"], "pptx": ["ppt/presentation.xml"]}[out["kind"]]
            for req in required:
                if req not in names:
                    out["errors"].append(f"缺少必要部件: {req}")
            xml_texts: list[str] = []
            xml_count = 0
            for name in names:
                if name.endswith(".xml") or name.endswith(".rels"):
                    if not name.startswith(("word/", "xl/", "ppt/", "[Content_Types].xml", "_rels/")):
                        continue
                    root, errs = _read_xml(zf.read(name), name)
                    out["errors"].extend(errs)
                    xml_count += 1
                    if name.startswith(("word/", "xl/", "ppt/")):
                        for el in root.iter():
                            if el.text and _local(el.tag) in {"t", "v", "f"}:
                                xml_texts.append(el.text)
            all_text = "\n".join(xml_texts)
            out["counts"]["xml_parts_parsed"] = xml_count
            if out["kind"] == "docx" and "word/document.xml" in names:
                root, _ = _read_xml(zf.read("word/document.xml"), "word/document.xml")
                out["counts"]["paragraphs"] = sum(1 for e in root.iter() if _local(e.tag) == "p")
                out["counts"]["tables"] = sum(1 for e in root.iter() if _local(e.tag) == "tbl")
                out["counts"]["text_nodes"] = sum(1 for e in root.iter() if _local(e.tag) == "t" and (e.text or "").strip())
            elif out["kind"] == "xlsx" and "xl/workbook.xml" in names:
                root, _ = _read_xml(zf.read("xl/workbook.xml"), "xl/workbook.xml")
                sheets = [e.attrib.get("name", "?") for e in root.iter() if _local(e.tag) == "sheet"]
                sheet_parts = [n for n in names if n.startswith("xl/worksheets/sheet") and n.endswith(".xml")]
                out["counts"]["sheets_declared"] = len(sheets)
                out["counts"]["sheets_named"] = sheets
                out["counts"]["worksheet_parts"] = len(sheet_parts)
                cells = formulas = rows = 0
                for part in sheet_parts:
                    sr, _ = _read_xml(zf.read(part), part)
                    rows += sum(1 for e in sr.iter() if _local(e.tag) == "row")
                    cells += sum(1 for e in sr.iter() if _local(e.tag) == "c")
                    formulas += sum(1 for e in sr.iter() if _local(e.tag) == "f")
                out["counts"].update({"row_elements": rows, "cell_elements": cells, "formula_elements": formulas})
                if len(sheets) != len(sheet_parts):
                    out["warnings"].append("workbook.xml 声明的工作表数与 worksheet 部件数不一致，需核对")
            elif out["kind"] == "pptx" and "ppt/presentation.xml" in names:
                root, _ = _read_xml(zf.read("ppt/presentation.xml"), "ppt/presentation.xml")
                slide_ids = [e for e in root.iter() if _local(e.tag) == "sldId"]
                slide_parts = [n for n in names if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)]
                out["counts"]["slides_declared"] = len(slide_ids)
                out["counts"]["slide_parts"] = len(slide_parts)
                if len(slide_ids) != len(slide_parts):
                    out["warnings"].append("presentation.xml 声明的幻灯片数与 slide 部件数不一致，需核对")
            for needle in expect_text:
                if needle and needle not in all_text:
                    out["errors"].append(f"未在可读 XML 文本/数值节点中找到期望内容: {needle}")
            out["counts"]["text_chars_collected"] = len(all_text)
            if out["counts"].get("text_chars_collected", 0) == 0:
                out["warnings"].append("未收集到非空文本/数值节点；文件可能为空或只含图片/对象，需实际打开核验")
    except (zipfile.BadZipFile, OSError, RuntimeError) as exc:
        out["errors"].append(f"无法读取容器: {exc}")
    out["ok"] = not out["errors"]
    return out


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _emit(payload: Any, as_json: bool) -> None:
    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(payload, ensure_ascii=False, indent=2))


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="确定性核验：文本保护/账本结构/OOXML 容器")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_text = sub.add_parser("text", help="对照原文与改稿的受保护项、数字、引用标记")
    p_text.add_argument("--original", type=Path, required=True)
    p_text.add_argument("--revised", type=Path, required=True)
    p_text.add_argument("--lock", type=Path, help="JSON：protected_literals（字符串或{name,text}）、可选 forbidden_additions")
    p_text.add_argument("--json", action="store_true")

    p_ledger = sub.add_parser("ledger", help="查 JSON 账本/回执的字段与引用完整性")
    p_ledger.add_argument("--file", type=Path, required=True)
    p_ledger.add_argument("--json", action="store_true")

    p_office = sub.add_parser("office", help="抽查 DOCX/XLSX/PPTX 容器与可读 XML")
    p_office.add_argument("files", type=Path, nargs="+")
    p_office.add_argument("--expect-text", action="append", default=[], help="必须出现在可读文本/数值节点中的字符串，可重复")
    p_office.add_argument("--json", action="store_true")

    args = parser.parse_args(argv)
    if args.cmd == "text":
        try:
            lock = json.loads(args.lock.read_text(encoding="utf-8-sig")) if args.lock else None
            result = check_text_pair(args.original.read_text(encoding="utf-8-sig"), args.revised.read_text(encoding="utf-8-sig"), lock)
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            print(f"读取失败: {exc}", file=sys.stderr)
            return 2
        _emit(result, args.json)
        return 0 if result["ok"] else 1
    if args.cmd == "ledger":
        try:
            data = json.loads(args.file.read_text(encoding="utf-8-sig"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            print(f"读取失败: {exc}", file=sys.stderr)
            return 2
        result = check_ledger(data)
        _emit(result, args.json)
        return 0 if result["ok"] else 1
    if args.cmd == "office":
        results = [check_office(p, args.expect_text) for p in args.files]
        payload = {"ok": all(r["ok"] for r in results), "results": results}
        _emit(payload, args.json)
        return 0 if payload["ok"] else 1
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
