# 来源与许可台账（24 项目逐项）

> 由 `evals/sources.json` 生成，`scripts/verify_package.py --sync-reports`；请勿手改。字段定义见 `schemas.md` 的 `source_license_record`。

- 包版本：`0.4.0-candidate.11`；原调研存档日期：**2026-12-20**；来源许可复核日期：**2026-12-21**；整理日期：2026-12-21。
- **许可/维护状态：24/24 `verified`。** 2026-12-21 实时读取 GitHub 元数据并固定到各项目 40 位提交 SHA；24 份主许可与 26 份附加/通知原文均已保存、逐字节哈希复核。原始 API/路径树/行号证据见 `evals/license-audit/`。
- **外部标准仍待核**：参考文献/课标现行版本、数据库接口/授权边界等不在本次 24 项目许可复核内；`packs/` 保持空，不写已核标准结论。
- 共 **24** 项：主力 12、备选 12；许可以原文与固定版本复核为 `verified` 的数量：**24/24**。
- **复用原则**：本包不复制任何项目的代码、prompt 正文、脚本、语料或受许可限制的文本；只独立实现经蓝图吸收的通用机制。下列 `actual_use`/`landing_files` 记录机制借鉴去向，不是对上游表达的复制声明。许可审计只核对上游固定提交原文，不核验候选包内容相似度，也不是法律意见或具体部署合规意见。
- **重写不能单独证明义务已满足**：即使重写，也不能据此宣称不承担署名、许可、通知或同方式共享等义务；未来任何复用均须对照许可证原文与固定版本逐项审计。
- **实际并入前仍须内容级审计**：本包未并入上游代码/文本/资产/依赖；若未来复用任何内容，须另核具体版本条款并履行对应 NOTICE、源码提供、署名、非商业/相同方式共享等义务。
- 审计 JSON：`evals/license-audit/audit.json`；详细原文行号与说明：`evals/license-audit/README.md`；时间窗口：API {'first': 'Mon, 21 Dec 2026 11:59:31 +0000', 'last': 'Mon, 21 Dec 2026 12:01:05 +0000'}；Git {'first': '2026-12-21T12:03:52.787401Z', 'last': '2026-12-21T12:05:02.964917Z'}。

## 总览

| # | 项目 | 类别 | 存档★ → 当前★ | 存档推送 → 当前推送 | 实读主许可 | 固定 commit | 与存档标签 | 复核 |
|---|---|---|---|---|---|---|---|---|
| 1 | Bruce-lhq/exam-review | 主力 | 3 → 3 | 2026-09-29 → 2026-09-29 | MIT（MIT License） | ce5cccb0bc41 | 一致 | verified |
| 2 | hanktwe21/course-review-pack | 主力 | 1 → 1 | 2026-12-01 → 2026-12-01 | MIT（MIT License） | 4a24ab1dea26 | 一致 | verified |
| 3 | Johnson-Durui/Companion-Space | 主力 | 1026 → 1031 | 2026-12-13 → 2026-12-13 | Apache-2.0（Apache License 2.0） | 71065596cdfc | 含义变化 | verified |
| 4 | opendatalab/MinerU | 主力 | 85464 → 85502 | 2026-12-20 → 2026-12-21 | LicenseRef-MinerU-Open-Source-License（MinerU Open Source License (Apache License 2.0 with additional terms)） | b9dce50fb3e5 | 一致 | verified |
| 5 | Donglai-Wang/scholar-board | 主力 | 708 → 730 | 2026-12-11 → 2026-12-11 | MIT（MIT License） | 6760b5c3f503 | 一致 | verified |
| 6 | stanford-oval/storm | 主力 | 32072 → 32080 | 2025-09-30 → 2025-09-30 | MIT（MIT License） | fb951af7744d | 一致 | verified |
| 7 | 54yyyu/zotero-mcp | 主力 | 6502 → 6507 | 2026-12-12 → 2026-12-12 | MIT（MIT License (root; server and CLI)） | 9c67ea98631c | 含义变化 | verified |
| 8 | WenyuChiou/ai-research-skills | 主力 | 756 → 758 | 2026-12-20 → 2026-12-20 | MIT（MIT License） | 7008b5f98bd9 | 一致 | verified |
| 9 | Adkid-Zephyr/anti-defensive-writing-Skill | 主力 | 8304 → 8330 | 2026-11-15 → 2026-11-15 | MIT（MIT License） | e65bd9d8bf8e | 一致 | verified |
| 10 | zh4men9/academic-deai-zh | 主力 | 11 → 11 | 2026-04-08 → 2026-04-08 | MIT（MIT License） | 3229a0292938 | 一致 | verified |
| 11 | tizzy916/humanities-writing-companion | 主力 | 546 → 547 | 2026-09-22 → 2026-09-22 | CC-BY-NC-4.0（Creative Commons Attribution-NonCommercial 4.0 International） | e097ff629f65 | 一致 | verified |
| 12 | Dragon-01-you/lesson-plan-skill | 主力 | 5 → 5 | 2026-08-06 → 2026-08-06 | MIT（MIT License） | 6a9e62b8ec89 | 一致 | verified |
| 13 | CaviraOSS/PageLM | 备选 | 2090 → 2091 | 2026-12-20 → 2026-12-20 | NOASSERTION（PageLM Community License） | 621538201040 | 一致 | verified |
| 14 | ctrlaltwill/LearnKit | 备选 | 190 → 190 | 2026-10-31 → 2026-10-31 | MIT（MIT License） | c0cf9426e5a3 | 一致 | verified |
| 15 | ECuiDev/obsidian-quiz-generator | 备选 | 174 → 174 | 2024-11-13 → 2024-11-13 | MIT（MIT License） | affe7a869fbe | 一致 | verified |
| 16 | Feathersgh/anki-card-skill | 备选 | 15 → 15 | 2026-04-03 → 2026-04-03 | MIT（MIT License） | d7a2aa6bc145 | 一致 | verified |
| 17 | open-spaced-repetition/fsrs4anki | 备选 | 4168 → 4171 | 2026-08-14 → 2026-08-14 | MIT（MIT License） | ff7c85cee735 | 一致 | verified |
| 18 | markmap/markmap | 备选 | 13396 → 13404 | 2026-12-17 → 2026-12-17 | MIT（MIT License） | af00ac5d581f | 一致 | verified |
| 19 | papersgpt/papersgpt-for-zotero | 备选 | 2734 → 2734 | 2026-12-14 → 2026-12-21 | AGPL-3.0-or-later（GNU Affero General Public License v3.0 or later） | dfe1b19016a8 | 含义变化 | verified |
| 20 | WUBING2023/PaperSpine | 备选 | 6628 → 6636 | 2026-12-07 → 2026-12-07 | MIT（MIT License） | fc38fab29c0f | 一致 | verified |
| 21 | DawnJson/zh-paper-polish | 备选 | 6 → 6 | 2026-10-11 → 2026-10-11 | CC-BY-NC-SA-4.0（Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International） | 04ca31672168 | 一致 | verified |
| 22 | dengzhe-hou/Research-Writing-Prompts | 备选 | 37 → 39 | 2026-12-01 → 2026-12-01 | CC-BY-4.0（Creative Commons Attribution 4.0 International (project-authored content); MIT for designated code） | 158fa3a9ac36 | 含义变化 | verified |
| 23 | harshaneel/humanize | 备选 | 679 → 680 | 2026-09-22 → 2026-09-22 | MIT（MIT License） | 9c3dec34dc8e | 一致 | verified |
| 24 | alfonso0512/research-writing-skill | 备选 | 612 → 611 | 2026-07-15 → 2026-07-15 | MIT（MIT License） | 71ccc6a12654 | 一致 | verified |

