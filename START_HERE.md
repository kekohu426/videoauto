# vedioauto 项目入口

这是一个面向视频号发布的 AI 视频生产工作流。当前主流程已经固定为：

```text
plan
-> build-scenes
-> design-visuals
-> render-html-frames
-> build-frame-contact-sheet
-> submit-review
-> require-lark-review-pass
-> generate-audio
-> build-subtitles
-> render-motion-scenes
-> review-motion
-> render-publish
```

## 你应该先看什么

1. `PROJECT_STRUCTURE.md`：看懂每个目录是干什么的。
2. `docs/production_rules.md`：看懂当前生产规则。
3. `docs/workflow_test_plan.md`：看懂每个阶段怎么验证。
4. `docs/integrations.md`：看懂外部能力和飞书审核怎么接。
5. `video_pipeline/README.md`：看懂主程序代码包。

## 当前唯一正式入口

```powershell
python scripts\run_agent.py <command> <args>
```

不要再使用旧的 `full`、`full-local-draft`、`render-final` 等捷径。它们已经被禁用，因为会绕过视觉策略、飞书审核、质量检查和发布渲染规则。

## 当前硬规则

- 默认视觉系统：牛油果绿 + 奶黄，代码名 `Avocado Cream Field Manual`。
- 默认语速：`1.5x`。
- 片头和片尾必须作为真实 scene 进入 manifest。
- 飞书审核未全部通过，不允许生成音频、字幕和最终发布视频。
- 画面必须优先适配手机端，底部字幕安全区不能遮挡核心内容。
- 动效必须是一次性 timeline 动效，不允许循环闪烁。

## 根目录怎么看

根目录只保留入口、源码目录、测试目录和当前有效文档。历史文档已经归档到：

```text
docs/archive/legacy_root_docs/
```

这些归档文件只作历史参考，不再作为当前工作流依据。
