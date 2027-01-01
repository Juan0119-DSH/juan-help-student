# 字段定义 schemas

> 时间字段规则：只有用户明确给出或宿主提供可信时间且实际可见时才填真实时间；否则写 `null` 或“未记录”。模型不得猜测当前年份或日期。

字段只在这里定义一次；`core.md`、模式卡、`templates.md` 与脚本引用这些名称，不再另造近义字段。`schema_version` 为 `1.0`。任务中可以用 JSON 对象保存，也可以用等价的 Markdown 表/清单；机器校验用 JSON 形态。没有值的字段用 `null` 或“待核/缺失”，不能省略到无法判断是不适用还是没检查。

## 1. task_card 任务卡

| 字段 | 类型／取值 | 说明 |
|---|---|---|
| `schema_version` | 字符串，`1.0` | 字段版本；改名须同步脚本与变更记录 |
| `task_id` | 字符串，如 `T-001` | 内部自拟任务编号，仅用于追踪、续接/接力；不是来源、标准或外部编号。对外展示时标“内部自拟编号”或省略 |
| `parent_task_id` | 字符串或 `null` | 从哪项任务接力而来 |
| `mode` | `exam-review` / `document-analysis` / `academic-revision` / `literature-review` / `lesson-design` / `mixed` / `out_of_scope` | 路由结果；真混合写 `mixed` 并在交付物标各模式占比 |
| `goal` | 字符串 | 用户要解决的真实问题、预期用途 |
| `audience` | 字符串 | 谁使用产物、基础如何 |
| `scope_include` | 字符串数组 | 已确认要做的范围 |
| `scope_exclude` | 字符串数组 | 明确不做或排除的内容 |
| `deliverables` | 字符串数组 | 已选最小充分产物；不默认全套 |
| `tier` | `standard` / `heavy` | 用户可见只有标准档、重档；默认标准档并明示 |
| `ratio` | 字符串或 `null` | 用户原文给出的双模式配比，如 `60/40`；不擅自改数 |
| `lesson_scope` | `single_period` / `several_periods` / `whole_chapter` / `null` | 仅教案模式填；与档位分开 |
| `assumptions` | 字符串数组 | 已采用的假设、理由、可否撤销 |
| `open_decisions` | 对象数组，每项 `{item, blocking_scope, recommendation, owner}` | 尚待用户/老师/大纲决定的事项与影响段 |
| `confirmations` | 对象数组，每项 `{item, value, source, at}` | 已明确给出的范围/授权/偏好，不重复询问 |
| `status` | `in_progress` / `complete` / `partial` / `blocked` | 运行中可 `in_progress`；交付只用后三种 |
| `created_at` / `updated_at` | ISO 8601 时间字符串 | 创建/更新时间 |

## 2. material_record 素材记录（素材账）

| 字段 | 类型／取值 | 说明 |
|---|---|---|
| `material_id` | 字符串，`M-001` 起递增 | 稳定编号；重命名/去重/续接不改旧编号 |
| `title` | 字符串 | 文件名或材料名称 |
| `source_type` | `user_file` / `user_paste` / `url` / `oral` / `external_search` / `host_library` | 来源类型；口述与外部网页不能冒充原文 |
| `format` | 字符串 | pdf、docx、xlsx、pptx、image、html、text、archive、mixed、unknown 等 |
| `version` | 字符串或 `null` | 用户指定/来源标明的版本；未知留空标待核 |
| `supply_status` | `provided` / `missing` / `not_provided` | 是否实际提供；与是否读取分开 |
| `read_status` | `unopened` / `opened` / `partial` / `read` | 实际打开/读取范围；`read` 仅指约定范围读完，不证明全篇 |
| `version_status` | `confirmed` / `unconfirmed` / `conflict` | 版本身份是否确认，是否有冲突 |
| `parse_status` | `text_ok` / `partial` / `ocr_uncertain` / `table_uncertain` / `unparsed` / `unreadable` | 解析结果；与事实正确性分开 |
| `visibility_scope` | 字符串 | 实际可见页码/工作表/幻灯片/段落范围与不可见处 |
| `locator` | 字符串或 `null` | 原文件路径、URL+访问日期、目录/页码/片段位置等 |
| `duplicate_of` | 字符串或 `null` | 与哪条重复或属于哪个版本组；不删除原始记录 |
| `privacy_status` | `none` / `present_minimized` / `sensitive_limited` | 个人信息是否出现与处理边界 |
| `notes` | 字符串数组 | 解析疑点、限制、缺口、补法 |
| `change_log` | 对象数组，每项 `{at, change}` | 重要状态变化留痕 |

