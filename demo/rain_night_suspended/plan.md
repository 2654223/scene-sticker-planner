# 雨夜书房 · 流麻造景贴纸方案

> 雨夜书房 ｜ 流麻 ｜ 治愈 ｜ 堆满版 ｜ 25 张 ｜ seed 7

> 文字方案自检通过（11/11）；图片尚未生成，出图后仍需检查。

本次交付仅为文字方案与提示词，不生成图片、不调用 API。图片由用户自行制作。

## 一、风格锚定参考图提示词

这张只锁风格，不拿来抠图或直接拼贴。先由用户自行生成，再把实际结果作为后续参考图。

- 英文：Create a 2.5D isometric cutaway view of a cozy study room on a rainy night, dollhouse perspective, vertical 4:5 framing, a single room, cutaway front wall, two visible walls. Clean sharp dark line-art, flat illustration, no gradients, no complex shadows. Color palette: deep blue and warm lamp yellow palette.
- 中文：创建雨夜书房的 2.5D 等轴测剖面图，娃娃屋剖开视角，竖向 4:5 画幅，单个房间，正面墙剖开，可见两面墙。干净锐利的深色轮廓线，扁平化插画，无渐变、无复杂阴影。配色：冷调雨夜（主 #2C3E50，辅 #A8BFD0，点缀 #F2B84B）。
- 负面词：no watermark, no collage, no grid, no sticker sheet, no inconsistent perspective

生成步骤和参考图依赖已写入可选 plan.json 的 generation_jobs；任务尚未执行。

### 方案速览与风格锁定

| 项目 | 内容 |
|---|---|
| 主题 | 雨夜书房（rain_night_study） |
| 用途 / 版式 | 流麻 / 悬浮流麻造景（4:5） |
| 复杂度 | 堆满版（rich） |
| 配件任务数 | 25 件（另有空基底；锚定图不计为贴纸） |
| 配色 | 冷调雨夜 ｜ 主 #2C3E50 / 辅 #A8BFD0 / 点缀 #F2B84B |
| 光影 | 冷蓝月光 + 暖黄台灯双光源，暖光只占 1/4 面积 |
| 材质倾向 | 白墨、PET、镭射 |
| 随机种子 | 7 |
| 自检 | 通过（0 个问题） |

| 角色 | 色值 | 用法 |
|---|---|---|
| 主色 main | #2C3E50 | 主体与大面积结构 |
| 辅色 sub | #A8BFD0 | 远景压淡、打底过渡 |
| 点缀 accent | #F2B84B | 只用于小碎件与高光，不超过 10% 面积 |

- 光影：冷蓝月光 + 暖黄台灯双光源，暖光只占 1/4 面积
- 阴影：冷蓝深影，湿面反光用横向高光条
- 主色/点缀色对比度：**6.137**（协议要求 ≥ 2.5）
- 配色提示：深色场景必须留至少 2 个高光点，否则整幅发闷

## 二、空基底贴纸提示词

实际附上锚定图，只保留空结构；不要带入家具，也不要预挖配件形状的洞。

- 英文：Using the provided anchor image as reference for style, line weight, palette, camera angle and perspective. Create the same empty 2.5D isometric cutaway a cozy study room on a rainy night shell, vertical 4:5 framing: walls, floors, roof, doors and windows only. Remove all furniture, props and decorations. Preserve the complete structure and continuous surfaces; do not cut gaps for future props. Clean sharp line-art, flat color, white background, isolated sticker base, no cast shadow. Colors: #2C3E50, #A8BFD0, #F2B84B.
- 中文：以提供的锚定图为参考，继承画风、线条、配色、视角和透视，创建同一雨夜书房的空基底，竖向 4:5 画幅。只保留墙体、地板、屋顶、门窗，移除全部家具、摆件与装饰。结构完整、表面连续，不为未来小物预留占位洞。清晰线稿、平涂、白底、独立基底、无投影。配色：主 #2C3E50，辅 #A8BFD0，点缀 #F2B84B。
- 负面词：no furniture, no props, no decorations, no watermark, no collage, no grid, no cast shadow

生成步骤和参考图依赖已写入可选 plan.json 的 generation_jobs；任务尚未执行。

### 电子制作参数建议（用户自行执行）

以下仅为用户后续自行生成、去背景和拼贴时的参数建议；本 Skill 不交付这些 PNG、PSD 或素材目录。

| 项目 | 建议 |
|---|---|
| 画布 | 1080 × 1350 px（4:5） |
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