## 逐项记录

### 01. Bruce-lhq/exam-review

- **仓库 URL**：https://github.com/Bruce-lhq/exam-review
- **类别**：主力
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★3；2026-09-29
- **当前星标/当前推送/归档**：★3；2026-09-29T13:47:35Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：ce5cccb0bc415268d010c16cf2cd1aca846bfa69
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/bruce-lhq__exam-review.txt
- **实际借鉴/使用内容（机制层面）**：课程类型诊断、逐项确认/假设留痕、覆盖与增量续接、可自测复习包与代表题校准等机制；未搬运 HTML、模板或提示词。
- **本包落点**：modes/exam-review.md、core.md、schemas.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/bruce-lhq__exam-review__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未并入其代码、HTML 模板或提示词。
- **审计备注/特殊发现主题**：标准 MIT；Copyright (c) 2026 Haoqi Li。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 02. hanktwe21/course-review-pack

- **仓库 URL**：https://github.com/hanktwe21/course-review-pack
- **类别**：主力
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★1；2026-12-01
- **当前星标/当前推送/归档**：★1；2026-12-01T11:11:36Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：4a24ab1dea264cd7fe1fe47e713fb50b36832f33
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/hanktwe21__course-review-pack.txt
- **实际借鉴/使用内容（机制层面）**：先盘点并报缺口、公式带适用条件、例题代入验算、拒绝复习时间表填充、答案与评分点。
- **本包落点**：modes/exam-review.md、templates.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/hanktwe21__course-review-pack__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未并入其代码或文本。
- **审计备注/特殊发现主题**：标准 MIT；Copyright (c) 2026 Hank Tian。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 03. Johnson-Durui/Companion-Space

