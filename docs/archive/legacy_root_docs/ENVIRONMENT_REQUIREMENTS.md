# Environment Requirements

## 必需能力

### 1. 系统依赖
- ffmpeg：必需
- ffprobe：强烈建议（没有时，build_srt.py 会尝试回退）
- Python 3.10+

### 2. Python 依赖
- jsonschema

安装示例：

```bash
pip install jsonschema
```

### 3. 字体
- 需要一个可用于中文字幕与署名的中文字体
- Windows 推荐：`C:/Windows/Fonts/msyh.ttc`
- Linux 推荐：`/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc`

### 4. 平台能力
- 图片生成 / 编辑
- TTS
- 文件读写
- 视频合成（或可运行 ffmpeg）

## 编码建议
- 文档统一使用 UTF-8
- Windows PowerShell 读取时请显式使用 UTF-8
