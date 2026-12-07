# 造景贴纸通用提示词与任务约定

本文件是方案模板，不执行出图。正向词与负面词分开输出；用户自行接入工具或 API，实际附上参考图。以下 A/B/C 名称固定为：A 锚定、B 独立配件、C 空基底；执行顺序是 A → C → B → 人工拼贴。

## 模板 A：风格锚定参考图

只锁定整套画风、线条、配色、透视和空间。它不是可直接拼贴的素材，也不是用来裁出残缺物件的图。

英文：

```text
Create a 2.5D isometric cutaway view of {theme}, dollhouse perspective.
{space description}. {aspect ratio}.
Clean sharp dark line-art, flat illustration, no gradients, no complex shadows.
Color palette: {specific colors}. Establish one consistent camera angle and object scale.
```

中文：

```text
创建{主题}的2.5D等轴测剖面图，娃娃屋视角，{空间与楼层说明}，{画幅}。
干净锐利深色轮廓线，平涂，无渐变、无复杂阴影，配色为{具体色名/色值}。
整张图使用一致的视角和物件尺度。
```

默认视角和画风可替换；用户指定满幅室内、像素或水彩时，同步修改后续全部模板。锚定图需要画场景，不能套用单件的“无背景景物”负面词。

## 模板 C：空基底

实际附上锚定图，只保留结构。完整空房间/空巷道是底层载体，不含家具，也不挖出未来小物件的占位洞。

英文：

```text
Using the provided anchor image as reference for style, line weight, palette,
camera angle and perspective, create the same empty {theme} shell.
Keep only walls, floor, roof, doors and windows. Remove all furniture, props
and decorations. Preserve the complete structure and continuous surfaces.
White background, isolated sticker base, no cast shadow.
```

中文：

```text
以提供的锚定图为参考，继承其画风、线条、配色、视角和透视，生成同一空间的空基底。
只保留墙、地、屋顶、门窗，移除家具、道具和装饰；保留完整结构和连续表面。
白底、独立基底、不带投影。
```

## 模板 B：独立配件

一条任务生成一张配件，不用一张贴纸板代替独立件。一件明确组合件可以保留整体，例如“茶壶茶杯组”；不要把无关家具合成完整室内。

英文：

```text
Using the provided image as reference style, design a separated individual prop sticker.
Only include: {one object or one explicitly named prop group}.
Inherit the reference image's line weight, color palette, camera angle and perspective.
Show the complete object and its continuous surfaces, including parts that may be covered later.
Do not cut holes for other stickers. Do not attach unrequested floor tiles, room fragments or extra props.
Clean line-art, flat color, white background, no shadow,
die-cut sticker with clear cut edge, isolated, centered, full subject in frame.
```

中文：

```text
以提供的图片为风格参考，设计一张独立配件贴纸。只包含：{本件或明确组合件}。
继承参考图的线条粗细、配色、视角与透视。主体完整，表面连续，包含后续可能被遮挡的必要部分。
不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片和额外道具。
清晰线稿、平涂、白底、无阴影、清晰裁切边、独立居中、主体完整不出框。
```

配件负面词：

```text
no background scenery, no complex background, no realistic photo, no drop shadow,
no text watermark, no blurry edges, no cropped subject, no grid, no collage,
no sticker sheet, no multiple unrelated subjects, no unrequested floor platform,
no missing surface patches for other props
```

白底四项检查：`white background`、`no shadow`、清晰独立边缘、完整主体。白底是绘图背景约定，不等于已经得到透明 PNG；去背景与边缘检查由用户完成。厚白边不是必需的装饰效果。

## 室内复古道具池

根据主题挑选，不要求全选，也不因为存在素材池就强行加入不合理物件。

| 类别 | 备选元素 |
|---|---|
| 家具 | 双人沙发、扶手椅、圆木茶几、软包凳、脚凳、地毯 |
| 软装与陈设 | 带画框挂画、壁炉与摆件、嵌入式满书书架、落地大摆钟 |
| 小物 | 茶壶茶杯组、书本、花瓶、盆栽 |

与现有32主题元素池结合使用；室外、街道、废墟和森林主题优先用对应主题库，不把室内家具池套过去。

## 局部修改模板

由用户把当前待修改图片传给自己的编辑接口。明确改什么、保留什么，避免整个空间被重画。

```text
Remove the staircase. Keep the walls, floor, roof, doors and windows unchanged.
Preserve the camera angle, perspective, composition, palette and line weight.
```

```text
去掉楼梯，保持其余墙体、地板、屋顶、门窗不变，保持视角、透视、构图、配色和线条不变。
```

另可替换目标为 `remove the second floor` / 去掉二层，或删除指定家具。不要把“删除局部”变成切断其他贴纸主体。

## API 任务约定

`plan.json` 的 `generation_jobs` 只提供模型无关任务描述：

- `id`：任务标识。
- `kind`：`anchor`、`base`、`prop`。
- `depends_on`：用户程序先完成哪些任务。
- `reference_task_ids`：调用时需实际附上哪些任务产生的图像。
- `prompt_en` / `prompt_zh` / `negative_prompt`：中英正向词与负面词。

先执行锚定，再执行基底，配件按件分批；可以并行不同配件请求，但不能把整套物件合成一次出图任务。任务 ID 不是图片地址，用户程序要把实际生成结果映射回任务 ID。不同 API 的参考图、负面词和尺寸字段由用户自己适配。本 Skill 不保存密钥、不发送请求、不宣称生成任务已完成。

## 每次完整交付必须提醒

1. 不用一条提示词生成整套可直接拼贴素材；每件分离生成，再人工叠放。
2. 每件实际携带同一锚定图，仅写“参考风格”文字不能替代图像输入。
3. 先试少量大件和小物，检查画风、尺度、透视与完整性，再分批继续。
4. 模型可控性有限，最终拼贴与参考可能不同；可能需要修边、微调和局部重生，不保证一次完成。
5. 桌子是完整桌子，杯子是完整杯子。后来者只覆盖前者，移开杯子仍是桌面。