- **仓库 URL**：https://github.com/Johnson-Durui/Companion-Space
- **类别**：主力
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★1026；2026-12-13
- **当前星标/当前推送/归档**：★1031；2026-12-13T12:29:27Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：Apache-2.0
- **存档标签核对**：含义变化
- **实读主许可证**：Apache-2.0 — Apache License 2.0；主文件：LICENSE（共 7 份）
- **固定版本/commit**：71065596cdfca4eaf9f1d6aff29650281f0eee30
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/johnson-durui__companion-space.txt
- **实际借鉴/使用内容（机制层面）**：来源可回溯、先核验再讲解、易错点归因复测；不借桌面应用、导师形象或代码资产。
- **本包落点**：modes/exam-review.md、core.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/johnson-durui__companion-space__LICENSE.txt、licenses/johnson-durui__companion-space__NOTICE.txt、licenses/johnson-durui__companion-space__assets__THIRD_PARTY_NOTICES.md.txt、licenses/johnson-durui__companion-space__assets__avatars__LICENSES.md.txt、licenses/johnson-durui__companion-space__assets-archive__motions__LICENSE-CC0.txt.txt、licenses/johnson-durui__companion-space__assets__fonts__LICENSES__geist-OFL-1.1.txt.txt、licenses/johnson-durui__companion-space__assets__fonts__LICENSES__noto-sans-sc-OFL-1.1.txt.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 7 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：根源代码 Apache-2.0（若复用须保留 LICENSE/NOTICE 并履行通知）；NOTICE 明确角色、视频、语音、字体等资产另有条款，部分标 NOT Apache-2.0 且 allow_redistribution:false，CC0 只覆盖归档 motions 的四个文件。本包未取用其代码、桌面应用、导师形象或任何资产。
- **审计备注/特殊发现主题**：根 LICENSE 为完整标准 Apache-2.0，适用于源代码；NOTICE 将第三方软件、角色与字体等资产分层，部分内置资产明示 NOT Apache-2.0。｜主题：layered_code_and_assets、bundled_assets_vary_and_some_forbid_redistribution、archived_motions_cc0_scope_is_narrow
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 04. opendatalab/MinerU

- **仓库 URL**：https://github.com/opendatalab/MinerU
- **类别**：主力
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★85464；2026-12-20
- **当前星标/当前推送/归档**：★85502；2026-12-21T09:23:28Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：Apache-2.0 + 附加条款
- **存档标签核对**：一致
- **实读主许可证**：LicenseRef-MinerU-Open-Source-License — MinerU Open Source License (Apache License 2.0 with additional terms)；主文件：LICENSE.md（共 14 份）
- **固定版本/commit**：b9dce50fb3e5abd057003d83032cc7728e776df7
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/opendatalab__mineru.txt
- **实际借鉴/使用内容（机制层面）**：按文档复杂度分档解析、保留版面/表格/公式解析置信、把解析器做可选适配；未安装或调用其代码/模型。
- **本包落点**：adapters.md、modes/document-analysis.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/opendatalab__mineru__LICENSE.md.txt、licenses/opendatalab__mineru__mineru__resources__epub_preview__EPUBJS-LICENSE.txt、licenses/opendatalab__mineru__mineru__resources__epub_preview__JSZIP-LICENSE.txt、licenses/opendatalab__mineru__mineru__resources__gradio_upload.LICENSE.txt、licenses/opendatalab__mineru__mineru__resources__pdf_preview__vendor__pdfjs__LICENSE.txt、licenses/opendatalab__mineru__mineru__resources__pdf_preview__vendor__pdfjs__cmaps__LICENSE.txt、licenses/opendatalab__mineru__mineru__resources__pdf_preview__vendor__pdfjs__standard_fonts__LICENSE_FOXIT.txt、licenses/opendatalab__mineru__mineru__resources__pdf_preview__vendor__pdfjs__standard_fonts__LICENSE_LIBERATION.txt、licenses/opendatalab__mineru__mineru__resources__pdf_preview__vendor__pdfjs__wasm__LICENSE_JBIG2.txt、licenses/opendatalab__mineru__mineru__resources__pdf_preview__vendor__pdfjs__wasm__LICENSE_OPENJPEG.txt、licenses/opendatalab__mineru__mineru__resources__pdf_preview__vendor__pdfjs__wasm__LICENSE_PDFJS_JBIG2.txt、licenses/opendatalab__mineru__mineru__resources__pdf_preview__vendor__pdfjs__wasm__LICENSE_PDFJS_OPENJPEG.txt、licenses/opendatalab__mineru__mineru__resources__pdf_preview__vendor__pdfjs__wasm__LICENSE_PDFJS_QCMS.txt、licenses/opendatalab__mineru__mineru__resources__pdf_preview__vendor__pdfjs__wasm__LICENSE_QCMS.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 14 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：自定义 LicenseRef-MinerU-Open-Source-License（Apache-2.0 + 附加条款）：MAU>1亿或月收入>2000万美元门槛须先取得单独商业许可；向第三方提供在线服务须显著标明使用 MinerU；违规自动终止；另有 13 份随仓第三方/字体许可。本包未集成/调用/分发其代码、模型或资源。
- **审计备注/特殊发现主题**：双语简短自定义许可：以 Apache-2.0 为基础并附加商业门槛、在线服务标识和自动终止条款；不是未修改的 Apache-2.0。｜主题：custom_license_identification、additional_commercial_thresholds、online_service_attribution、automatic_termination、scope_and_separate_contributor_agreement、vendored_third_party_licenses
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 05. Donglai-Wang/scholar-board

