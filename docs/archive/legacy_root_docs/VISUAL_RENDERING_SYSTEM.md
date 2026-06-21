# Video Visual Rendering System

## 发布级默认规则

正式发视频号时，不使用快速预览参数。

发布版固定规则：

- HTML/CSS 画面按 3x 源图采样。
- 成片仍输出 1080x1920，保证视频号竖屏兼容。
- 默认关闭 Ken Burns 漂移，避免文字边缘被动态重采样。
- 使用 Lanczos 缩放。
- 字幕保持单行，底部安全区不压内容。
- 正文、卡片、注释优先手机端可读，不追求小字精致。
- 发布上传版使用高码率 CBR 文件，减少平台二次压缩损失。

推荐命令：

```powershell
python scripts\run_agent.py render-publish <project_dir>
```

输出：

```text
delivery/final_video_publish.mp4
delivery/final_video_publish_upload.mp4
```

其中 `final_video_publish_upload.mp4` 优先用于视频号上传。

## 预览版和发布版

预览版用于快速确认内容、口播、页面方向：

```powershell
python scripts\run_agent.py render-final <project_dir>
```

发布版用于真正上传：

```powershell
python scripts\run_agent.py render-publish <project_dir>
```

不要把预览版当最终上传文件。

## 视觉世界和子视觉世界

系统现在分两层选风格：

- `visual_world`：整条视频的大视觉体系。
- `visual_subworld`：同一体系下的内容类型变体。

当前内置子视觉世界：

- `Avocado Reading Journal`：读书推荐、教育观点、书籍拆解。
- `Avocado Tech Manual`：AI 教程、Agent 工作流、方法论。
- `Avocado Product Lab`：工具测评、产品介绍、开源项目。
- `Avocado Data Story`：数据故事、成本、统计、数字驱动内容。
- `Avocado Editorial Opinion`：观点、误区纠正、反常识表达。

同一色系可以保持账号一致性，但不同内容必须选择不同子视觉世界。

## 手机端画面底线

每张画面必须先过手机端标准：

- 标题必须一眼读懂。
- 正文少而大，不堆满屏。
- 卡片副文不使用浅灰小字。
- URL、产品名、方法论名必须高对比可读。
- 背景纹理不能抢字。
- 字幕区不能遮挡正文。
- 每屏只有一个主表达。

## 视觉探索

用于继续探索更惊艳的画面方向：

```powershell
python scripts\explore_visual_directions.py output\visual_direction_exploration
```

输出：

```text
output/visual_direction_exploration/visual_direction_contact_sheet.png
```

这个命令只做样片探索，不进入正式成片。

## Article Workflow DNA v2

��ǰ `Avocado Cream Field Manual` ����ʽ����Ĭ���Ӿ��㣬���Թ��ںŹ�������ͼ̽�������

Ŀ�겻������PPT ��Ƭ�������ǰ�һ�Ÿ߼���������ɽ�ͼ��֪ʶ����ͼ���������Ƶ���������档

���Ĺ���

- ������ţ�͹��� + �̻�ֽ�棬�����񣬲�ʹ�ð�ɫ�Ƽ���塣
- �ṹ�������ס�ǿ���Ρ�һ��һ�����ı��
- ���壺���Ĵ��ֺ����ȣ������ٶ��������ֹС�ֶѵ���
- ��������īɫ����ߣ��γ��ֻ�֪ʶ��Ƭ�С�
- ǿ����ţ�͹����������ݺͺ��Ľ��ۣ���ɫֻ��·��/ǿ����
- ͷ�������ϽǱ��� IP�����ϽǱ���ҳ�룬����������˵����
- �ײ���������Ļ��ȫ�������Ѻ�������ѹ���ײ���
- ģ�壺Data Evidence Stack��Before After Bench��Reading Margin Notes��Checklist��Summary ��ģ�����̳������Ӿ� DNA��
- ��Ч��ֻ����ʱ����������һ���Գ��֣�����ȶ� hold������ѭ����˸��

����Ӿ����Ѿ�д�� `scripts/render_html_frames.py` �� `final_theme_overrides_css()`��������ʽ HTML ��Ƶ֡Ĭ�ϼ̳С�
