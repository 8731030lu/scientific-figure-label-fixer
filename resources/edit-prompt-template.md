# 图像编辑提示词模板（配合 SKILL.md 第 4 节使用）

按以下结构把标签计划表填入占位符，作为一次整图编辑的完整提示词。中英模板内容一致，按工具语言任选其一；工具要求纯英文提示时用英文模板。

## 模板正文（中文）

以我提供的原图为唯一基准，做一次局部文字替换，除下列标签外，图内一切内容必须保持不变。

保持不变：全部图形结构、线条、数据点、坐标轴与刻度、图例框、颜色、背景、画布尺寸、分辨率，以及所有未列入下面的文字；不得重绘图形，不得增删任何元素，不得出现本提示未给出的文字。

请完成以下标签替换（位置以原图为准）：
- 标签 1：位于【位置/对象说明】。将原文字「原文字」改为「准确文字」。【排版要求：字号与原文字一致/指定字号；换行方案；字体：与原图一致/指定字体；对齐方式】
- 标签 2：位于【位置/对象说明】。将原文字「原文字」改为双语两行排版，第一行「中文」，第二行「English」，两行字号一致、行距紧凑不重叠、左对齐，字体：中文用【字体】，英文用【字体】。
- …（逐标签列出，文字逐字符写全，含上下标、单位、符号：例如 CO₂、×10⁻⁵ s⁻¹、ΔG、±SD、°C、P < 0.05）

输出要求：
- 输出图语言版本：【中文/英文/中英双语】，仅此一种；
- 新文字完整落在图幅内，不压住数据点、曲线、刻度或其他文字；
- 文字清晰、边缘无锯齿、无拼写错误；
- 除上述标签外，输出图与原图逐区一致。

完成后请只输出修改后的图片。

## Template (English)

Using the provided original image as the only reference, perform a localized text replacement. Everything in the image must stay unchanged except the labels listed below.

Keep unchanged: all graphic structures, lines, data points, axes and ticks, legend boxes, colors, background, canvas size, resolution, and every piece of text not listed below. Do not redraw any graphic, do not add or remove any element, do not render any text that is not given in this prompt.

Replace the following labels (positions refer to the original image):
- Label 1: located at [position/object description]. Replace the original text "original text" with "exact corrected text". [Layout: same font size as original / specified size; line-break plan; font: match original / specified font; alignment]
- Label 2: located at [position/object description]. Replace the original text "original text" with a two-line bilingual label: first line "中文", second line "English", same font size on both lines, compact but non-overlapping line spacing, left-aligned; fonts: [Chinese font] for Chinese, [English font] for English.
- ... (list every label, writing each character explicitly, including subscripts, units and symbols, e.g. CO₂, ×10⁻⁵ s⁻¹, ΔG, ±SD, °C, P < 0.05)

Output requirements:
- Output language version: [Chinese / English / bilingual Chinese-English], this version only;
- New text stays fully inside the canvas and does not cover data points, curves, ticks, or other text;
- Text is sharp, free of typos and rendering artifacts;
- Except for the listed labels, the output image matches the original region by region.

## 填写要点

- 「准确文字」只从 case.json 给定的正确文字/中英对照表复制，逐字符复制，不自行改写；
- 上下标写法：化学式下标用 Unicode 下标字符（CO₂）或注明“subscript”；上标幂次用 ×10⁻⁵；负号优先按给定文本原样写出，若图像模型输出连字符减号 `-` 而非 Unicode 负号 `−`，按同形等价处理（见 label-checklist.md），不为此发起定向修复；
- 一条标签只列一处替换；同一标签若在原图多处出现且案例要求全部修正，逐一列出位置；
- 双语标签的行序全图统一（默认中文在上、英文在下），并写明对齐与行距，避免默认渲染造成错位；
- 最后一段“保持不变”与“仅输出修改后的图片”必须保留：它能显著降低工具擅自重绘或加字的概率。