- **仓库 URL**：https://github.com/Donglai-Wang/scholar-board
- **类别**：主力
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★708；2026-12-11
- **当前星标/当前推送/归档**：★730；2026-12-11T01:15:18Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：6760b5c3f50339635c21086d01164cab4b75a1ca
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/donglai-wang__scholar-board.txt
- **实际借鉴/使用内容（机制层面）**：AI 写入先建议、用户确认；不确定内容显式标注；写作类只给意见/改稿不代写。
- **本包落点**：core.md、modes/academic-revision.md、modes/lesson-design.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/donglai-wang__scholar-board__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未并入其代码。
- **审计备注/特殊发现主题**：标准 MIT；Copyright (c) 2026 汪东来 (Donglai Wang)。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 06. stanford-oval/storm

- **仓库 URL**：https://github.com/stanford-oval/storm
- **类别**：主力
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★32072；2025-09-30
- **当前星标/当前推送/归档**：★32080；2025-09-30T18:07:21Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：fb951af7744dab086e34962e9bc6fe878e145f83
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/stanford-oval__storm.txt
- **实际借鉴/使用内容（机制层面）**：多视角清单、先检索大纲后有据成文、关键论断挂引用、人机协同关口；不复制代码/提示词。
- **本包落点**：modes/literature-review.md、templates.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/stanford-oval__storm__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未并入其代码或提示词。
- **审计备注/特殊发现主题**：标准 MIT；Copyright (c) 2024 Stanford Open Virtual Assistant Lab。pushed_at 仍为 2025-09-30，仓库未归档。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 07. 54yyyu/zotero-mcp

- **仓库 URL**：https://github.com/54yyyu/zotero-mcp
- **类别**：主力
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★6502；2026-12-12
- **当前星标/当前推送/归档**：★6507；2026-12-12T22:56:52Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：含义变化
- **实读主许可证**：MIT — MIT License (root; server and CLI)；仓库表达式：MIT AND AGPL-3.0-or-later；主文件：LICENSE（共 2 份）
- **固定版本/commit**：9c67ea98631ccecb9090d048a8f91cbb1d6382b6
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/54yyyu__zotero-mcp.txt
- **实际借鉴/使用内容（机制层面）**：Zotero 可选适配、条目/全文/页定位、DOI 去重、撤稿提醒仅作人工复核线索；未接入或复制代码。
- **本包落点**：adapters.md、modes/literature-review.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/54yyyu__zotero-mcp__LICENSE.txt、licenses/54yyyu__zotero-mcp__plugin__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 2 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：根 LICENSE（MCP server/zotero-cli）为 MIT；plugin/ 为完整 AGPL-3.0-or-later（§4/5/6/13 等分发/修改/对应源代码/修改版远程交互义务），README 还将可选 semantic/pdf 的 PyMuPDF 标为 AGPL。本包未接入/复制任何代码或插件。
- **审计备注/特殊发现主题**：分层：根 LICENSE 为 MIT（MCP server 与 zotero-cli）；plugin/ 为 AGPL-3.0-or-later。不可把整仓简写为单一 MIT。｜主题：layered_root_mit_and_plugin_agpl、plugin_agpl_and_optional_dependency_note
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 08. WenyuChiou/ai-research-skills

- **仓库 URL**：https://github.com/WenyuChiou/ai-research-skills
- **类别**：主力
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★756；2026-12-20
- **当前星标/当前推送/归档**：★758；2026-12-20T08:27:15Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：7008b5f98bd90868fce01703125fc1753dddd34a
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/wenyuchiou__ai-research-skills.txt
- **实际借鉴/使用内容（机制层面）**：论断—证据锁定表、人工关口、跨会话状态、静态检查不等于真实运行验证；不复制 18 个 SKILL.md 内容。
- **本包落点**：core.md、schemas.md、evals/acceptance-checklist.md、modes/literature-review.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/wenyuchiou__ai-research-skills__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未复制其 18 个 SKILL.md/代码。
- **审计备注/特殊发现主题**：标准 MIT；Copyright (c) 2026 Wenyu Chiou。docs/img/logos/mit-license.svg 是徽标图形，不是另一份许可文本。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 09. Adkid-Zephyr/anti-defensive-writing-Skill

- **仓库 URL**：https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill
- **类别**：主力
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★8304；2026-11-15
- **当前星标/当前推送/归档**：★8330；2026-11-15T10:23:25Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：e65bd9d8bf8ed8b9af809e5aff8237d76370876d
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/adkid-zephyr__anti-defensive-writing-skill.txt
- **实际借鉴/使用内容（机制层面）**：主张—证据一致而非盲删限定、场景限定克制、先诊断后最小改动；未复制其规则文本/prompt。
- **本包落点**：modes/academic-revision.md、core.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/adkid-zephyr__anti-defensive-writing-skill__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未复制其提示词或规则文本。
- **审计备注/特殊发现主题**：标准 MIT；Copyright (c) 2026 Adkid-Zephyr。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 10. zh4men9/academic-deai-zh

