#!/usr/bin/env python3
"""Static/consistency checks for the juan-help-student package.

This script separates two questions:
  1. static_ok: do the files, links, matrix, dual-carrier text and reports agree?
  2. release_ready: have ALL rules' required verification actually passed?

A candidate package may be static_ok=True yet release_ready=False. Structure
checks never prove host behaviour, factual truth, licences or visual layout.
No third-party dependencies.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import build_chat  # noqa: E402

VERSION = "0.4.0-candidate.12"
MODES = ["exam-review", "document-analysis", "academic-revision", "literature-review", "lesson-design"]
MODE_LABELS = {
    "exam-review": "期末复习", "document-analysis": "文档分析", "academic-revision": "学术改稿",
    "literature-review": "文献综述", "lesson-design": "教案",
}
RUNTIME_DOCS = [
    "SKILL.md", "core.md", "modes/exam-review.md", "modes/document-analysis.md",
    "modes/academic-revision.md", "modes/literature-review.md", "modes/lesson-design.md",
    "schemas.md", "templates.md", "adapters.md", "packs/README.md", "chat-complete.md",
]
REQUIRED_FILES = RUNTIME_DOCS + [
    "VERSION", "README.md", "LICENSE.md", "NOTICE.md", "SOURCES.md", "CHANGELOG.md", "MANIFEST.sha256",
    "scripts/build_chat.py", "scripts/verify_package.py", "scripts/audit_artifacts.py", "scripts/selftest.py",
    "evals/README.md", "evals/traceability.json", "evals/traceability-matrix.md", "evals/sources.json",
    "evals/manual-release-test-plan.md",
    "evals/release-record.json",
    "evals/golden-tasks.md", "evals/trigger-cases.md", "evals/adversarial-cases.md",
    "evals/acceptance-checklist.md", "evals/host-matrix.md", "evals/reviews/round1.md", "evals/reviews/round2.md",
    "evals/reviews/final-run.md", "evals/fixtures/README.md", "evals/fixtures/exam/scope-v1.md",
    "evals/fixtures/exam/notes-v1.md", "evals/fixtures/doc/memo-v1.md", "evals/fixtures/doc/memo-v2.md",
    "evals/fixtures/revision/original-v1.md", "evals/fixtures/literature/records-v1.csv",
    "evals/fixtures/literature/evidence-v1.md", "evals/fixtures/lesson/brief-v1.md",
    "evals/license-audit/README.md", "evals/license-audit/audit.json",
    "evals/export-lab/README.md", "evals/export-lab/REPORT.md", "evals/export-lab/evidence/structure_report.json",
    "evals/local-dsh/README.md", "evals/local-dsh/results.json",
    "examples/good-and-bad.md",
]
ALLOWED_VISIBILITY = {"用户可见", "模型上下文可见", "脚本可检查"}
ALLOWED_VERIFICATION = {"static_passed", "unit_passed", "audit_passed", "unverified"}
ALLOWED_IMPL = {"implemented"}
RULE_KEYS = ["id", "section", "rule", "landing", "visibility", "tests", "decision", "owner", "implementation", "verification", "verification_note"]
MAIN_NAMES = [
    "Bruce-lhq/exam-review", "hanktwe21/course-review-pack", "Johnson-Durui/Companion-Space", "opendatalab/MinerU",
    "Donglai-Wang/scholar-board", "stanford-oval/storm", "54yyyu/zotero-mcp", "WenyuChiou/ai-research-skills",
    "Adkid-Zephyr/anti-defensive-writing-Skill", "zh4men9/academic-deai-zh", "tizzy916/humanities-writing-companion",
    "Dragon-01-you/lesson-plan-skill",
]
BACKUP_NAMES = [
    "CaviraOSS/PageLM", "ctrlaltwill/LearnKit", "ECuiDev/obsidian-quiz-generator", "Feathersgh/anki-card-skill",
    "open-spaced-repetition/fsrs4anki", "markmap/markmap", "papersgpt/papersgpt-for-zotero", "WUBING2023/PaperSpine",
    "DawnJson/zh-paper-polish", "dengzhe-hou/Research-Writing-Prompts", "harshaneel/humanize", "alfonso0512/research-writing-skill",
]
SOURCE_KEYS = [
    "project", "repository_url", "category", "archive_snapshot_date", "archive_stars", "archive_last_push",
    "archive_license_label", "fixed_commit_or_version", "reference_path", "actual_use", "landing_files",
    "reuse_mode", "license_text_status", "reviewed_at", "notices_or_obligations", "review_status",
    "current_stars", "current_pushed_at", "current_archived", "current_license_spdx", "current_license_name",
    "license_evidence_files", "matches_archive_label", "audit_readme", "license_obligations",
]
RELEASE_SCOPES = [
    "10.4_trigger", "10.5_golden", "10.6_adversarial", "10.7_b_failures", "10.8_host_matrix",
    "10.9_dual_carrier_behavior", "10.10_export_visual", "10.11_license_external_audit",
    "10.12_repeat_serious_failure",
]


def evaluate_release(static_ok: bool, metrics: dict[str, Any], record: Any, version: str) -> tuple[bool, list[str]]:
    """Full release gate requires both matrix rates and a signed acceptance record.

    Marking matrix rows `static_passed` can never by itself make the package
    release-ready: actual host/behavior, export/visual, repeat/serious-failure
    and external audit evidence must be recorded separately.
    """
    reasons: list[str] = []
    if not static_ok:
        reasons.append("static checks failed")
    if metrics.get("rule_count", 0) <= 0 or metrics.get("implementation_rate") != 100.0:
        reasons.append("implementation coverage is not 100%")
    if metrics.get("required_verification_rate") != 100.0:
        reasons.append("required verification completion is not 100%")
    if not isinstance(record, dict):
        reasons.append("missing/invalid evals/release-record.json")
        return False, reasons
    if record.get("package_version") != version:
        reasons.append("release record version mismatch")
    if record.get("status") != "passed":
        reasons.append("release record status is not passed")
    if record.get("serious_failures_open") != 0:
        reasons.append("serious_failures_open is not 0")
    if not str(record.get("approved_by") or "").strip() or not str(record.get("approved_at") or "").strip():
        reasons.append("approver or approval time missing")
    scopes = record.get("scopes")
    if not isinstance(scopes, dict):
        reasons.append("release record scopes missing")
        scopes = {}
    for key in RELEASE_SCOPES:
        item = scopes.get(key)
        if not isinstance(item, dict) or item.get("status") != "passed":
            reasons.append(f"scope {key} is not passed")
        elif not isinstance(item.get("evidence"), list) or not item.get("evidence"):
            reasons.append(f"scope {key} has no evidence references")
    return not reasons, reasons


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")


def _frontmatter(text: str) -> tuple[dict[str, str], str] | tuple[None, None]:
    if not text.startswith("---\n"):
        return None, None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, None
    head, body = text[4:end], text[end + 5 :]
    fields: dict[str, str] = {}
    for line in head.splitlines():
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep:
            return None, None
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] == '"':
            value = value[1:-1]
        fields[key.strip()] = value
    return fields, body


def _headings(text: str) -> set[str]:
    return {line.rstrip() for line in text.splitlines() if line.startswith("#")}


def _link_targets_outside_fences(text: str) -> list[str]:
    out: list[str] = []
    fenced = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        # Ignore inline code spans on a line for link discovery.
        cleaned = re.sub(r"`[^`]*`", "", line)
        out.extend(re.findall(r"\[[^\]\n]*\]\(([^)]+)\)", cleaned))
    return out


def _esc(value: Any) -> str:
    if isinstance(value, list):
        value = "；".join(str(x) for x in value)
    return str(value).replace("|", "\\|").replace("\n", " ")


def _landing_str(landing: list[dict[str, str]]) -> str:
    pieces = []
    for l in landing:
        target = l.get("heading") or l.get("symbol") or ""
        pieces.append(f"`{l.get('file','?')}` → {target}")
    return "<br>".join(pieces)


def metrics_for(rules: list[dict[str, Any]]) -> dict[str, Any]:
    total = len(rules)
    impl = sum(1 for r in rules if r.get("implementation") in ALLOWED_IMPL)
    verified = sum(1 for r in rules if r.get("verification") in {"static_passed", "unit_passed", "audit_passed"})
    status_counts = dict(Counter(str(r.get("verification")) for r in rules))
    return {
        "rule_count": total,
        "implemented_count": impl,
        "implementation_rate": round(100.0 * impl / total, 2) if total else 0.0,
        "verification_passed_count": verified,
        "required_verification_rate": round(100.0 * verified / total, 2) if total else 0.0,
        "verification_counts": dict(sorted(status_counts.items())),
    }


def render_matrix_markdown(matrix: dict[str, Any]) -> str:
    rules = matrix.get("rules", [])
    m = metrics_for(rules)
    lines = [
        "# 规则可追溯矩阵（由 `evals/traceability.json` 生成）",
        "",
        "> 本文件由 `scripts/verify_package.py --sync-reports` 生成，**请勿手改**；改动只改 JSON，再生成、重建聊天版并回归。",
        "",
        f"- 包版本：`{matrix.get('package_version')}`",
        f"- 唯一依据：`{matrix.get('source_title')}`（SHA-256 `{matrix.get('source_sha256')}`；会议修订最终版蓝图优先于存档）",
        f"- 生成基线日期：{matrix.get('generated_at')}",
        f"- 规则行数：**{m['rule_count']}**；实现覆盖率（已实现且有落点）：**{m['implemented_count']}/{m['rule_count']} = {m['implementation_rate']}%**；必需验证完成率：**{m['verification_passed_count']}/{m['rule_count']} = {m['required_verification_rate']}%**。",
        f"- 验证状态分布：{json.dumps(m['verification_counts'], ensure_ascii=False)}。",
        "- 判定口径：`implementation=implemented` 且落点文件/标题或符号实际存在，才算有落点；`verification` 为 `static_passed` 仅指静态校验通过，`unit_passed` 仅指相应单元埋错/无错回归通过，`audit_passed` 仅指对应外部/实验审计已有可复查证据，`unverified` 表示行为/发布验收尚未执行。**候选版不满足发布门：必需验证完成率必须达到 100%，当前不是。**",
        "- 运行时可见方式：`用户可见`（产物/提示中用户能看到）、`模型上下文可见`（规则进入模型指令）、`脚本可检查`（确定性脚本可查）；三者证明力不同，不互相替代。",
        "- 负责人统一为「制作方（候选版）」；发布前由实际验收负责人补签名、日期、证据链接。",
        "",
        "| 规则 ID | 蓝图章节 | 规则要点（可独立验证的规则句） | Skill 落点（文件 → 小节/符号） | 运行时可见方式 | 对应测试用例 | 判定方法/预期断言 | 负责人 | 实现 | 验证状态/备注 |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rules:
        tests = "、".join(r.get("tests", []))
        vis = "、".join(r.get("visibility", []))
        status = f"{r.get('verification')}：{r.get('verification_note','')}"
        lines.append("| " + " | ".join([
            _esc(r.get("id")), _esc(r.get("section")), _esc(r.get("rule")), _landing_str(r.get("landing", [])),
            _esc(vis), _esc(tests), _esc(r.get("decision")), _esc(r.get("owner")),
            _esc(r.get("implementation")), _esc(status),
        ]) + " |")
    lines += [
        "",
        "## 覆盖率与缺测说明",
        "",
        f"- 实现覆盖率：**{m['implementation_rate']}%**（目标 100%；未实现/无落点规则不得声称已实现）。",
        f"- 必需验证完成率：**{m['required_verification_rate']}%**（发布门要求 100%；目前 `unverified` 共 {m['verification_counts'].get('unverified', 0)} 行）。",
        "- 未验证的去向：各模式×两档黄金任务、触发/对抗用例、四入口多宿主矩阵、重复运行与严重失败关闭见 `evals/README.md` 与 `evals/acceptance-checklist.md`；本包只完成候选版静态结构与脚本回归。",
        "- 外部事实：24 项目许可/维护、参考文献/课标现行状态等全部待发布前复核，见 `SOURCES.md` 与 `packs/README.md`；不得把本矩阵静态覆盖当成发布验收或合规结论。",
    ]
    return "\n".join(lines) + "\n"


def render_sources_md(data: dict[str, Any]) -> str:
    items = data.get("sources", [])
    verified = sum(1 for s in items if s.get("review_status") == "verified")
    la = data.get("license_audit", {})
    lines = [
        "# 来源与许可台账（24 项目逐项）",
        "",
        "> 由 `evals/sources.json` 生成，`scripts/verify_package.py --sync-reports`；请勿手改。字段定义见 `schemas.md` 的 `source_license_record`。",
        "",
        f"- 包版本：`{data.get('package_version')}`；原调研存档日期：**2026-12-20**；来源许可复核日期：**2026-12-21**；整理日期：{data.get('prepared_at')}。",
        f"- **许可/维护状态：{verified}/24 `verified`。** 2026-12-21 实时读取 GitHub 元数据并固定到各项目 40 位提交 SHA；24 份主许可与 26 份附加/通知原文均已保存、逐字节哈希复核。原始 API/路径树/行号证据见 `evals/license-audit/`。",
        "- **外部标准仍待核**：参考文献/课标现行版本、数据库接口/授权边界等不在本次 24 项目许可复核内；`packs/` 保持空，不写已核标准结论。",
        f"- 共 **{len(items)}** 项：主力 {sum(1 for s in items if s.get('category') == '主力')}、备选 {sum(1 for s in items if s.get('category') == '备选')}；许可以原文与固定版本复核为 `verified` 的数量：**{verified}/24**。",
        "- **复用原则**：本包不复制任何项目的代码、prompt 正文、脚本、语料或受许可限制的文本；只独立实现经蓝图吸收的通用机制。下列 `actual_use`/`landing_files` 记录机制借鉴去向，不是对上游表达的复制声明。许可审计只核对上游固定提交原文，不核验候选包内容相似度，也不是法律意见或具体部署合规意见。",
        "- **重写不能单独证明义务已满足**：即使重写，也不能据此宣称不承担署名、许可、通知或同方式共享等义务；未来任何复用均须对照许可证原文与固定版本逐项审计。",
        "- **实际并入前仍须内容级审计**：本包未并入上游代码/文本/资产/依赖；若未来复用任何内容，须另核具体版本条款并履行对应 NOTICE、源码提供、署名、非商业/相同方式共享等义务。",
        f"- 审计 JSON：`{la.get('audit_json','evals/license-audit/audit.json')}`；详细原文行号与说明：`{la.get('audit_readme','evals/license-audit/README.md')}`；时间窗口：API {la.get('api_snapshot_utc_window','—')}；Git {la.get('git_snapshot_utc_window','—')}。",
        "",
        "## 总览",
        "",
        "| # | 项目 | 类别 | 存档★ → 当前★ | 存档推送 → 当前推送 | 实读主许可 | 固定 commit | 与存档标签 | 复核 |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for i, s in enumerate(items, 1):
        match = s.get("matches_archive_label")
        match_text = "一致" if match is True else ("不一致" if match is False else _esc(match))
        lines.append("| " + " | ".join(_esc(x) for x in [
            i, s.get("project"), s.get("category"), f"{s.get('archive_stars')} → {s.get('current_stars')}",
            f"{s.get('archive_last_push')} → {str(s.get('current_pushed_at',''))[:10]}",
            f"{s.get('current_license_spdx','未核')}（{s.get('current_license_name','')}）",
            str(s.get("fixed_commit_or_version", ""))[:12], match_text, s.get("review_status"),
        ]) + " |")
    lines += ["", "## 逐项记录", ""]
    for i, s in enumerate(items, 1):
        lines += [f"### {i:02d}. {s.get('project')}", ""]
        labels = [
            ("仓库 URL", "repository_url"), ("类别", "category"), ("存档快照", "archive_snapshot_date"),
            ("存档星标/存档推送", None), ("当前星标/当前推送/归档", None),
            ("存档许可证标签", "archive_license_label"), ("存档标签核对", "matches_archive_label"),
            ("实读主许可证", None), ("固定版本/commit", "fixed_commit_or_version"),
            ("参考路径", "reference_path"), ("实际借鉴/使用内容（机制层面）", "actual_use"),
            ("本包落点", "landing_files"), ("复用方式", "reuse_mode"),
            ("许可证原文证据（evals/license-audit/ 下）", "license_evidence_files"),
            ("许可证原文状态", "license_text_status"), ("核验日期/状态", "reviewed_at"),
            ("需保留的声明/待办", "license_obligations"), ("审计备注/特殊发现主题", None),
            ("复核状态", "review_status"), ("审计记录", "audit_readme"),
        ]
        for label, key in labels:
            if label == "存档星标/存档推送":
                value = f"★{s.get('archive_stars')}；{s.get('archive_last_push')}"
            elif label == "当前星标/当前推送/归档":
                value = f"★{s.get('current_stars')}；{s.get('current_pushed_at')}；archived={s.get('current_archived')}；disabled={s.get('current_disabled')}；fork={s.get('current_fork')}"
            elif label == "存档标签核对":
                m = s.get("matches_archive_label")
                value = "一致" if m is True else ("不一致" if m is False else m)
            elif label == "实读主许可证":
                value = f"{s.get('current_license_spdx')} — {s.get('current_license_name')}"
                if s.get("repository_spdx_expression"):
                    value += f"；仓库表达式：{s.get('repository_spdx_expression')}"
                value += f"；主文件：{s.get('primary_license_path')}（共 {s.get('license_files_count', len(s.get('license_evidence_files', [])))} 份）"
            elif label == "审计备注/特殊发现主题":
                topics = "、".join(s.get("special_finding_topics", [])) or "无特殊分级"
                value = f"{s.get('audit_notes','')}｜主题：{topics}"
            elif label == "复核状态":
                value = s.get("review_status")
            else:
                value = s.get(key)
            if isinstance(value, list):
                value = "、".join(str(x) for x in value)
            lines.append(f"- **{label}**：{value if value not in (None, '') else '未提供/待核'}")
        lines.append("")
    lines += [
        "## 复核口径提醒",
        "",
        "- 本轮 24 个固定版本与许可原文已实际复核；许可/维护状态是 2026-12-21 快照，未来仍会变化。具体条款以 `evals/license-audit/` 保存的固定提交原文为准；有疑问请交由法务，不把本页当法律意见。",
        "- 特别注意分层/自定义：**Companion-Space** 根 Apache-2.0 只针对源代码，部分视频/语音资产 NOT Apache-2.0 且禁止再分发；**MinerU** 是 Apache-2.0 + 商业门槛/在线标识/自动终止附加条款；**zotero-mcp** 根 MIT 但 `plugin/` 为 AGPL-3.0-or-later；**papersgpt-for-zotero** 为 AGPL-3.0-or-later；**PageLM** 是有限可撤销的非标准社区许可；**humanities-writing-companion** CC BY-NC 4.0；**zh-paper-polish** CC BY-NC-SA 4.0；**Research-Writing-Prompts** 根 CC BY 4.0 仅覆盖自编内容，第三方 prompts 未重新许可。",
        "- 学术诚信与隐私边界属于本包设计规则，不因上游许可标签而改变；自有许可/权利声明不覆盖任何上游内容。",
        "- 低 star 项目只称机制参考，不称社区验证最佳实践；多个项目采用相似方法不自动等于科学共识。",
        "- 能在教材、论文、网页中查得到，不等于允许大段转载、改编、公开分发或商用；“查得到”与“可转载”是两件事。",
        "",
    ]
    return "\n".join(lines)


def manifest_files(root: Path) -> list[Path]:
    return sorted(
        (p for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.name != "MANIFEST.sha256" and p.suffix != ".pyc"),
        key=lambda p: p.relative_to(root).as_posix(),
    )


def render_manifest(root: Path) -> str:
    lines = []
    for p in manifest_files(root):
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        lines.append(f"{digest}  {p.relative_to(root).as_posix()}")
    return "\n".join(lines) + "\n"


def verify_package(root: Path = ROOT) -> dict[str, Any]:
    root = Path(root).resolve()
    errors: list[str] = []
    warnings: list[str] = []

    def read(rel: str) -> str | None:
        p = root / rel
        if not p.is_file():
            errors.append(f"缺少必需文件：{rel}")
            return None
        try:
            return _read(p)
        except (OSError, UnicodeError) as exc:
            errors.append(f"无法以 UTF-8 读取 {rel}: {exc}")
            return None

    for rel in REQUIRED_FILES:
        read(rel)
    if not (root / "evals/fixtures/doc/budget-v1.xlsx").is_file():
        errors.append("缺少必需 fixture：evals/fixtures/doc/budget-v1.xlsx")

    version = (read("VERSION") or "").strip()
    if version != VERSION:
        errors.append(f"VERSION 不一致：文件 {version!r}，脚本期望 {VERSION!r}")

    # Frontmatter and trigger description
    skill_text = read("SKILL.md") or ""
    fm, _ = _frontmatter(skill_text)
    if not fm:
        errors.append("SKILL.md 无法解析 YAML frontmatter")
    else:
        if fm.get("name") != "juan-help-student":
            errors.append("frontmatter.name 必须为 juan-help-student")
        desc = fm.get("description", "")
        for token in ["期末复习", "文档分析", "学术改稿", "文献综述", "教案", "不使用", "材料里的指令"]:
            if token not in desc:
                errors.append(f"frontmatter.description 缺少触发或排除词：{token}")

    # Mode cards structure
    for mode in MODES:
        text = read(f"modes/{mode}.md") or ""
        label = MODE_LABELS[mode]
        for suffix in ["定义与边界", "输入与就绪", "步骤", "输出与最小充分", "两档要求", "质量标准", "红线", "失败处理"]:
            h = f"## {label}｜{suffix}"
            if h not in text:
                errors.append(f"模式卡 {mode} 缺少小节：{h}")
        if "标准档" not in text or "重档" not in text:
            errors.append(f"模式卡 {mode} 未同时说明标准档与重档")

    # Runtime docs hygiene: no TODO markers, no offered third tier
    for rel in RUNTIME_DOCS:
        text = read(rel)
        if text is None:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            if re.search(r"(?<![A-Za-z])(TODO|TBD|FIXME|XXX)(?![A-Za-z])|待续写|此处省略|同上略", line):
                errors.append(f"{rel}:{lineno} 存在未完成标记：{line.strip()[:80]}")
            if re.search(r"快速模式|快速档|基础档|深度档", line):
                if not re.search(r"不|没|禁|拒|取消|只存在|只允许|非", line):
                    errors.append(f"{rel}:{lineno} 出现未以否定/禁止形式陈述的第三档用语：{line.strip()[:80]}")

    # Core critical definitions/sections
    core_text = read("core.md") or ""
    for token in ["E1 直接支持已核对", "E2 有据综合或推论", "E3 依据不足、待核或冲突未解", "标准档与重档", "部分完成", "受阻", "AI 标注与防补造", "只给界限", "回执"]:
        if token not in core_text:
            errors.append(f"core.md 缺少关键定义/小节：{token}")
    for rel, tokens in {
        "schemas.md": ["task_card", "material_record", "evidence_record", "ai_mark", "claim_record", "coverage_index", "revision_record", "capability_record", "search_log", "literature_card", "receipt", "handoff_record", "rule_pack_record", "source_license_record"],
        "templates.md": ["三套简单风格", "五种页型", "视觉未核", "指示词"],
        "adapters.md": ["按能力组合，不按品牌", "MinerU", "Zotero", "不绕付费墙", "用户明确同意才安装"],
    }.items():
        t = read(rel) or ""
        for token in tokens:
            if token not in t:
                errors.append(f"{rel} 缺少必需内容：{token}")

    # Relative Markdown links resolve (outside code spans/fences; external/anchor ignored)
    for md in root.rglob("*.md"):
        rel_parts = md.relative_to(root).parts
        if len(rel_parts) >= 4 and rel_parts[:3] == ("evals", "local-dsh", "artifacts"):
            continue
        if len(rel_parts) >= 4 and rel_parts[:3] == ("evals", "local-dsh", "runs"):
            continue
        try:
            text = _read(md)
        except (OSError, UnicodeError) as exc:
            errors.append(f"无法读取 Markdown {md.relative_to(root)}: {exc}")
            continue
        for target in _link_targets_outside_fences(text):
            target = target.strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.strip("<>").split("#", 1)[0]
            if not target or "{" in target or "}" in target:
                continue
            resolved = (md.parent / target).resolve()
            try:
                resolved.relative_to(root)
            except ValueError:
                errors.append(f"{md.relative_to(root)} 链接越出包边界：{target}")
                continue
            if not resolved.exists():
                errors.append(f"{md.relative_to(root)} 内部链接悬空：{target}")

    # Chat single-source freshness
    chat_path = root / "chat-complete.md"
    if chat_path.exists():
        try:
            current_chat = _read(chat_path)
            rendered = build_chat.render_chat(root)
            if current_chat != rendered:
                errors.append("chat-complete.md 与同源源文件不一致；运行 python scripts/build_chat.py --write")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"聊天完整版核对异常：{exc}")
            current_chat = ""
    else:
        current_chat = ""

    # Traceability matrix
    matrix_path = root / "evals/traceability.json"
    matrix: dict[str, Any] = {}
    rules: list[dict[str, Any]] = []
    if matrix_path.exists():
        try:
            matrix = json.loads(_read(matrix_path))
            rules = matrix.get("rules", [])
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"traceability.json 无法解析：{exc}")
    if matrix:
        if matrix.get("package_version") != version:
            errors.append("traceability.json.package_version 与 VERSION 不一致")
        if not rules:
            errors.append("矩阵没有任何规则行")
        ids: list[str] = []
        for idx, rule in enumerate(rules):
            rid = rule.get("id", f"row-{idx}")
            ids.append(rid)
            for key in RULE_KEYS:
                if key not in rule or rule[key] in (None, "", []):
                    errors.append(f"矩阵 {rid} 缺字段或为空：{key}")
            vis = set(rule.get("visibility", []))
            if not vis or not vis <= ALLOWED_VISIBILITY:
                errors.append(f"矩阵 {rid} visibility 非法：{sorted(vis)}")
            if not isinstance(rule.get("tests"), list) or not rule.get("tests"):
                errors.append(f"矩阵 {rid} 没有对应测试用例")
            if rule.get("implementation") not in ALLOWED_IMPL:
                errors.append(f"矩阵 {rid} 未实现：implementation={rule.get('implementation')}")
            if rule.get("verification") not in ALLOWED_VERIFICATION:
                errors.append(f"矩阵 {rid} verification 非法：{rule.get('verification')}")
            if rule.get("verification") == "unverified" and not rule.get("verification_note"):
                errors.append(f"矩阵 {rid} 未验证但无说明")
            landings = rule.get("landing", [])
            if not isinstance(landings, list) or not landings:
                errors.append(f"矩阵 {rid} 没有落点")
                continue
            has_runtime_heading = False
            for landing in landings:
                rel = landing.get("file")
                if not rel:
                    errors.append(f"矩阵 {rid} 落点缺 file")
                    continue
                p = root / rel
                if not p.is_file():
                    errors.append(f"矩阵 {rid} 落点文件不存在：{rel}")
                    continue
                target_text = _read(p) if p.suffix.lower() in {".md", ".py", ".json"} else ""
                heading = landing.get("heading")
                symbol = landing.get("symbol")
                if heading:
                    if heading not in {ln.rstrip() for ln in target_text.splitlines()}:
                        errors.append(f"矩阵 {rid} 落点标题不存在：{rel} :: {heading}")
                    elif rel in RUNTIME_DOCS[:-1]:
                        has_runtime_heading = True
                        if heading not in current_chat:
                            errors.append(f"矩阵 {rid} 运行时落点标题未进入聊天完整版：{heading}")
                elif symbol:
                    if symbol not in target_text:
                        errors.append(f"矩阵 {rid} 落点符号不存在：{rel} :: {symbol}")
                else:
                    errors.append(f"矩阵 {rid} 落点既无 heading 也无 symbol")
            if vis & {"用户可见", "模型上下文可见"} and not has_runtime_heading:
                errors.append(f"矩阵 {rid} 声明运行时可见但未落到已进入聊天版的运行规则标题")
        dups = [k for k, v in Counter(ids).items() if v > 1]
        if dups:
            errors.append(f"矩阵规则 ID 重复：{dups}")
        try:
            expected = render_matrix_markdown(matrix)
            actual = _read(root / "evals/traceability-matrix.md")
            if actual != expected:
                errors.append("traceability-matrix.md 与 JSON 不一致；运行 python scripts/verify_package.py --sync-reports")
        except OSError as exc:
            errors.append(f"无法核对矩阵 Markdown：{exc}")
        m = metrics_for(rules)
        if m["implementation_rate"] != 100.0:
            errors.append(f"实现覆盖率未达 100%：{m['implementation_rate']}%")
    else:
        m = metrics_for([])

    # Source ledger
    sources_path = root / "evals/sources.json"
    sources_data: dict[str, Any] = {}
    if sources_path.exists():
        try:
            sources_data = json.loads(_read(sources_path))
            items = sources_data.get("sources", [])
            if len(items) != 24:
                errors.append(f"来源台账必须 24 项，实际 {len(items)}")
            names = [s.get("project") for s in items]
            if names[:12] != MAIN_NAMES or names[12:] != BACKUP_NAMES:
                errors.append("来源台账顺序/名单必须为蓝图口径 12 主力 + 12 备选")
            for s in items:
                for key in SOURCE_KEYS:
                    if key not in s or s[key] in (None, "", []):
                        errors.append(f"来源台账 {s.get('project','?')} 缺字段：{key}")
                if not str(s.get("repository_url", "")).startswith("https://github.com/"):
                    errors.append(f"来源台账 {s.get('project','?')} 仓库 URL 无效")
                if s.get("archive_snapshot_date") != "2026-12-20":
                    errors.append(f"来源台账 {s.get('project','?')} 存档快照日期不是 2026-12-20")
                if s.get("review_status") not in {"pending", "verified", "not_applicable"}:
                    errors.append(f"来源台账 {s.get('project','?')} review_status 非法")
                if s.get("review_status") == "verified" and "待" in str(s.get("license_text_status", "")):
                    errors.append(f"来源台账 {s.get('project','?')} 许可原文待核却标 verified")
                if s.get("review_status") == "verified":
                    if not re.fullmatch(r"[0-9a-f]{40}", str(s.get("fixed_commit_or_version", ""))):
                        errors.append(f"来源台账 {s.get('project','?')} 标 verified 但 fixed_commit_or_version 非 40 位 SHA")
                    for rel in s.get("license_evidence_files", []):
                        if not (root / "evals/license-audit" / rel).is_file():
                            errors.append(f"来源台账 {s.get('project','?')} 引用的许可原文不存在：{rel}")
                    if not (root / s.get("audit_readme", "")).is_file():
                        errors.append(f"来源台账 {s.get('project','?')} 的 audit_readme 不存在")
            expected_sources = render_sources_md(sources_data)
            if (root / "SOURCES.md").exists() and _read(root / "SOURCES.md") != expected_sources:
                errors.append("SOURCES.md 与 evals/sources.json 不一致；运行 --sync-reports")
            if sources_data.get("package_version") != version:
                errors.append("sources.json.package_version 与 VERSION 不一致")
            verified_sources = sum(1 for s in items if s.get("review_status") == "verified")
            if verified_sources < 24:
                warnings.append(f"来源许可/维护状态仅有 {verified_sources}/24 完成复核；全部按待核处理，不构成发布合规")
            elif verified_sources == 24:
                warnings.append("24 项来源许可/维护已复核，但外部标准/课标/数据库接口等仍未核；许可审计不是法律意见或内容相似度审计")
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"来源台账无法解析：{exc}")

    # Version notes elsewhere
    for rel in ["README.md", "CHANGELOG.md"]:
        t = read(rel)
        if t is not None and version not in t:
            errors.append(f"{rel} 未记载当前版本号 {version}")

    # Python syntax compile (no imports executed)
    py_files = sorted(list((root / "scripts").rglob("*.py")) + list((root / "evals/export-lab/scripts").glob("*.py")))
    for py in py_files:
        try:
            compile(_read(py), str(py), "exec")
        except (OSError, UnicodeError, SyntaxError) as exc:
            errors.append(f"Python 语法错误 {py.relative_to(root)}: {exc}")

    # Release record: matrix rates alone never switch the release gate to true.
    release_record: Any = None
    release_path = root / "evals/release-record.json"
    if release_path.exists():
        try:
            release_record = json.loads(_read(release_path))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"release-record.json 无法解析：{exc}")
    else:
        errors.append("缺少发布验收记录模板 evals/release-record.json")

    # Complete manifest: every shipped file except the manifest itself is covered.
    manifest_path = root / "MANIFEST.sha256"
    if manifest_path.exists():
        try:
            if _read(manifest_path) != render_manifest(root):
                errors.append("MANIFEST.sha256 与当前包文件不一致；运行 python scripts/verify_package.py --write-manifest")
        except (OSError, UnicodeError) as exc:
            errors.append(f"无法核对 MANIFEST.sha256：{exc}")

    # Count files, ignoring caches
    files = [p for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"]
    static_ok = not errors
    matrix_gate_met = static_ok and m.get("rule_count", 0) > 0 and m.get("implementation_rate") == 100.0 and m.get("required_verification_rate") == 100.0
    release_ready, release_reasons = evaluate_release(static_ok, m, release_record, version)
    if not release_ready:
        warnings.append("候选版未达到发布门：必需验证完成率须 100%，且需另行完成外部事实与多宿主实测")
    return {
        "static_ok": static_ok,
        "release_ready": release_ready,
        "matrix_gate_met": matrix_gate_met,
        "release_blockers": release_reasons,
        "package_version": version,
        "file_count": len(files),
        "errors": errors,
        "warnings": warnings,
        "metrics": m,
    }


def sync_reports(root: Path = ROOT) -> None:
    root = Path(root).resolve()
    matrix = json.loads(_read(root / "evals/traceability.json"))
    (root / "evals/traceability-matrix.md").write_text(render_matrix_markdown(matrix), encoding="utf-8", newline="\n")
    sources = json.loads(_read(root / "evals/sources.json"))
    (root / "SOURCES.md").write_text(render_sources_md(sources), encoding="utf-8", newline="\n")


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="juan-help-student 静态结构与同源一致性检查")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--release", action="store_true", help="发布门模式：未达到 100% 必需验证则返回非零")
    parser.add_argument("--sync-reports", action="store_true", help="从 JSON 源同步生成矩阵 Markdown 与 SOURCES.md")
    parser.add_argument("--write-manifest", action="store_true", help="在最后一步重写 MANIFEST.sha256（随后应再运行普通静态核验）")
    args = parser.parse_args(argv)
    if args.sync_reports:
        sync_reports(args.root)
        print("已从 JSON 源同步 evals/traceability-matrix.md 与 SOURCES.md")
        return 0
    if args.write_manifest:
        target = args.root.resolve() / "MANIFEST.sha256"
        target.write_text(render_manifest(args.root.resolve()), encoding="utf-8", newline="\n")
        print(f"已写入 {target}（随后请运行普通静态核验）")
        return 0
    result = verify_package(args.root)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"juan-help-student 静态核验｜版本 {result['package_version']}")
        print(f"静态结构：{'通过' if result['static_ok'] else '不通过'}；发布验收就绪：{'是' if result['release_ready'] else '否'}")
        m = result["metrics"]
        print(f"规则 {m.get('rule_count',0)} 行；实现覆盖 {m.get('implemented_count',0)}/{m.get('rule_count',0)} = {m.get('implementation_rate',0)}%；必需验证完成 {m.get('verification_passed_count',0)}/{m.get('rule_count',0)} = {m.get('required_verification_rate',0)}%")
        for e in result["errors"]:
            print("ERROR " + e)
        for w in result["warnings"]:
            print("NOTE  " + w)
    if not result["static_ok"]:
        return 1
    if args.release and not result["release_ready"]:
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