### 远景打底（background）· 3 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| BG-01 | 湿玻璃反光底 | L | 120–176px | PET | 纹理打底 |
| BG-02 | 深蓝雨夜天空 | L | 120–176px | 白墨 | 纹理打底 |
| BG-03 | 暗色木地板 | L | 120–176px | 和纸 | 纹理打底 |

### 中景（midground）· 5 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| MG-01 | 小圆边几 | S | 20–32px | 和纸 | 普通 |
| MG-02 | 木窗框 | L | 120–176px | 和纸 | 遮接缝 |
| MG-03 | 黄铜台灯 | M | 48–88px | PET | 高光提亮 |
| MG-04 | 挂画相框 | S | 20–32px | 和纸 | 普通 |
| MG-05 | 旧地毯 | M | 48–88px | 和纸 | 纹理打底 |

### 主体（subject）· 3 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| SJ-01 | 满墙落地书架 | L | 120–176px | 和纸 | 视觉焦点 |
| SJ-02 | 窗边原木书桌 | L | 120–176px | 和纸 | 视觉焦点 |
| SJ-03 | 扶手沙发角 | M | 48–88px | 和纸 | 视觉焦点 |

### 前景（foreground）· 6 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| FG-01 | 亚麻窗帘褶皱 | M | 48–88px | 和纸 | 遮接缝 |
| FG-02 | 陶瓷马克杯 | S | 20–32px | 和纸 | 普通 |
| FG-03 | 窗台绿萝 | M | 48–88px | 和纸 | 遮接缝 |
| FG-04 | 打盹的猫 | S | 20–32px | 和纸 | 普通 |
| FG-05 | 散落的精装书 | S | 20–32px | 和纸 | 遮接缝 |
| FG-06 | 雨滴贴片 | S | 20–32px | PET | 高光提亮 |

### 小碎件（fragments）· 8 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| FR-01 | 暖黄光斑 | S | 20–32px | 镭射 | 高光提亮 |
| FR-02 | 睡衣挂在椅背 | S | 20–32px | 和纸 | 普通 |
| FR-03 | 细碎星点光晕 | S | 20–32px | 镭射 | 高光提亮 |
| FR-04 | 布艺书签 | S | 20–32px | 和纸 | 普通 |
| FR-05 | 咖啡渍圆环 | S | 20–32px | 和纸 | 普通 |
| FR-06 | 手写便签 | S | 20–32px | 和纸 | 普通 |
| FR-07 | 钢笔字迹胶带 | S | 20–32px | 和纸 | 遮接缝 |
| FR-08 | 玻璃水珠 | S | 20–32px | PET | 高光提亮 |

### 逐件素材提示词

### 远景打底（3 张）

**BG-01 湿玻璃反光底** ｜ L ｜ PET ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a wet glass reflection backdrop panel, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, glossy transparent PET film, semi-translucent, large background panel, edge-to-edge texture, no focal point, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：湿玻璃反光底。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**BG-02 深蓝雨夜天空** ｜ L ｜ 白墨

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a deep blue rainy night sky panel, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, opaque white ink base layer, solid color, large background panel, edge-to-edge texture, no focal point, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：深蓝雨夜天空。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**BG-03 暗色木地板** ｜ L ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a dark wooden floor texture panel, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, large background panel, edge-to-edge texture, no focal point, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：暗色木地板。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

### 中景（5 张）

**MG-01 小圆边几** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a small round side table, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：小圆边几。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**MG-02 木窗框** ｜ L ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a wooden window frame with divided panes, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, large focal element, occupies about one third of the sticker canvas, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：木窗框。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**MG-03 黄铜台灯** ｜ M ｜ PET ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a brass desk lamp with a warm shade, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, glossy transparent PET film, semi-translucent, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：黄铜台灯。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**MG-04 挂画相框** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a framed picture hanging on a wall, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：挂画相框。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**MG-05 旧地毯** ｜ M ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a worn patterned rug corner, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：旧地毯。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

### 主体（3 张）

**SJ-01 满墙落地书架** ｜ L ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a floor-to-ceiling bookshelf filled with books, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, large focal element, occupies about one third of the sticker canvas, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：满墙落地书架。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**SJ-02 窗边原木书桌** ｜ L ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a wooden desk set against a window, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, large focal element, occupies about one third of the sticker canvas, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：窗边原木书桌。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**SJ-03 扶手沙发角** ｜ M ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a corner of a fabric armchair with a cushion, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：扶手沙发角。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