## 3. evidence_record 证据记录（证据账）

| 字段 | 类型／取值 | 说明 |
|---|---|---|
| `evidence_id` | 字符串，`EV-001` 起递增 | 稳定编号；同一论断主定位别名可互查 |
| `material_id` | 字符串或 `null` | 来源素材；外部来源若未入素材账也先建记录 |
| `source_meta` | 对象 `{kind, author_or_issuer, title, version, date, url, access_date}` | 来源信息；未知字段为 `null`，不补造 |
| `locator` | 字符串或 `null` | 页码、章节、段落、表格坐标、图片编号、片段编号、URL+访问日期；无定位明确写“无定位” |
| `excerpt_or_paraphrase` | 字符串 | 原文摘录或忠实转述；直接引文加引号，不改写 |
| `relation` | `original_statement` / `faithful_paraphrase` / `cross_source_synthesis` / `inference` / `ai_generated` | 论断关系；决定是否要标综合/推论/AI |
| `e_grade` | `E1` / `E2` / `E3` / `NA` | E1 直接支持已核对；E2 有据综合或推论；E3 依据不足待核/冲突；仅纯 AI 自拟且不作外部事实的练习项可用 `NA` 并另标 AI |
| `ai_mark` | `ai_mark` 对象或 `null` | AI 标记独立于 E 档；见下 |
| `observed` | 字符串数组 | 实际看到了什么、核对了什么 |
| `missing` | 字符串数组 | 尚缺的内容 |
| `conflict` | 字符串或 `null` | 与哪条/哪个来源冲突，判定对象是什么 |
| `parse_status` | `clear` / `partial` / `uncertain` / `not_applicable` | 本条内容解析是否足以支撑 |
| `limits` | 字符串数组 | 适用条件、范围、不能推出的结论 |
| `checked_at` | ISO 8601 日期或 `null` | 最近一次实际核验日期；未核或无可信时间来源为 `null`，不猜日期 |

## 4. ai_mark AI 标记

| 字段 | 类型／取值 | 说明 |
|---|---|---|
| `ai_kind` | `ai_summary` / `ai_note` / `ai_analogy` / `ai_explanation` / `ai_practice` / `ai_scope_guess` | 是哪类 AI 补充 |
| `label_text` | 字符串 | 成品内可见的完整标注句，放在实际出现处 |
| `scope` | 字符串 | 最小作用范围：一条注、一道题、连续解释块或有界表格列 |
| `knowledge_basis` | 字符串数组 | 知识前提的来源 ID/定位；无直接外部依据时写清是明确假设/类比 |

## 5. claim_record 论断—证据对照

| 字段 | 类型／取值 | 说明 |
|---|---|---|
| `claim_id` | 字符串，`C-001` 起递增 | 重要论断/题目答案/改动结论的唯一标识 |
| `claim_text` | 字符串 | 成品中实际表达的论断或答案，保留限定力度 |
| `strength` | 字符串 | 确定/可能/推测/假设等表达力度 |
| `evidence_ids` | 字符串数组 | 支撑与反对的证据 ID；不得只列支持项 |
| `e_grade` | `E1` / `E2` / `E3` / `NA` | 本论断的综合档；综合取最弱关键前提，不高于关键证据。`NA` 仅用于纯 AI 自拟、不作外部事实的练习项；无证据的 `NA` 不得置 `used_as_certain=true` |
| `relation_summary` | 字符串 | 直接、改述、综合、推论、AI 自拟及如何得出 |
| `counterevidence_limits` | 字符串数组 | 反例、冲突、限制、不能推出的结论 |
| `used_as_certain` | 布尔 | 是否被当作确定性关键结论；若 `e_grade=E3` 且此字段为真，脚本/人工均判不过 |
| `deliverable_locations` | 字符串数组 | 在哪些产物/段落出现，便于回执定位 |

## 6. coverage_index 全局覆盖索引

