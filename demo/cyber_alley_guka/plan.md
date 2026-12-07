# 赛博小巷 · 咕卡造景贴纸方案

> 赛博小巷 ｜ 咕卡 ｜ 科幻 ｜ 标准版 ｜ 16 张 ｜ seed 11

> 文字方案自检通过（11/11）；图片尚未生成，出图后仍需检查。

本次交付仅为文字方案与提示词，不生成图片、不调用 API。图片由用户自行制作。

## 一、风格锚定参考图提示词

这张只锁风格，不拿来抠图或直接拼贴。先由用户自行生成，再把实际结果作为后续参考图。

- 英文：Create a 2.5D isometric cutaway view of a cyberpunk back alley, dollhouse perspective, square 1:1 framing, one or two-story street frontage, wide horizontal layout, cutaway front wall. Clean sharp dark line-art, flat illustration, no gradients, no complex shadows. Color palette: neon cyan and magenta palette.
- 中文：创建赛博小巷的 2.5D 等轴测剖面图，娃娃屋剖开视角，方形 1:1 画幅，一到两层街面，横向长条布局，正面剖开。干净锐利的深色轮廓线，扁平化插画，无渐变、无复杂阴影。配色：霓虹青紫（主 #0D0B1F，辅 #21D4C2，点缀 #FF3D8B）。
- 负面词：no watermark, no collage, no grid, no sticker sheet, no inconsistent perspective

生成步骤和参考图依赖已写入可选 plan.json 的 generation_jobs；任务尚未执行。

### 方案速览与风格锁定

| 项目 | 内容 |
|---|---|
| 主题 | 赛博小巷（cyber_alley） |
| 用途 / 版式 | 咕卡 / 方形窗口造景（1:1） |
| 复杂度 | 标准版（standard） |
| 配件任务数 | 16 件（另有空基底；锚定图不计为贴纸） |
| 配色 | 霓虹青紫 ｜ 主 #0D0B1F / 辅 #21D4C2 / 点缀 #FF3D8B |
| 光影 | 霓虹背光，青紫双色边缘光，湿地面反射 |
| 材质倾向 | 镭射、PET、白墨 |
| 随机种子 | 11 |
| 自检 | 通过（0 个问题） |

| 角色 | 色值 | 用法 |
|---|---|---|
| 主色 main | #0D0B1F | 主体与大面积结构 |
| 辅色 sub | #21D4C2 | 远景压淡、打底过渡 |
| 点缀 accent | #FF3D8B | 只用于小碎件与高光，不超过 10% 面积 |

- 光影：霓虹背光，青紫双色边缘光，湿地面反射
- 阴影：纯黑硬阴影，边缘带青光描边
- 主色/点缀色对比度：**5.801**（协议要求 ≥ 2.5）
- 配色提示：镭射只做招牌与光效，主体结构用哑光，否则看不出层次

## 二、空基底贴纸提示词

实际附上锚定图，只保留空结构；不要带入家具，也不要预挖配件形状的洞。

- 英文：Using the provided anchor image as reference for style, line weight, palette, camera angle and perspective. Create the same empty 2.5D isometric cutaway a cyberpunk back alley shell, square 1:1 framing: walls, floors, roof, doors and windows only. Remove all furniture, props and decorations. Preserve the complete structure and continuous surfaces; do not cut gaps for future props. Clean sharp line-art, flat color, white background, isolated sticker base, no cast shadow. Colors: #0D0B1F, #21D4C2, #FF3D8B.
- 中文：以提供的锚定图为参考，继承画风、线条、配色、视角和透视，创建同一赛博小巷的空基底，方形 1:1 画幅。只保留墙体、地板、屋顶、门窗，移除全部家具、摆件与装饰。结构完整、表面连续，不为未来小物预留占位洞。清晰线稿、平涂、白底、独立基底、无投影。配色：主 #0D0B1F，辅 #21D4C2，点缀 #FF3D8B。
- 负面词：no furniture, no props, no decorations, no watermark, no collage, no grid, no cast shadow

