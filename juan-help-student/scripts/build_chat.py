#!/usr/bin/env python3
"""Build the self-contained chat edition from the single rule source.

No third-party dependencies. The generated file is a build artifact: edit the
source documents, then run this script again. `--check` verifies freshness.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE_SOURCES = [
    "SKILL.md",
    "core.md",
    "modes/exam-review.md",
    "modes/document-analysis.md",
    "modes/academic-revision.md",
    "modes/literature-review.md",
    "modes/lesson-design.md",
    "schemas.md",
    "templates.md",
    "adapters.md",
    "packs/README.md",
]
DELIVERY_GATE_HEADING = "## 发出前最后一眼（回执前的硬闸门）"
READING_GATE = (
    "> **读取闸门（先于任务）**：本文件是完整的聊天合订本。开始前请尽量完整读取；"
    "工具只能返回部分、输出被截断或上下文装不下时，按续读位置继续，直到读完或能确认实际可见范围。"
    "至少要看到共同核心、当前模式卡和本任务关键材料；看不到这些，就停下说明缺什么并请用户补。"
    "若缺的只是与当前任务无关的部分，可在标明可见范围后继续，不受影响的部分不因文件未全读而停。"
    "不得只读前 1000 行、摘要或标题就说全文已读；上下文压缩、续接后同样核对，摘要不能冒充全文。"
)
LICENSE_NOTICE = (
    "## 许可与版权（不属于操作规则）\n\n"
    "本文件的原创内容采用 **PolyForm Noncommercial License 1.0.0**。\n"
    "许可网址：https://polyformproject.org/licenses/noncommercial/1.0.0\n"
    "Required Notice: Copyright (c) 2026 Juan。商业授权咨询：1285816055@qq.com。\n"
)


def read_version(root: Path = ROOT) -> str:
    return (root / "VERSION").read_text(encoding="utf-8-sig").strip()


def sources_for(root: Path = ROOT) -> list[str]:
    """Return the ordered source list, including any future verified pack files.

    New packs added as `packs/*.md` (other than README.md) automatically join
    the chat edition, so a pack cannot exist only in the Skill package while
    silently missing from the chat carrier.
    """
    sources = list(BASE_SOURCES)
    packs_dir = root / "packs"
    if packs_dir.is_dir():
        extras = sorted(
            p.relative_to(root).as_posix()
            for p in packs_dir.glob("*.md")
            if p.name.lower() != "readme.md"
        )
        for rel in extras:
            if rel not in sources:
                sources.append(rel)
    return sources


def strip_frontmatter(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n").lstrip("\ufeff")
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + len("\n---\n") :].lstrip("\n")
    return text


def delivery_gate(root: Path = ROOT) -> str:
    """Return the final gate verbatim from SKILL.md (single source of truth)."""
    text = (root / "SKILL.md").read_text(encoding="utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    index = text.rfind(DELIVERY_GATE_HEADING)
    if index < 0:
        raise ValueError("SKILL.md 缺少交付末尾闸门：" + DELIVERY_GATE_HEADING)
    gate = text[index:].strip()
    if gate.count("- [ ] ") < 5:
        raise ValueError("交付末尾闸门应有五个自检项")
    return gate + "\n"


def render_chat(root: Path = ROOT) -> str:
    version = read_version(root)
    parts = [
        "<!-- GENERATED FILE：由 scripts/build_chat.py 从同源规则生成，请勿手改；修改源文件后重建。 -->",
        "# juan-help-student（救命学生）· 聊天完整版",
        "",
        READING_GATE,
        "",
        f"> 版本：`{version}`｜载体：纯聊天/无原生 Skill 加载器｜状态：制作候选版；真实宿主抽查记录见 README，完整发布验收尚未通过",
        "> 用法：把本文件全文粘贴或作为附件带入上下文。先按正文路由，只执行相关模式卡；不执行无关卡。"
        "需要落账、回执或导出时使用本文内自带的字段与模板。读不到某段时请求补充或停下，不凭记忆补齐。",
        "",
        "## 拼装来源（同源，只读）",
        "",
        "本文依次包含：入口、共同核心、五张模式卡、字段定义、产出模板、宿主适配、规则包说明。"
        "规则版本以文首为准；生成物中的来源分隔注释仅用于核对，不是额外规则。",
        "",
    ]
    for idx, rel in enumerate(sources_for(root), 1):
        path = root / rel
        text = path.read_text(encoding="utf-8-sig")
        if rel == "SKILL.md":
            text = strip_frontmatter(text)
        text = text.replace("\r\n", "\n").replace("\r", "\n").strip() + "\n"
        parts.append(f"\n<!-- SOURCE-PART {idx:02d}: {rel} -->\n")
        parts.append(text)
    rendered = "\n".join(parts).rstrip() + "\n"
    rendered += "\n---\n\n<!-- 末尾复现入口闸门：与 SKILL.md 同文，放在最后供回执前再扫一眼 -->\n" + delivery_gate(root)
    rendered += "\n---\n\n" + LICENSE_NOTICE
    return rendered


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="生成或核对聊天完整版（同源拼装）")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="写入包根 chat-complete.md")
    mode.add_argument("--check", action="store_true", help="核对现有 chat-complete.md 是否与源一致")
    parser.add_argument("--root", type=Path, default=ROOT, help="包根目录（默认脚本上一级）")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    rendered = render_chat(root)
    target = root / "chat-complete.md"
    if args.write:
        target.write_text(rendered, encoding="utf-8", newline="\n")
        print(f"已生成 {target} ({len(rendered)} chars)")
        return 0
    if args.check:
        if not target.exists():
            print("失败：chat-complete.md 不存在", file=sys.stderr)
            return 1
        actual = target.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
        if actual != rendered:
            print("失败：chat-complete.md 与同源源文件不一致，请重建", file=sys.stderr)
            return 1
        print(f"通过：chat-complete.md 与 {len(sources_for(root))} 个源文件同源一致")
        return 0
    sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