| 字段 | 类型／取值 | 说明 |
|---|---|---|
| `scope_item_id` | 字符串，`S-001` 起 | 范围/章节/文件/批次条目 |
| `scope_title` | 字符串 | 对应考试范围、章节、文件、研究问题或课次 |
| `material_ids` | 字符串数组 | 覆盖它的素材 |
| `coverage_status` | `covered` / `partial` / `not_covered` / `conflict` | 实际处理状态；没有证据不写 covered |
| `evidence_ids` | 字符串数组 | 可回查的关键证据 |
| `conflicts` | 字符串数组 | 本项冲突/缺口 |
| `resume_point` | 字符串 | 续做从哪里开始、还缺什么 |
| `notes` | 字符串 | 命名、术语、假设等跨块一致性信息 |

## 7. revision_record 改稿记录

| 字段 | 类型／取值 | 说明 |
|---|---|---|
| `change_id` | 字符串，`R-001` 起 | 改动/不改项编号 |
| `locator` | 字符串 | 段/句/节位置 |
| `original_excerpt` | 字符串 | 原文片段，保留限定 |
| `diagnosis` | 字符串 | 具体问题；模板腔不等于所有规范表达都有问题 |
| `function` | 字符串 | 原句承担的功能与不可丢信息 |
| `proposed_text` | 字符串或 `null` | 建议文本；`null` 表示保留不改 |
| `risk_level` | `low` / `medium` / `high` | 是否涉及限定、因果、数值、引文归属、论断力度等 |
| `permission_status` | `proposed` / `approved` / `rejected` / `applied` | 未获许可不得 `applied` |
| `protected_checks` | 字符串数组 | 逐个受保护项的改前/改后检查结果 |
| `semantic_check` | `pass` / `fail` / `unchecked` | 语义对应复核，不只看字符 diff |
| `reason_or_result` | 字符串 | 理由、原意风险、应用结果或撤回原因 |

## 8. capability_record 宿主能力记录

| 字段 | 类型／取值 | 说明 |
|---|---|---|
| `capability` | `file_read` / `web_search` / `code_exec` / `file_export` / `persistence` / `multi_file_load` | 所需能力，不按品牌整体判定 |
| `status` | `unverified` / `observed_usable` / `failed_or_unavailable` | 未证实/当前任务实际观察可用/失败或不可用 |
| `self_report` | 字符串 | 宿主/模型如实自报的阶段、入口、能力；只作线索 |
| `observed_behavior` | 字符串或 `null` | 实际读了什么范围、取到哪段正文、脚本结果、导出回读结果 |
| `checked_at` | ISO 8601 时间或 `null` | 实际观察时间；仅用户提供或宿主可信时间且实际可见时填，否则 `null` |
| `reusable_in_session` | 布尔 | 同一环境/任务可复用；环境变化重验 |

## 9. search_log 与 screening_record 文献检索记录

`search_log`：`search_id`（`Q-001` 起）、`database_or_tool`、`query_text`、`language`、`limits`、`run_status`（`suggested_not_run` / `run_success` / `run_failed` / `partial`）、`run_date`（未运行 `null`）、`executor`、`hits`（未运行、检索失败或未取得可确认总数时为 `null`；成功返回且能确认总数时为整数，成功返回零条写 `0`）、`export_ref`、`notes`。

`screening_record`：`record_id`（`L-001` 起对应题录）、`stage`（`title_abstract` / `fulltext`）、`decision`（`include` / `exclude` / `pending`）、`reason`、`source_locator`；`access_level`（`record` / `abstract` / `fulltext`）与原始筛选阶段分开记。

## 10. literature_card 精读卡

| 字段 | 类型／取值 | 说明 |
|---|---|---|
| `citation_id` | 字符串，同上题录 `L-001` | 与题录/参考文献同一 ID |
| `title` / `authors` / `year` / `source` / `doi` / `volume_issue_pages` | 字符串或 `null` | 题录字段，缺失为 `null` 并进 `missing_fields`；不补造 |
| `access_level` | `record` / `abstract` / `fulltext` | 实际看到了哪一层；决定可写哪些内容 |
| `locator` | 字符串或 `null` | 页码/章节/段落/图表位置 |
| `research_question` / `design` / `sample_data` / `methods` / `findings` / `limitations` / `relevance` | 字符串或 `null` | 精读字段；未看到写 `null` + 原因，不脑补 |
| `key_quotes` | 数组 `{text, locator}` | 直接引文；没有逐字原文不填 |
| `evidence_ids` | 字符串数组 | 与证据账互查 |
| `missing_fields` | 字符串数组 | 缺失/待核字段 |

