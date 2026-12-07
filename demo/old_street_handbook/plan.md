# 旧街区 · 手账造景贴纸方案

> 旧街区 ｜ 手账 ｜ 复古 ｜ 标准版 ｜ 16 张 ｜ seed 42

> 文字方案自检通过（11/11）；图片尚未生成，出图后仍需检查。

本次交付仅为文字方案与提示词，不生成图片、不调用 API。图片由用户自行制作。

## 一、风格锚定参考图提示词

这张只锁风格，不拿来抠图或直接拼贴。先由用户自行生成，再把实际结果作为后续参考图。

- 英文：Create a 2.5D isometric cutaway view of an old neighborhood street block, dollhouse perspective, wide 3:1 horizontal framing, one or two-story street frontage, wide horizontal layout, cutaway front wall. Clean sharp dark line-art, flat illustration, no gradients, no complex shadows. Color palette: warm amber and muted sage palette.
- 中文：创建旧街区的 2.5D 等轴测剖面图，娃娃屋剖开视角，横向 3:1 长幅，一到两层街面，横向长条布局，正面剖开。干净锐利的深色轮廓线，扁平化插画，无渐变、无复杂阴影。配色：暖调怀旧（主 #B07A4A，辅 #E6D2B5，点缀 #394933）。
- 负面词：no watermark, no collage, no grid, no sticker sheet, no inconsistent perspective

生成步骤和参考图依赖已写入可选 plan.json 的 generation_jobs；任务尚未执行。

### 方案速览与风格锁定

| 项目 | 内容 |
|---|---|
| 主题 | 旧街区（old_street） |
| 用途 / 版式 | 手账 / 横向长条造景（1:3） |
| 复杂度 | 标准版（standard） |
| 配件任务数 | 16 件（另有空基底；锚定图不计为贴纸） |
| 配色 | 暖调怀旧 ｜ 主 #B07A4A / 辅 #E6D2B5 / 点缀 #394933 |
| 光影 | 黄昏柔光，光源在左上 45 度，暖而不刺 |
| 材质倾向 | 和纸、白墨 |
| 随机种子 | 42 |
| 自检 | 通过（0 个问题） |

| 角色 | 色值 | 用法 |
|---|---|---|
| 主色 main | #B07A4A | 主体与大面积结构 |
| 辅色 sub | #E6D2B5 | 远景压淡、打底过渡 |
| 点缀 accent | #394933 | 只用于小碎件与高光，不超过 10% 面积 |

- 光影：黄昏柔光，光源在左上 45 度，暖而不刺
- 阴影：深褐半调阴影，边界柔化 20%
- 主色/点缀色对比度：**2.634**（协议要求 ≥ 2.5）
- 配色提示：主体用主色，远景用辅色压淡，点缀色只出现在小碎件上

## 二、空基底贴纸提示词

实际附上锚定图，只保留空结构；不要带入家具，也不要预挖配件形状的洞。

- 英文：Using the provided anchor image as reference for style, line weight, palette, camera angle and perspective. Create the same empty 2.5D isometric cutaway an old neighborhood street block shell, wide 3:1 horizontal framing: walls, floors, roof, doors and windows only. Remove all furniture, props and decorations. Preserve the complete structure and continuous surfaces; do not cut gaps for future props. Clean sharp line-art, flat color, white background, isolated sticker base, no cast shadow. Colors: #B07A4A, #E6D2B5, #394933.
- 中文：以提供的锚定图为参考，继承画风、线条、配色、视角和透视，创建同一旧街区的空基底，横向 3:1 长幅。只保留墙体、地板、屋顶、门窗，移除全部家具、摆件与装饰。结构完整、表面连续，不为未来小物预留占位洞。清晰线稿、平涂、白底、独立基底、无投影。配色：主 #B07A4A，辅 #E6D2B5，点缀 #394933。
- 负面词：no furniture, no props, no decorations, no watermark, no collage, no grid, no cast shadow

生成步骤和参考图依赖已写入可选 plan.json 的 generation_jobs；任务尚未执行。

### 电子制作参数建议（用户自行执行）

以下仅为用户后续自行生成、去背景和拼贴时的参数建议；本 Skill 不交付这些 PNG、PSD 或素材目录。

| 项目 | 建议 |
|---|---|
| 画布 | 1080 × 360 px（3:1，横向长条） |
| 分辨率 | 144 ppi 起步；需要放大看细节用 300 ppi |
| 背景 | 透明（PNG-24 保留 alpha）；发布前再决定铺不铺底 |
| 图层 | 01_base / 02_mid / 03_subject / 04_front / 05_frag 为分工组，每件保留独立图层 |
| 单件导出 | 长边 512–1024 px，透明底，边缘留 2–4 px 白边更像贴纸 |
| 基底导出 | 长边 1536–2048 px，占画布 70%–90% |
| 命名 | 层号_序号_名称.png，如 03_01_old-lamp.png |
| 目录 | assets/01_base … 05_frag；另存 canvas.psd 或 canvas.procreate |
| 工具 | Procreate / Photoshop / 剪映 / 稿定，都能直接吃 PNG 透明层 |
| 可编辑 | 保留图层与蒙版，不拼合，方便删减、换色、重排 |

## 三、整套拆分元素清单与独立中英提示词

### 五层贴纸清单（五类分工，每件仍是独立图层）

### 远景打底（background）· 2 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| BG-01 | 铁皮卷帘门底纹 | M | 64–112px | 和纸 | 纹理打底 |
| BG-02 | 旧砖墙纹理 | L | 160–260px | 和纸 | 纹理打底 |

### 中景（midground）· 3 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| MG-01 | 绿色邮筒 | S | 24–48px | 和纸 | 普通 |
| MG-02 | 二八自行车 | M | 64–112px | 和纸 | 普通 |
| MG-03 | 木框橱窗 | M | 64–112px | PET | 普通 |

### 主体（subject）· 2 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| SJ-01 | 转角杂货铺门头 | L | 160–260px | 和纸 | 视觉焦点 |
| SJ-02 | 街边修鞋小摊 | M | 64–112px | 和纸 | 视觉焦点 |

### 前景（foreground）· 4 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| FG-01 | 路边落叶堆 | S | 24–48px | 和纸 | 普通 |
| FG-02 | 晾衣绳与白衬衫 | M | 64–112px | 和纸 | 遮接缝 |
| FG-03 | 门口盆栽 | S | 24–48px | 和纸 | 普通 |
| FG-04 | 铁艺栏杆 | M | 64–112px | PET | 普通 |

### 小碎件（fragments）· 5 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| FR-01 | 橘猫贴纸 | S | 24–48px | 和纸 | 普通 |
| FR-02 | 玻璃反光点 | S | 24–48px | 镭射 | 高光提亮 |
| FR-03 | 锈迹污渍贴 | S | 24–48px | 和纸 | 遮接缝 |
| FR-04 | 雨后水痕 | S | 24–48px | PET | 高光提亮 |
| FR-05 | 旧报纸碎片 | S | 24–48px | 和纸 | 遮接缝 |

### 逐件素材提示词

### 远景打底（2 张）

**BG-01 铁皮卷帘门底纹** ｜ M ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a corrugated metal roller shutter texture panel, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, large background panel, edge-to-edge texture, no focal point, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：铁皮卷帘门底纹。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**BG-02 旧砖墙纹理** ｜ L ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a wide weathered brick wall texture panel, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, large background panel, edge-to-edge texture, no focal point, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：旧砖墙纹理。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

### 中景（3 张）

**MG-01 绿色邮筒** ｜ S ｜ 和纸

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a green cylindrical post box, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：绿色邮筒。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**MG-02 二八自行车** ｜ M ｜ 和纸

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a vintage black roadster bicycle leaning on a kickstand, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, matte washi paper texture, subtle fiber grain, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：二八自行车。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**MG-03 木框橱窗** ｜ M ｜ PET

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a wooden-framed shop window with slight reflection, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, glossy transparent PET film, semi-translucent, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：木框橱窗。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

### 主体（2 张）

**SJ-01 转角杂货铺门头** ｜ L ｜ 和纸

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a corner grocery store storefront with a painted wooden signboard, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, matte washi paper texture, subtle fiber grain, large focal element, occupies about one third of the sticker canvas, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：转角杂货铺门头。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**SJ-02 街边修鞋小摊** ｜ M ｜ 和纸

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a small street-side shoe repair stand with a wooden stool and tool box, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, matte washi paper texture, subtle fiber grain, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：街边修鞋小摊。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

### 前景（4 张）

**FG-01 路边落叶堆** ｜ S ｜ 和纸

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a small pile of dry autumn leaves at a curb, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：路边落叶堆。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FG-02 晾衣绳与白衬衫** ｜ M ｜ 和纸

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a clothesline with two white shirts hanging, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, matte washi paper texture, subtle fiber grain, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：晾衣绳与白衬衫。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FG-03 门口盆栽** ｜ S ｜ 和纸

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a small potted plant beside a doorway, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：门口盆栽。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FG-04 铁艺栏杆** ｜ M ｜ PET

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a weathered wrought-iron railing segment, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, glossy transparent PET film, semi-translucent, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：铁艺栏杆。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

### 小碎件（5 张）

**FR-01 橘猫贴纸** ｜ S ｜ 和纸

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: an orange tabby cat sitting upright, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：橘猫贴纸。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-02 玻璃反光点** ｜ S ｜ 镭射

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a soft glass reflection highlight spot, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, holographic laser film, rainbow iridescent reflection, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：玻璃反光点。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-03 锈迹污渍贴** ｜ S ｜ 和纸

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: an irregular rust stain patch, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：锈迹污渍贴。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-04 雨后水痕** ｜ S ｜ PET

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a wet water streak reflection patch, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, glossy transparent PET film, semi-translucent, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：雨后水痕。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-05 旧报纸碎片** ｜ S ｜ 和纸

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a torn old newspaper scrap, retro illustration style, slightly faded colors, hand-drawn texture, warm amber and muted sage palette, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：旧报纸碎片。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

## 四、分层拼贴操作指南与避坑提醒