生成步骤和参考图依赖已写入可选 plan.json 的 generation_jobs；任务尚未执行。

### 电子制作参数建议（用户自行执行）

以下仅为用户后续自行生成、去背景和拼贴时的参数建议；本 Skill 不交付这些 PNG、PSD 或素材目录。

| 项目 | 建议 |
|---|---|
| 画布 | 1080 × 1080 px（1:1） |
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
| BG-01 | 楼群剪影 | L | 144–208px | 白墨 | 纹理打底 |
| BG-02 | 电缆网底纹 | L | 144–208px | 和纸 | 纹理打底 |

### 中景（midground）· 3 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| MG-01 | 铁皮楼梯 | M | 56–96px | 和纸 | 普通 |
| MG-02 | 空调外机 | S | 24–40px | 和纸 | 普通 |
| MG-03 | 霓虹招牌 | M | 56–96px | 和纸 | 高光提亮 |

### 主体（subject）· 2 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| SJ-01 | 全息广告牌 | L | 144–208px | 和纸 | 视觉焦点 |
| SJ-02 | 霓虹店招墙 | M | 56–96px | 和纸 | 视觉焦点 |

### 前景（foreground）· 4 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| FG-01 | 前景电缆 | M | 56–96px | 和纸 | 遮接缝 |
| FG-02 | 蒸汽雾团 | M | 56–96px | PET | 高光提亮 |
| FG-03 | 废弃机器人 | S | 24–40px | 和纸 | 普通 |
| FG-04 | 垃圾桶 | S | 24–40px | 和纸 | 普通 |

### 小碎件（fragments）· 5 件

| 编号 | 名称 | 尺寸档 | 建议尺寸 | 材质 | 作用 |
|---|---|---|---|---|---|
| FR-01 | 电流火花 | S | 24–40px | 镭射 | 高光提亮 |
| FR-02 | 雨水溅点 | S | 24–40px | 和纸 | 普通 |
| FR-03 | 数据光点 | S | 24–40px | 镭射 | 高光提亮 |
| FR-04 | 灯牌文字 | S | 24–40px | 和纸 | 普通 |
| FR-05 | 故障条纹 | S | 24–40px | 镭射 | 高光提亮 |

### 逐件素材提示词

### 远景打底（2 张）

**BG-01 楼群剪影** ｜ L ｜ 白墨

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: distant building silhouettes, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, opaque white ink base layer, solid color, large background panel, edge-to-edge texture, no focal point, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：楼群剪影。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**BG-02 电缆网底纹** ｜ L ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a dense cable web texture overlay, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, large background panel, edge-to-edge texture, no focal point, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：电缆网底纹。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

### 中景（3 张）

**MG-01 铁皮楼梯** ｜ M ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: an exterior metal staircase, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：铁皮楼梯。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**MG-02 空调外机** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a wall-mounted air conditioner unit, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：空调外机。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**MG-03 霓虹招牌** ｜ M ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a vertical neon sign with glowing tubes, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：霓虹招牌。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

### 主体（2 张）

**SJ-01 全息广告牌** ｜ L ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a holographic billboard with glitch bands, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, large focal element, occupies about one third of the sticker canvas, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：全息广告牌。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**SJ-02 霓虹店招墙** ｜ M ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a wall of stacked neon shop signs, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：霓虹店招墙。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

### 前景（4 张）

**FG-01 前景电缆** ｜ M ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a bundle of hanging cables in the foreground, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：前景电缆。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FG-02 蒸汽雾团** ｜ M ｜ PET ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a puff of rising steam, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, glossy transparent PET film, semi-translucent, medium supporting element, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：蒸汽雾团。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FG-03 废弃机器人** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a small broken service robot, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：废弃机器人。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FG-04 垃圾桶** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: an overflowing metal trash bin, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：垃圾桶。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

### 小碎件（5 张）