## 11. objective_alignment 教案目标—评价—活动对齐

`objective_id`（`O-001` 起）、`objective`（可观察动词表达）、`assessment_evidence`（学生表现/作品/退出条）、`activity_ids`（`A-001` 起）、`alignment_status`（`aligned` / `partial` / `gap`）。

教学过程活动对象：`activity_id`、`phase`、`objective_ids`、`time_min`、`teacher_behavior`、`student_behavior`、`resources`、`design_intent`、`transition_feedback_buffer`、`evidence_collected`、`differentiation`。时长含缓冲；未定用 `null` 并标假设，不伪造总和。

## 12. quality_check 与 receipt 回执

`quality_check`：`check_id`、`scope`、`item`、`result`（`pass` / `fail` / `unchecked` / `not_applicable`）、`method`、`executor`（`script` / `model` / `human` 或组合）、`evidence`、`fix_or_impact`。仅当要求不适用且有依据才可 `not_applicable`，不能拿它躲检查。

`receipt` 必填：

| 字段 | 类型 | 说明 |
|---|---|---|
| `receipt_id` / `task_id` | 字符串 | 内部自拟编号，对应任务卡；仅用于追踪，对外标“内部自拟编号”或省略，不是官方编号 |
| `mode` / `tier` | 同 `task_card` | 模式与档位 |
| `delivery_status` | `complete` / `partial` / `blocked` | 完成、部分完成、受阻 |
| `scope_summary` | 字符串 | 实际交付范围与排除项 |
| `materials_covered` / `materials_uncovered` | 对象数组 `{ref, note}` | 覆盖/未覆盖素材及原因 |
| `evidence_summary` | 对象 `{E1, E2, E3, NA}` | 数量仅辅助；不能替代逐论断判断 |
| `ai_marks` | 对象 `{count, locations}` | 成品内 AI 标注位置/最小范围；`count` 为整数或 `null`：只数正文内实际出现的正向 AI 来源标注句/块（如“AI 自编/补充/自拟评分”），每个独立句或块计 1，同句多属性不重复；“无/无补充/未使用 AI 补充”等否定或缺省声明不计，回执中对标注的说明不计，答案区独立标注计入。只有逐处列出位置、方法、执行者时才报数，否则 `count=null`/写“未计数”，不得猜总数或混报双口径；回执计数不能替代正文标注 |
| `checked` | 数组 `{item, result, method, evidence}` | 已核项与判据 |
| `unchecked` | 数组 `{item, reason, impact}` | 未核项、原因、对使用的影响 |
| `host_capabilities_observed` | 数组 `capability_record` 摘要 | 本次实际观察，不是能力广告 |
| `assumptions` | 字符串数组 | 已采用假设 |
| `open_items` | 字符串数组 | 未决/待用户确认事项 |
| `artifacts` | 数组 `{path_or_title, type, verified}` | 实际产物、格式、存在/可打开核验情况 |
| `check_executor` | 字符串 | 谁清点/核验：脚本、模型、用户 |
| `checked_at` | ISO 8601 时间或 `null` | 检查时间，可为 `null`；仅用户提供或宿主提供可信时间且实际可见时填，否则 `null`（模板写“未记录”），不猜当前日期 |

## 13. handoff_record 接力与续接

`handoff_id`、`from_task_id`、`to_task_id`、`source_material_ids`、`source_evidence_ids`、`carry_over`（可复用的来源锚点、概念矩阵、偏好/禁改项、未决限制）、`do_not_inherit`（个人信息、版权全文、未核假设）、`need_reverify`（到新任务须重核的结论及理由）、`user_approved`（用户是否决定继续）。

## 14. rule_pack_record 规则包登记

`pack_id`、`file_name`、`issuer`、`doc_or_standard_no`、`publication_date`、`effective_date`、`applicable_stage_subject`、`official_url`、`verified_at`、`verified_by`、`evidence_locator`、`school_or_journal_overrides`、`review_status`（`verified` / `pending` / `not_applicable`）、`allowed_claims`、`notes`。`review_status != verified` 不得作为默认查表结论。