- **仓库 URL**：https://github.com/zh4men9/academic-deai-zh
- **类别**：主力
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★11；2026-04-08
- **当前星标/当前推送/归档**：★11；2026-04-08T06:46:01Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：3229a029293839ac5d693a303e813bed6fc9d89a
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/zh4men9__academic-deai-zh.txt
- **实际借鉴/使用内容（机制层面）**：透明报告、改动风险分级/高风险保守、明确不做什么、不承诺过检测；未复制其提示词或文本。
- **本包落点**：modes/academic-revision.md、evals/README.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/zh4men9__academic-deai-zh__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未复制其提示词或文本。
- **审计备注/特殊发现主题**：标准 MIT；版权行为 Copyright (c) 2026（原文未写权利人名称）。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 11. tizzy916/humanities-writing-companion

- **仓库 URL**：https://github.com/tizzy916/humanities-writing-companion
- **类别**：主力
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★546；2026-09-22
- **当前星标/当前推送/归档**：★547；2026-09-22T02:55:46Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：CC BY-NC 4.0
- **存档标签核对**：一致
- **实读主许可证**：CC-BY-NC-4.0 — Creative Commons Attribution-NonCommercial 4.0 International；主文件：LICENSE（共 1 份）
- **固定版本/commit**：e097ff629f6575af1b2ec129afa7b23f30d2a39c
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/tizzy916__humanities-writing-companion.txt
- **实际借鉴/使用内容（机制层面）**：只独立吸收保留作者声音、按阶段工作、AI 使用披露的思路；未复制任何提示词、结构文本或独特编排用于商用。
- **本包落点**：modes/academic-revision.md、templates.md
- **复用方式**：仅独立吸收方法；不复制表达/结构文本/脚本/语料阈值，需复用另行取得授权
- **许可证原文证据（evals/license-audit/ 下）**：licenses/tizzy916__humanities-writing-companion__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：CC BY-NC 4.0：复制/分享/改编限非商业目的，须署名并保留版权、许可、免责声明、来源链接等，不得附加限制。本包只独立吸收方法，未复制任何提示词、结构文本或脚本。
- **审计备注/特殊发现主题**：根 LICENSE 是完整 CC BY-NC 4.0 法律文本；GitHub API 返回 Other/NOASSERTION，但实际原文及仓库元数据均指向该许可。｜主题：cc_by_nc_4_0_identification、noncommercial_and_attribution_conditions
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 12. Dragon-01-you/lesson-plan-skill

- **仓库 URL**：https://github.com/Dragon-01-you/lesson-plan-skill
- **类别**：主力
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★5；2026-08-06
- **当前星标/当前推送/归档**：★5；2026-08-06T15:04:56Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：6a9e62b8ec89bd4301e9dc36f7bdf7feb2e2c891
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/dragon-01-you__lesson-plan-skill.txt
- **实际借鉴/使用内容（机制层面）**：可观察目标、目标—活动—评价对齐、可能误解与差异化、量规和质量清单的结构骨架；本土化为中文课堂并拒绝“几分钟保证有效”话术，未复制示例文案。
- **本包落点**：modes/lesson-design.md、templates.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/dragon-01-you__lesson-plan-skill__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未复制其示例文案或代码。
- **审计备注/特殊发现主题**：标准 MIT；Copyright (c) 2026 Dragon-01-you。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 13. CaviraOSS/PageLM

- **仓库 URL**：https://github.com/CaviraOSS/PageLM
- **类别**：备选
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★2090；2026-12-20
- **当前星标/当前推送/归档**：★2091；2026-12-20T13:36:37Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：社区许可证（非标准）
- **存档标签核对**：一致
- **实读主许可证**：NOASSERTION — PageLM Community License；主文件：LICENSE.md（共 1 份）
- **固定版本/commit**：621538201040a116b7deb86aaab109347711133f
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/caviraoss__pagelm.txt
- **实际借鉴/使用内容（机制层面）**：一份素材多产物形态的“按目的选择”开关、卡片/测验可选输出；未用其代码、康奈尔格式正文或播客方案。
- **本包落点**：modes/exam-review.md、core.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/caviraoss__pagelm__LICENSE.md.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：PageLM Community License（非标准，NOASSERTION）：有限、非排他、不可转让、可撤销，限个人/教育/非商业研究；未经书面许可禁止再分发源代码或二进制；商业使用前须先签书面收入分成协议；第7条扩及部分/算法/设计模式；违约立即终止。本包未用其代码、康奈尔正文或播客方案。
- **审计备注/特殊发现主题**：自定义社区许可，无标准 SPDX 标识；限制用途、再分发与商业使用，并有收入分成及终止条款。｜主题：custom_source_available_license、purpose_and_redistribution_limits、commercial_revenue_share_and_partial_use
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 14. ctrlaltwill/LearnKit

