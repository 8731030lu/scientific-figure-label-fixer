# scientific-figure-label-fixer — 使用说明

科研绘图文字修正与中英双语排版 Skill 包。入口 `SKILL.md`，配套资源在 `resources/`。

## 调用方式

1. 将本目录整体挂载为 Skill（平台运行时为 `/skills/weekly-skill`，入口 `SKILL.md`）。
2. Agent 按 SKILL.md 的流程执行：解析 `/input/case.json` 与 `task.md` → 建立标签计划 → 查看原图 → 设计排版 → 调用生图模型做局部文字替换 → 逐标签核对 → 修复 → 交付。
3. 编辑提示词按 `resources/edit-prompt-template.md` 组装；核对按 `resources/label-checklist.md` 逐项判定。

## 输入

- 原图（科研图件，PNG/JPG 等常见位图格式）；
- 目标标签及其位置或对应对象说明；
- 已给定的正确替换文字，或已确认的中英对照表；
- 目标输出语言版本（zh / en / 中英双语）；
- 字体要求（可选）。

## 输出（写入 `/app/output/`）

- 更新后的图片（仅案例要求的语言版本）；
- `labels_verification.md`：逐标签核对报告；
- `result.json`：含 `case_id`，字段按案例 `output_contract` 填写；无 contract 时按 SKILL.md 第 6 节默认结构。

## 适用与限制

- 适用：错字/科学符号遗漏/单位写法修正，短标签换长标签，中文/英文/中英双语排版。
- 不适用：无给定正确文字的自行翻译；非中英语言；重绘图形结构或修改非目标文字；生成式重绘整图的审美加工。
- 依赖：运行环境需提供图像生成/编辑工具（优先支持参考图编辑模式）与图像查看工具；预算按平台约定（64 次模型请求 / 900 秒 / 单次响应 16384 tokens）规划。
- 本包只含文本资源，不含任何图片与二进制文件，亦不含账号凭证。
