# 模板

## Shot list 模板

```text
请把下面这篇中文技术文章拆成适合视频号手机端竖屏视频的画面分镜。

要求：
- 默认输出 6-10 张，除非文章特别短或特别长
- 每张只讲一个核心意思
- 优先照顾手机端观看，不要做 PPT 页面
- 顶部和底部要预留 UI / 字幕安全区
- 画面重心放在中间区域
- 技术内容优先转成结构关系、对比或物理隐喻

每张分镜输出：
1. 序号
2. 对应内容位置
3. 画面任务
4. 核心意思
5. 分镜类型
6. 主体物件 / 动作
7. 画面中心焦点
8. 建议短文字
9. 是否适合封面/转场/结尾

文章如下：
"""
{article}
"""
```

## 单张生图模板

```text
Generate one standalone 9:16 vertical mobile-first illustration frame for a Chinese tech explainer short video.

Intent:
This image is one frame in a mobile video sequence adapted from a technical article. It must be readable on a phone in 1 second and focus on one core idea only.

Style:
Clean minimalist hand-drawn tech explainer illustration, white or near-white background, sparse black line art, lots of negative space, restrained orange/red/blue accents, slightly absurd but rational metaphor, not cute, not a PPT slide, not a UI screenshot collage, not a formal architecture diagram.

Mobile composition constraints:
9:16 vertical composition. Put the key subject and key relationship inside the center 60% of the frame. Keep the top 12%-15% and bottom 15%-20% visually simple for UI and subtitles. No tiny details. No dense text blocks. At most 0-6 very short Chinese labels.

Frame role:
{frame_role}

Core idea:
{core_idea}

Frame type:
{frame_type}

Composition:
{composition}

Suggested elements:
{element_1} / {element_2} / {element_3} / {element_4}

Optional short Chinese labels:
{label_1} / {label_2} / {label_3} / {label_4}

Color logic:
Black or dark gray for main line art and main objects. Orange for the primary path or action. Red only for conflict, breakage, warning, or key outcome. Blue only for system state, feedback, or secondary note.

Hard constraints:
One frame, one idea. Mobile readable. Do not make it horizontally composed. Do not place the key object near the very top or very bottom. Do not turn it into a slide page, courseware, dashboard, poster, or dense infographic. Invent a fresh metaphor from the article instead of reusing a generic funnel or pipeline unless the article truly needs it.
```

## 图像编辑模板

```text
Edit the provided 9:16 video frame image.
Change only: {requested_change}
Keep unchanged: composition intent, vertical aspect ratio, center focal area, clean background, overall line style, and all unrelated objects.
Do not add extra text. Do not move the main focal object into the top or bottom risk area.
```