- **仓库 URL**：https://github.com/ctrlaltwill/LearnKit
- **类别**：备选
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★190；2026-10-31
- **当前星标/当前推送/归档**：★190；2026-10-31T12:33:56Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE.md（共 2 份）
- **固定版本/commit**：c0cf9426e5a3628287225d404b096c754f62a243
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/ctrlaltwill__learnkit.txt
- **实际借鉴/使用内容（机制层面）**：卡片链接出处、AI 可选层与最小数据暴露（只给当前材料）；未依赖 Obsidian 实现。
- **本包落点**：adapters.md、modes/exam-review.md、core.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/ctrlaltwill__learnkit__LICENSE.md.txt、licenses/ctrlaltwill__learnkit__NOTICES.md.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 2 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：根 MIT；NOTICES.md 列第三方组件（含 Apache-2.0、MPL-2.0 OR Apache-2.0、ISC 等），若再分发含捆绑依赖/资产的构建须履行各自通知。本包未用其代码或资产。
- **审计备注/特殊发现主题**：根 LICENSE 为 MIT（Copyright (c) 2026 William Guy）；NOTICES.md 记录运行时/文档依赖及资产的多类第三方许可。｜主题：third_party_notices_are_separate
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 15. ECuiDev/obsidian-quiz-generator

- **仓库 URL**：https://github.com/ECuiDev/obsidian-quiz-generator
- **类别**：备选
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★174；2024-11-13
- **当前星标/当前推送/归档**：★174；2024-11-13T02:20:59Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：affe7a869fbee1debf3197e10d8f9f953ecb194a
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/ecuidev__obsidian-quiz-generator.txt
- **实际借鉴/使用内容（机制层面）**：题型/题量由用户/任务决定而非 AI 随意、混合题型与可回存的测验产物；未复制插件/代码。
- **本包落点**：modes/exam-review.md、schemas.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/ecuidev__obsidian-quiz-generator__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未用其插件/代码。
- **审计备注/特殊发现主题**：标准 MIT；Copyright (c) 2024 Edward Cui。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 16. Feathersgh/anki-card-skill

- **仓库 URL**：https://github.com/Feathersgh/anki-card-skill
- **类别**：备选
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★15；2026-04-03
- **当前星标/当前推送/归档**：★15；2026-04-03T15:02:56Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：d7a2aa6bc14544e5442a28f174ebdd54f5bbac21
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/feathersgh__anki-card-skill.txt
- **实际借鉴/使用内容（机制层面）**：最小信息制卡、一卡一考点、来源标签与答案分离、TSV 输出约定；未安装其 CLI 或搬运技能文本。
- **本包落点**：modes/exam-review.md、templates.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/feathersgh__anki-card-skill__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未用其 CLI 或技能文本。
- **审计备注/特殊发现主题**：标准 MIT；Copyright (c) 2026 anki-skill contributors。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 17. open-spaced-repetition/fsrs4anki

- **仓库 URL**：https://github.com/open-spaced-repetition/fsrs4anki
- **类别**：备选
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★4168；2026-08-14
- **当前星标/当前推送/归档**：★4171；2026-08-14T03:34:18Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：ff7c85cee735472d1c9cec0b9252d184087f74d8
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/open-spaced-repetition__fsrs4anki.txt
- **实际借鉴/使用内容（机制层面）**：调度交给 Anki/FSRS，本 Skill 只负责内容与兼容标签；未实现或嵌入 FSRS 算法/代码。
- **本包落点**：modes/exam-review.md、core.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/open-spaced-repetition__fsrs4anki__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未实现/嵌入 FSRS 算法或代码。
- **审计备注/特殊发现主题**：标准 MIT；Copyright (c) 2022 open-spaced-repetition。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 18. markmap/markmap

- **仓库 URL**：https://github.com/markmap/markmap
- **类别**：备选
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★13396；2026-12-17
- **当前星标/当前推送/归档**：★13404；2026-12-17T12:26:36Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：af00ac5d581f1cfd63f48c0fb7979bbb7667795f
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/markmap__markmap.txt
- **实际借鉴/使用内容（机制层面）**：以受限层级 Markdown 作为导图可交付形态；未捆绑 markmap 代码/渲染依赖。
- **本包落点**：modes/exam-review.md、templates.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/markmap__markmap__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未捆绑其代码或渲染依赖。
- **审计备注/特殊发现主题**：标准 MIT；Copyright (c) 2020 Gerald。仓库树中只发现根 LICENSE 这一份许可文本。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 19. papersgpt/papersgpt-for-zotero

- **仓库 URL**：https://github.com/papersgpt/papersgpt-for-zotero
- **类别**：备选
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★2734；2026-12-14
- **当前星标/当前推送/归档**：★2734；2026-12-21T07:44:55Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：AGPL-3.0
- **存档标签核对**：含义变化
- **实读主许可证**：AGPL-3.0-or-later — GNU Affero General Public License v3.0 or later；主文件：LICENSE（共 1 份）
- **固定版本/commit**：dfe1b19016a8563e85af937b483fb1173211d0a7
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/papersgpt__papersgpt-for-zotero.txt
- **实际借鉴/使用内容（机制层面）**：仅独立借鉴精读字段（问题/方法/发现/局限）、多篇对比维度、可跳转定位与 OCR 误差提示；未并入任何代码或插件。
- **本包落点**：modes/literature-review.md、schemas.md
- **复用方式**：仅独立机制借鉴；不复制/分发 AGPL 代码或派生作品
- **许可证原文证据（evals/license-audit/ 下）**：licenses/papersgpt__papersgpt-for-zotero__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：AGPL-3.0-or-later（package.json 明示）：非“禁止一切商业使用”；原样/修改源代码或目标代码分发须履行 AGPL §4/§5/§6（含 Corresponding Source）；修改版远程交互触发 §13 向用户提供对应源代码；无担保。本包未并入其代码或插件，仅独立借精读字段等抽象机制。
- **审计备注/特殊发现主题**：根 LICENSE 为完整 AGPL v3 文本；package.json 明示 AGPL-3.0-or-later。不是非商业禁止条款，但有源代码、分发及修改版远程交互的强著佐权条件。｜主题：agpl_version_or_later、distribution_obligations、remote_network_source_offer
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 20. WUBING2023/PaperSpine