## 15. source_license_record 来源许可记录

`project`、`repository_url`、`category`（主力/备选）、`archive_snapshot_date`、`archive_stars`、`archive_last_push`、`archive_license_label`（历史存档值）、`fixed_commit_or_version`（复核后为 40 位 SHA）、`reference_path`、`actual_use`、`landing_files`、`reuse_mode`、`license_text_status`、`reviewed_at`、`notices_or_obligations`、`review_status`；复核后追加 `current_stars`、`current_pushed_at`、`current_archived`、`current_disabled`、`current_fork`、`current_license_spdx`、`current_license_name`、`repository_spdx_expression`、`primary_license_path`、`license_evidence_files`（相对 `evals/license-audit/` 的固定提交原文路径）、`license_files_count`、`matches_archive_label`（`true`/`false`/`含义变化`）、`special_finding_topics`、`license_obligations`、`audit_notes`、`audit_readme`。存档值只作历史记录；`verified` 仅表示该条已取得固定提交、许可原文并完成事实复核，不等于具体复用方式合规或法律意见；未取得上述依据前不得写“合规”。

## 16. 最小 JSON 形态示例（全为虚构测试数据）

```json
{
  "schema_version": "1.0",
  "task": {"task_id": "T-DEMO", "mode": "document-analysis", "tier": "standard", "status": "partial", "goal": "示例：整理一页虚构通知", "audience": "示例用户", "scope_include": ["M-001 第1段"], "scope_exclude": ["未提供附件"], "deliverables": ["结构地图"], "ratio": null, "lesson_scope": null, "assumptions": ["仅按虚构样本文本"], "open_decisions": [], "confirmations": [], "created_at": "2026-12-21T00:00:00+08:00", "updated_at": "2026-12-21T00:00:00+08:00", "parent_task_id": null},
  "materials": [{"material_id": "M-001", "title": "虚构测试通知", "source_type": "user_paste", "format": "text", "version": "测试版", "supply_status": "provided", "read_status": "read", "version_status": "confirmed", "parse_status": "text_ok", "visibility_scope": "第1段", "locator": "测试片段 P-01", "duplicate_of": null, "privacy_status": "none", "notes": [], "change_log": []}],
  "evidence": [{"evidence_id": "EV-001", "material_id": "M-001", "source_meta": {"kind": "user_paste", "author_or_issuer": "测试构造", "title": "虚构测试通知", "version": "测试版", "date": null, "url": null, "access_date": null}, "locator": "第1段第1句", "excerpt_or_paraphrase": "这是一段虚构的测试通知。", "relation": "original_statement", "e_grade": "E1", "ai_mark": null, "observed": ["已读第1段"], "missing": [], "conflict": null, "parse_status": "clear", "limits": ["仅测试数据，不证明现实事实"], "checked_at": "2026-12-21"}],
  "claims": [{"claim_id": "C-001", "claim_text": "测试通知含一段文字", "strength": "确定", "evidence_ids": ["EV-001"], "e_grade": "E1", "relation_summary": "原文直接陈述", "counterevidence_limits": ["仅测试"], "used_as_certain": true, "deliverable_locations": ["test"]}],
  "receipt": {"receipt_id": "RC-DEMO", "task_id": "T-DEMO", "mode": "document-analysis", "tier": "standard", "delivery_status": "partial", "scope_summary": "仅虚构示例范围", "materials_covered": [{"ref": "M-001", "note": "第1段"}], "materials_uncovered": [{"ref": "M-001附件", "note": "未提供"}], "evidence_summary": {"E1": 1, "E2": 0, "E3": 0, "NA": 0}, "ai_marks": {"count": 0, "locations": []}, "checked": [{"item": "示例结构", "result": "pass", "method": "model", "evidence": "虚构示例"}], "unchecked": [{"item": "真实事实", "reason": "无此要求且为虚构", "impact": "不适用现实"}], "host_capabilities_observed": [], "assumptions": ["仅虚构示例"], "open_items": ["附件缺失"], "artifacts": [{"path_or_title": "示例", "type": "markdown", "verified": true}], "check_executor": "model", "checked_at": null}}
```