**FR-01 电流火花** ｜ S ｜ 镭射 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: an electric spark burst, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, holographic laser film, rainbow iridescent reflection, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：电流火花。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-02 雨水溅点** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: water splash droplets, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：雨水溅点。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-03 数据光点** ｜ S ｜ 镭射 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a floating data light dot, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, holographic laser film, rainbow iridescent reflection, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：数据光点。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-04 灯牌文字** ｜ S ｜ 和纸 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a short glowing sign character block, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, matte washi paper texture, subtle fiber grain, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：灯牌文字。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

**FR-05 故障条纹** ｜ S ｜ 镭射 ＋白墨底

> 英文：using the provided image as reference style, separated individual prop sticker, Only include: a glitch scanline strip, cyberpunk illustration, neon rim light, high contrast, neon cyan and magenta palette, on an opaque white ink base layer, holographic laser film, rainbow iridescent reflection, small accent element, compact, white background, no shadow, die-cut sticker with clear cut edge, isolated, centered, full subject in frame, consistent line weight, uniform outline, inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers, do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props
>
> 中文：以参考图为风格，独立单件道具贴纸：故障条纹。只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底、下方垫不透明白墨，无阴影，清晰裁切边，主体完整居中。表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。
>
> 负面：no background scenery, no complex background, no realistic photo, no drop shadow, no text watermark, no blurry edges, no cropped subject, no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props

## 四、分层拼贴操作指南与避坑提醒

### 构图版式：方形窗口造景

- 成品比例：**1:1**
- 画布建议：1080 × 1080 px（1:1）

**排版指令**

1. 四角三角构图：左上、左下、右上各置一组元素，右下留 1/4 呼吸区
2. 窗口四边各有 2–3 个元素压边，形成“从窗口望出去”的框感
3. 中心区域只放中景，不放最大主体，避免像贴歪
4. 上下用同色系元素呼应，形成视觉闭环

**这个版式的注意点**

- 方形展示看中央，镭射放边缘比放中心更耐看
- 压边元素要跨过窗口四角，否则框感立不住

### 分层顺序与覆盖关系

1. 第 1 层（最底）：远景打底
2. 第 2 层：中景
3. 第 3 层：主体
4. 第 4 层：前景
5. 第 5 层（最上）：小碎件

### 接缝遮挡方案

| 跨接位置 | 用哪张 | 名称 | 规则 |
|---|---|---|---|
| 左上角 | FG-01 | 前景电缆 | 遮挡件宽度需 ≥ 接缝长度的 1.5 倍，颜色与两侧都不同 |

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
- 质感配比：当前镭射/透明件 4 件，占 25%，上限 30%。
- 镭射只做点缀，单块面积不超过全画面 1/10；两块镭射之间要有哑光材质隔开。
- PET 不可用于遮挡接缝（透底遮不住），接缝遮挡必须用和纸。
- 五层是五类分工组，不是图片图层上限；每件独立、完整保留，通过覆盖形成遮挡。
- 方形展示看中央，镭射放边缘比放中心更耐看
- 压边元素要跨过窗口四角，否则框感立不住
- 注意：为满足「镭射/PET ≤ 30%」，已将 5 件降级为和纸：MG-03 霓虹招牌（镭射→和纸）、SJ-01 全息广告牌（PET→和纸）、SJ-02 霓虹店招墙（镭射→和纸）、FR-02 雨水溅点（PET→和纸）、FR-04 灯牌文字（PET→和纸）
- 注意：主题自带配色 neon_cyan 更贴合主题，未采用风格「科幻」的 sci_blue
- 注意：本套只有 1 个和纸类接缝遮挡件，已把跨接位置从 2 处减到 1 处；建议补到 2 个，长条与窗口版式对硬接缝最敏感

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

生成时间：2026-11-14 17:17:54 ｜ seed：11 ｜ 主题库：theme_library.json v1.1.0

复现命令：

```bash
python scripts/plan.py --theme 赛博小巷 --use 咕卡 --style 科幻 --complexity standard --seed 11
```

本方案只输出清单、版式与提示词，不生成图片、不调用绘图 API；配色与版式来自规则库，可解释、可复现。
