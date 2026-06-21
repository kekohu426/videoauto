# 单镜头图片 Prompt 模板

Generate one standalone 9:16 vertical mobile-first illustration frame for a Chinese tech explainer short video.

Intent:
This frame is part of a mobile short video adapted from a Chinese article. It must be readable on a phone in 1 second.

Style:
Clean minimalist technical explainer illustration, white or near-white background, sparse line art, controlled color accents, strong center focus, elegant and soft if needed, not a PPT slide, not a dense infographic, not a UI collage. This prompt should be used together with the previously tuned article-to-video-frame skill logic: first determine frame role and visual task, then render the frame.

Character/IP:
If a reference character image is provided, keep the character identity aligned with that IP's visible hairstyle silhouette, vibe, and overall illustrated presence. Default target is a soft, professional, urban female creator / AI-content host feeling: knowledgeable, graceful, not childish, not fashion-poster-like. Clothing can be redesigned if needed. Keep the result graceful, mature, and unified.

Composition constraints:
- 9:16 vertical
- Key subject inside center-safe area
- Top area reserved for UI / title safety
- Bottom area reserved for subtitles
- One frame, one idea

Frame role:
{{FRAME_ROLE}}

Core idea:
{{CORE_IDEA}}

Composition:
{{COMPOSITION}}

Optional short Chinese labels:
{{LABELS}}

Constraints:
Phone-readable, clean, not crowded, not too much text, no watermark, no border, no extra logos.