- **仓库 URL**：https://github.com/WUBING2023/PaperSpine
- **类别**：备选
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★6628；2026-12-07
- **当前星标/当前推送/归档**：★6636；2026-12-07T07:23:56Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 4 份）
- **固定版本/commit**：fc38fab29c0f744c601fa41a07bd665c8ca8b4be
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/wubing2023__paperspine.txt
- **实际借鉴/使用内容（机制层面）**：结构可借鉴、论断与证据须来自本研究、审查弱主张并回改的闭环；不采用其仿写模板/代码。
- **本包落点**：core.md、modes/literature-review.md、modes/academic-revision.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/wubing2023__paperspine__LICENSE.txt、licenses/wubing2023__paperspine__paperspine5__core__01_PaperSpine4__LICENSE.txt、licenses/wubing2023__paperspine__paperspine5__core__07_发布页__v6__agent-icons__LICENSE.txt、licenses/wubing2023__paperspine__paperspine5__core__07_发布页__v6__contributors__lucide-LICENSE.txt.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 4 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：根 MIT；另有 3 份内嵌 MIT/ISC（旧子项目、LobeHub 图标、Lucide）；如复制相应图标/旧目录须保留对应声明。本包未复制其模板或代码。
- **审计备注/特殊发现主题**：根 LICENSE 为 MIT；另有旧子项目 MIT、LobeHub 图标 MIT、Lucide ISC 三份内嵌文件，均较宽松但应分别保留声明。｜主题：bundled_nested_licenses
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 21. DawnJson/zh-paper-polish

- **仓库 URL**：https://github.com/DawnJson/zh-paper-polish
- **类别**：备选
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★6；2026-10-11
- **当前星标/当前推送/归档**：★6；2026-10-11T02:45:56Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：CC BY-NC-SA 4.0
- **存档标签核对**：一致
- **实读主许可证**：CC-BY-NC-SA-4.0 — Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International；主文件：LICENSE（共 1 份）
- **固定版本/commit**：04ca316721680aea92dbc67b6cf34aae7f2913b3
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/dawnjson__zh-paper-polish.txt
- **实际借鉴/使用内容（机制层面）**：只独立吸收“改前改后受保护项对照、原意风险单列、无必要不改”的方法；未复制脚本、提示词、165 篇语料阈值或独特编排。
- **本包落点**：modes/academic-revision.md、scripts/audit_artifacts.py、templates.md
- **复用方式**：仅独立机制借鉴；不复制表达/脚本/语料阈值/独特编排，需复用另行取得授权
- **许可证原文证据（evals/license-audit/ 下）**：licenses/dawnjson__zh-paper-polish__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：CC BY-NC-SA 4.0：非商业 + 署名 + 相同方式共享；分享改编须用相同许可要素的兼容许可并附文本/链接，不得附加限制；不符自动终止。本包只独立吸收方法，未复制其脚本、提示词、语料阈值或独特编排。
- **审计备注/特殊发现主题**：根 LICENSE 是完整 CC BY-NC-SA 4.0 法律文本；GitHub API 返回 Other/NOASSERTION，实际原文标题与条款明确。｜主题：cc_by_nc_sa_4_0_identification、noncommercial_attribution_and_sharealike
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 22. dengzhe-hou/Research-Writing-Prompts

- **仓库 URL**：https://github.com/dengzhe-hou/Research-Writing-Prompts
- **类别**：备选
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★37；2026-12-01
- **当前星标/当前推送/归档**：★39；2026-12-01T14:12:27Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：CC-BY-4.0
- **存档标签核对**：含义变化
- **实读主许可证**：CC-BY-4.0 — Creative Commons Attribution 4.0 International (project-authored content); MIT for designated code；仓库表达式：CC-BY-4.0 AND MIT；主文件：LICENSE（共 3 份）
- **固定版本/commit**：158fa3a9ac36025a3643c0790b657c956a06548e
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/dengzhe-hou__research-writing-prompts.txt
- **实际借鉴/使用内容（机制层面）**：来源/许可标注的示范、diff 式逐处改动与显式待补思路；本包未复制任何 prompt 模板正文。
- **本包落点**：modes/academic-revision.md、NOTICE.md、SOURCES.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/dengzhe-hou__research-writing-prompts__LICENSE.txt、licenses/dengzhe-hou__research-writing-prompts__LICENSE-CODE.txt、licenses/dengzhe-hou__research-writing-prompts__THIRD_PARTY_NOTICES.md.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 3 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：根 CC BY 4.0 仅覆盖本仓自编 prompts、目录编排与站点内容；tools/eval/站点代码为 MIT；第三方 prompts 未被重新许可（上游通知自述部分未找到许可文件），不能视为全仓 CC BY。本包未复制任何 prompt 模板正文。
- **审计备注/特殊发现主题**：根 LICENSE 是完整 CC BY 4.0，适用于本仓库自编 prompt/目录/站点内容；tools/、eval/ 与站点代码另有 MIT；第三方 prompt 未被重新许可且逐项状态不同。｜主题：cc_by_only_for_project_authored_content、mit_code_scope、third_party_prompts_not_relicensed、site_design_reference_mixed_terms
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 23. harshaneel/humanize

