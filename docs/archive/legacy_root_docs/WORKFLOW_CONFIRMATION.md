# 爆款视频 Agent 分阶段确认工作流

目标：每个阶段都有明确产物，用户确认后再进入下一步。正式流程不应该从选题直接跑到成片。

## 1. 生成预生产策划稿

命令：

```powershell
python scripts\run_agent.py plan "Loop Engineering" projects\loop_engineering_v2
```

产物：

```text
projects\loop_engineering_v2\working\preproduction_manifest.json
```

确认重点：

- 选题卡：话题、目标观众、爆点角度、核心冲突、一句话观点。
- 标题候选：是否够短、够新、够有点击理由。
- 口播结构：0-3 秒钩子、3-10 秒冲突、10-25 秒机制、25-40 秒方法、40-55 秒收尾。
- 分镜：每一屏是否有观看理由和截图价值。
- 视觉事实：产品名、URL、方法论、步骤是否准确。
- 审核分：`review_scores.decision` 必须是 `pass`。

## 2. 生成生产级 scene manifest

命令：

```powershell
python scripts\run_agent.py build-scenes projects\loop_engineering_v2
```

产物：

```text
projects\loop_engineering_v2\working\scene_manifest.json
projects\loop_engineering_v2\delivery\scene_manifest.json
```

确认重点：

- 每个 scene 的 `voiceover` 是否来自分镜。
- `image_prompt` 是否准确表达该镜头。
- `must_show_text` 是否完整。
- `overlay_texts` 是否只放产品名、URL、方法论等关键事实。
- 不应再出现原文粗暴拆句式分镜。

## 3. 生成图片

命令：

```powershell
python scripts\run_agent.py generate-images projects\loop_engineering_v2
```

产物：

```text
projects\loop_engineering_v2\images\scene01.png
projects\loop_engineering_v2\images\scene02.png
...
```

确认重点：

- 每张图是否一屏一个观点。
- 中心 60% 是否承载主要信息。
- 产品名、URL、方法论是否由后期贴片兜底。
- 至少 2 帧是否适合截图传播。
- 正式流程失败时不允许回退为本地占位图。

## 4. 视觉审核

命令：

```powershell
python scripts\run_agent.py review-visuals projects\loop_engineering_v2
```

产物：

```text
projects\loop_engineering_v2\working\visual_review.json
projects\loop_engineering_v2\delivery\visual_review.json
```

确认重点：

- 关键实体是否出现在画面设计或后期贴片里。
- 哪些镜头需要重生图。
- 哪些镜头需要人工修正。
- 截图价值是否足够。

## 5. 生成自然配音

命令：

```powershell
python scripts\run_agent.py generate-audio projects\loop_engineering_v2
```

产物：

```text
projects\loop_engineering_v2\audio\scene01.mp3
projects\loop_engineering_v2\audio\scene02.mp3
...
```

默认优先级：

```text
OpenAI TTS -> Edge TTS -> Windows TTS -> 静音占位
```

可调环境变量：

```powershell
$env:AGENT_TTS_PROVIDER="auto"
$env:AGENT_TTS_MODEL="gpt-4o-mini-tts"
$env:AGENT_TTS_VOICE="coral"
$env:AGENT_EDGE_TTS_VOICE="zh-CN-XiaoxiaoNeural"
$env:AGENT_TTS_RATE="+0%"
$env:AGENT_TTS_PITCH="+0Hz"
```

确认重点：

- 声音是否像真人短视频口播。
- 语速是否自然。
- 停顿是否舒服。
- 是否仍然有机器朗读感。

## 6. 生成字幕

命令：

```powershell
python scripts\run_agent.py build-subtitles projects\loop_engineering_v2
```

产物：

```text
projects\loop_engineering_v2\subtitles\final.srt
projects\loop_engineering_v2\delivery\subtitles.srt
```

确认重点：

- 字幕是否短句切分。
- 是否覆盖底部安全区以内。
- 是否遮挡画面核心信息。

## 7. 渲染成片

命令：

```powershell
python scripts\run_agent.py render-final projects\loop_engineering_v2
```

产物：

```text
projects\loop_engineering_v2\delivery\final_video.mp4
```

确认重点：

- 前 3 秒是否有停留理由。
- 首帧是否不是空泛画面。
- 字幕是否顺滑。
- 关键事实文字是否准确。
- 总时长是否在 35-55 秒。

## 8. 查看项目状态

命令：

```powershell
python scripts\run_agent.py status projects\loop_engineering_v2
```

用途：

- 检查每个阶段产物是否存在。
- 快速判断下一步该跑什么。

## 9. 一键正式流程

确认所有规则都稳定后，可以用：

```powershell
python scripts\run_agent.py full-from-plan projects\loop_engineering_v2
```

注意：这个命令会串起完整流程。正式生产建议仍然优先使用分阶段命令，方便人工确认。