### 前景（6 张）

**FG-01 亚麻窗帘褶皱** ｜ M ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a linen curtain fold with soft drape, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：亚麻窗帘褶皱。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FG-02 陶瓷马克杯** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a ceramic mug with steam, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：陶瓷马克杯。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FG-03 窗台绿萝** ｜ M ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a trailing pothos plant on a windowsill, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：窗台绿萝。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FG-04 打盹的猫** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a curled sleeping cat, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：打盹的猫。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FG-05 散落的精装书** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a few hardcover books lying open on a surface, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：散落的精装书。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FG-06 雨滴贴片** ｜ S ｜ PET ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a cluster of rain droplets on glass, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, glossy transparent PET film, semi-translucent, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：雨滴贴片。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

### 小碎件（8 张）

**FR-01 暖黄光斑** ｜ S ｜ 镭射 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a warm yellow light bloom patch, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, holographic laser film, rainbow iridescent reflection, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：暖黄光斑。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-02 睡衣挂在椅背** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a pajama shirt draped over a chair back, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：睡衣挂在椅背。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-03 细碎星点光晕** ｜ S ｜ 镭射 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a scatter of tiny sparkle glows, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, holographic laser film, rainbow iridescent reflection, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：细碎星点光晕。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-04 布艺书签** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a fabric bookmark with tassel, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：布艺书签。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-05 咖啡渍圆环** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a circular coffee stain ring, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：咖啡渍圆环。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-06 手写便签** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a small handwritten sticky note, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：手写便签。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-07 钢笔字迹胶带** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a strip of tape with fountain pen handwriting, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：钢笔字迹胶带。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-08 玻璃水珠** ｜ S ｜ PET ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a single large water droplet on glass, soft watercolor illustration, muted cool tones, cozy lighting, deep blue and warm lamp yellow palette, on an opaque white ink base layer, glossy transparent PET film, semi-translucent, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：玻璃水珠。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

## 四、分层拼贴操作指南与避坑提醒

### 构图版式：悬浮流麻造景

- 成品比例：**4:5**
- 画布建议：1080 × 1350 px（4:5，数字流麻/动态壁纸）

**排版指令**

1. 底层铺远景并加白墨，中层悬浮物错落分布，至少 3 处不对称
2. 前景层与中景层留 16–24px 视觉偏移，避免压平
3. 悬浮元素选轻质（气泡/羽毛/光点），不放大块实体
4. 按五类分工组织，每件保留独立图层；检查透明叠加是否影响清晰度

**这个版式的注意点**

- 叠太多透明层会糊，镭射占比压到 25% 以内
- 深色底必须垫白墨，否则颜色发灰
- 边缘留 8px 余量，贴满会顶到画布边

### 分层顺序与覆盖关系

1. 第 1 层（最底）：远景打底
2. 第 2 层：中景
3. 第 3 层：主体
4. 第 4 层：前景
5. 第 5 层（最上）：小碎件

### 接缝遮挡方案

| 跨接位置 | 用哪张 | 名称 | 规则 |
|---|---|---|---|
| 中部悬浮层 | MG-02 | 木窗框 | 遮挡件宽度需 ≥ 接缝长度的 1.5 倍，颜色与两侧都不同 |
| 板内对角 | FG-01 | 亚麻窗帘褶皱 | 遮挡件宽度需 ≥ 接缝长度的 1.5 倍，颜色与两侧都不同 |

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

- 深色场景：所有彩色元素下方先铺白墨，否则颜色发灰、流麻还会透板。
- 质感配比：当前镭射/透明件 6 件，占 24%，上限 30%。
- 镭射只做点缀，单块面积不超过全画面 1/10；两块镭射之间要有哑光材质隔开。
- PET 不可用于遮挡接缝（透底遮不住），接缝遮挡必须用和纸。
- 五层是五类分工组，不是图片图层上限；每件独立、完整保留，通过覆盖形成遮挡。
- 叠太多透明层会糊，镭射占比压到 25% 以内
- 深色底必须垫白墨，否则颜色发灰
- 边缘留 8px 余量，贴满会顶到画布边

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

生成时间：2026-11-14 17:17:54 ｜ seed：7 ｜ 主题库：theme_library.json v1.1.0

复现命令：

```bash
python scripts/plan.py --theme 雨夜书房 --use 流麻 --style 治愈 --complexity rich --seed 7
```

本方案只输出清单、版式与提示词，不生成图片、不调用绘图 API；配色与版式来自规则库，可解释、可复现。