- **仓库 URL**：https://github.com/harshaneel/humanize
- **类别**：备选
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★679；2026-09-22
- **当前星标/当前推送/归档**：★680；2026-09-22T16:24:12Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：9c3dec34dc8e0ed9d26de14a869900a714da8f9e
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/harshaneel__humanize.txt
- **实际借鉴/使用内容（机制层面）**：改写与检测证据分离、给局限与能力上限、不保证过检测；未复制英文 Skill 文本或语料结论。
- **本包落点**：modes/academic-revision.md、core.md、evals/README.md
- **复用方式**：独立机制借鉴（无代码、无提示词/正文复制）
- **许可证原文证据（evals/license-audit/ 下）**：licenses/harshaneel__humanize__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未复制其英文 Skill 文本或语料结论。
- **审计备注/特殊发现主题**：标准 MIT；Copyright (c) 2026 Harshaneel Gokhale。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

### 24. alfonso0512/research-writing-skill

- **仓库 URL**：https://github.com/alfonso0512/research-writing-skill
- **类别**：备选
- **存档快照**：2026-12-20
- **存档星标/存档推送**：★612；2026-07-15
- **当前星标/当前推送/归档**：★611；2026-07-15T06:22:31Z；archived=False；disabled=False；fork=False
- **存档许可证标签**：MIT
- **存档标签核对**：一致
- **实读主许可证**：MIT — MIT License；主文件：LICENSE（共 1 份）
- **固定版本/commit**：71ccc6a126547304bbb0af122e58becc4cda2a9c
- **参考路径**：README.md（固定提交的机制说明参照）；全路径树：evals/license-audit/evidence/trees/alfonso0512__research-writing-skill.txt
- **实际借鉴/使用内容（机制层面）**：仅作背景对照：阶段化研究写作、多篇对比与研究空白已被本包综述卡吸收；未单独新增其 30 个模板，未复制文本。
- **本包落点**：SOURCES.md
- **复用方式**：背景参考；未直接复制其模板/文本/代码
- **许可证原文证据（evals/license-audit/ 下）**：licenses/alfonso0512__research-writing-skill__LICENSE.txt
- **许可证原文状态**：verified：固定提交的许可/通知原文已保存并逐字节哈希复核（共 1 份）
- **核验日期/状态**：2026-12-21
- **需保留的声明/待办**：MIT：如未来复制实质代码/文本，保留版权声明与许可全文。本包未复制其 30 个模板或文本。
- **审计备注/特殊发现主题**：标准 MIT；Copyright (c) 2026 research-writing-skill contributors。Star 较存档少 1。｜主题：无特殊分级
- **复核状态**：verified
- **审计记录**：evals/license-audit/README.md

## 复核口径提醒

- 本轮 24 个固定版本与许可原文已实际复核；许可/维护状态是 2026-12-21 快照，未来仍会变化。具体条款以 `evals/license-audit/` 保存的固定提交原文为准；有疑问请交由法务，不把本页当法律意见。
- 特别注意分层/自定义：**Companion-Space** 根 Apache-2.0 只针对源代码，部分视频/语音资产 NOT Apache-2.0 且禁止再分发；**MinerU** 是 Apache-2.0 + 商业门槛/在线标识/自动终止附加条款；**zotero-mcp** 根 MIT 但 `plugin/` 为 AGPL-3.0-or-later；**papersgpt-for-zotero** 为 AGPL-3.0-or-later；**PageLM** 是有限可撤销的非标准社区许可；**humanities-writing-companion** CC BY-NC 4.0；**zh-paper-polish** CC BY-NC-SA 4.0；**Research-Writing-Prompts** 根 CC BY 4.0 仅覆盖自编内容，第三方 prompts 未重新许可。
- 学术诚信与隐私边界属于本包设计规则，不因上游许可标签而改变；自有许可/权利声明不覆盖任何上游内容。
- 低 star 项目只称机制参考，不称社区验证最佳实践；多个项目采用相似方法不自动等于科学共识。
- 能在教材、论文、网页中查得到，不等于允许大段转载、改编、公开分发或商用；“查得到”与“可转载”是两件事。