### 构图版式：横向长条造景

- 成品比例：**1:3**
- 画布建议：1080 × 360 px（长条 1:3，手账页/长图）

**排版指令**

1. 主焦点放在画面左侧 1/3，视野从左边进入
2. 地平线自左下向右上抬 5–10 度，左低右高
3. 右侧 1/4 留白收尾，只用碎件轻点，不放主体
4. 竖向元素（路灯/树干/电线杆）至少 2 根，打破横向单调
5. 左右两端各留 24px 空边，主体不顶到画布边

**这个版式的注意点**

- 手账页在手机上要一屏看清：透明件不超过 10%，叠太多会糊
- 长条最容易出现“一条直线接缝”，接缝处必须跨一个元素

### 分层顺序与覆盖关系

1. 第 1 层（最底）：远景打底
2. 第 2 层：中景
3. 第 3 层：主体
4. 第 4 层：前景
5. 第 5 层（最上）：小碎件

### 接缝遮挡方案

| 跨接位置 | 用哪张 | 名称 | 规则 |
|---|---|---|---|
| 1/3 处 | FG-02 | 晾衣绳与白衬衫 | 遮挡件宽度需 ≥ 接缝长度的 1.5 倍，颜色与两侧都不同 |
| 2/3 处 | FR-03 | 锈迹污渍贴 | 遮挡件宽度需 ≥ 接缝长度的 1.5 倍，颜色与两侧都不同 |

### 电子拼贴操作

### 导入顺序

1. 新建画布（尺寸见上一节），背景保持透明
2. 导入 01_base，缩放到 70%–90%，居中偏下
3. 按 02_mid → 03_subject → 04_front → 05_frag 逐层导入，每层建一个组
4. 每件先按桌面、窗台或地面等承载位置定落点，再按同一场景的参照物微调大小
5. 每张贴纸保留完整表面，后来图层覆盖前者；不要为上层小物删除桌面或柜面的像素
6. 接缝用 05_frag 的元素横跨过去，宽度留到接缝的 1.5 倍
7. 导出 PNG（透明存档）+ JPG（发布用）

### 五条避坑

1. 不要一条提示词生成整套：物件会粘连，抠不开
2. 不要丢参考图：每件都带，否则画风逐件漂移
3. 不要合并图层：合并后不能局部删减、换色
4. 不要用带阴影的图：阴影会被一起抠进去，边缘发脏
5. 不要一次求完美：最终拼贴可能与锚定图有出入，预留检查、修边和微调

### 局部修改指令（生成后仍可改）

```
Remove the staircase. Keep all other walls, floor, roof, doors and windows unchanged. Preserve camera angle, perspective, palette and line weight.
去掉楼梯，其余墙体、地板、屋顶、门窗不变；保持视角、透视、配色与线条。也可把目标替换为去掉二层。
```

### 用户生成图片后的自建目录（建议；并非本 Skill 交付物）

```
my-scene/
├── canvas.psd            最终拼贴（保留图层）
└── assets/
    ├── 01_base/*.png     空基底
    ├── 02_mid/*.png      中景配件
    ├── 03_subject/*.png  主体
    ├── 04_front/*.png    前景
    └── 05_frag/*.png     碎件
```

### 质感与避坑

- 质感配比：当前镭射/透明件 4 件，占 25%，上限 30%。
- 镭射只做点缀，单块面积不超过全画面 1/10；两块镭射之间要有哑光材质隔开。
- PET 不可用于遮挡接缝（透底遮不住），接缝遮挡必须用和纸。
- 五层是五类分工组，不是图片图层上限；每件独立、完整保留，通过覆盖形成遮挡。
- 手账页在手机上要一屏看清：透明件不超过 10%，叠太多会糊
- 长条最容易出现“一条直线接缝”，接缝处必须跨一个元素
- 注意：点缀色对比度不足，已从 #5F7A55 调整为 #394933（主色 #B07A4A，对比度 2.634）

### 文字方案自检结果（不代表已验收图片）

11 项文字方案检查通过：分工组、分层顺序、深色高光、材质占比、提示词完整性、接缝建议、数量、对比度、文案与生成任务依赖；不代表图像效果已验收。

### 复用示例

| 换成这个用途 | 版式会变成 | 关键变化 |
|---|---|---|
| 手账 | 横向长条 1080×360 | 左低右高、右侧留白、两端留 24px |
| 咕卡 | 方形窗口 1080×1080 | 四角三角构图、右下留白 1/4、四边压边 |
| 流麻 | 悬浮 1080×1350 | 前后景 16–24px 偏移、悬浮物不对称、深色垫白墨 |
| 立牌 | 立体框 1200×1800 | 三层遮挡、前景放大 20%、底部留 64–80px |

---

生成时间：2026-11-14 17:17:54 ｜ seed：42 ｜ 主题库：theme_library.json v1.1.0

复现命令：

```bash
python scripts/plan.py --theme 旧街区 --use 手账 --style 复古 --complexity standard --seed 42
```

本方案只输出清单、版式与提示词，不生成图片、不调用绘图 API；配色与版式来自规则库，可解释、可复现。
