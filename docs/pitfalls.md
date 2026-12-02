[← 返回仓库首页](../README.md)

# 🛠️ 提示词自检与常见写作误区（Prompt Checklist & Pitfalls）

> 提交生成前建议重点核对台词引号、语速时长预算、角色括号边界与声学材质词，避开以下高频写作误区。

## 格式、时长与参数边界误区（Format, Timing & Parameter Boundaries）

| 常见误区与推荐改写 | English Summary | 作用说明 |
| :--- | :--- | :--- |
| ❌ 对白未加双引号或全篇无引号台词 → ✅ 所有需发声的词句均用双引号包裹，纯声景可保留极短气声后分轨提取 | Always wrap spoken/sung lines in double quotes | `避免漏读台词或请求被拒` |
| ❌ 2 秒窗口硬塞 20 个汉字 → ✅ 中文按每秒 3~5 字、英文按每秒 2~2.5 词核算时长，呼吸停顿额外留白 | Keep Mandarin <= 3-5 chars/s and English <= 2-2.5 words/s; budget extra time for sighs/pauses | `规避视频重配拒答与吞字抢拍` |
| ❌ 视频重配漏写原片某一句台词 → ✅ 原片所有开口说话片段必须逐句完整写在引号内，无声角色注明不发声 | Include every spoken line in video-dubbing; omitting a spoken turn triggers refusal | `规避重配接口拒生` |
| ❌ 同时传入 reference_image 与 reference_audios → ✅ 二者互斥不可同传；subtitle_url 与 glossaries 亦互斥 | Do not combine reference_image with reference_audios, or subtitle_url with glossaries | `规避参数互斥报错` |
| ❌ 用德语/法语/日语原声视频调视频翻译 → ✅ 视频翻配目前仅支持中文或英文原声视频作为源输入 | Video translation currently requires Chinese or English source speech | `明确源语言边界` |
| ❌ 上传低于 300px 的低清视频或小于 2s 的参考音频 → ✅ 视频宽高需在 [300,6000]px 且时长 4~360s，参考音频每段 2~30s | Ensure video is 300-6000px (4-360s) and each reference audio is 2-30s | `规避素材挂载失败` |
| ❌ 直接引用现成商业歌曲歌词 → ✅ 广告 Jingle 或角色唱段请自行编写原创短词 | Use original lyrics for sung lines and jingles | `避免触发版权风控拦截` |

## 劣化音质的伪专业词与视觉废词（P1 纠偏）（Quality-Degrading Filler & Visual Noise）

| 常见误区与推荐改写 | English Summary | 作用说明 |
| :--- | :--- | :--- |
| ❌ 在角色括号里只写“声音好听、自然清晰” → ✅ 换成可感知的具体声线词，如“嗓音低沉，轻微沙哑，略带鼻音” | Replace vague 'nice natural voice' filler with concrete timbre traits | `减少机械播音腔，提升人物辨识度` |
| ❌ 把当句“愤怒咆哮、哭腔”塞进角色固定括号 → ✅ 括号内只放稳定声纹，临时情绪和通道滤波一律放到括号外 | Keep transient emotions/filters outside speaker parentheses so baseline timbre stays stable | `防止角色后续常态台词也一直咆哮` |
| ❌ 保留分镜视觉词（8K、景深、特写、希区柯克变焦、冷色调） → ✅ 删视觉词留材质词；推拉镜头≠呼啸风声，慢镜头≠慢速念稿 | Strip visual camera terms (8K, bokeh, dolly zoom); camera motion does not equal wind sound | `防止模型给运镜乱配狂风声` |
| ❌ 未声明忽略画面花字与片尾字幕 → ✅ 视频含大字标题/字幕时显式加上“画面屏幕文字无需朗读” | Explicitly state 'do not read on-screen text/captions aloud' on titled videos | `防止旁白莫名念出招牌与字幕` |
| ❌ 连续写十句孤立“传来一声XX。传来一声XX。” → ✅ 用“说话期间伴随……”“句尾紧接着……”“同时……”建立时序交叠 | Use relational connectors (while speaking, right at line end, simultaneously) instead of isolated lists | `让动作拟音自然贴合对白时间线` |
| ❌ 配乐写 300 字剧情心理说明书或只写“好听的音乐” → ✅ 按 50~85 字写清“情绪风格 + 主伴奏乐器奏法 + BPM拍号 + 铺底避让” | Specify genre, lead/pad instruments, approximate BPM, and 'low volume under voice' | `防止配乐杂乱抢戏盖住人声` |
| ❌ 6 分钟长剧本每秒塞满对白不留缝隙 → ✅ 每分钟主动设计 8~10 秒纯环境与动作呼吸留白窗口 | Leave 8-10s of pure ambience/Foley breathing room per minute in 6-minute scripts | `防止长序列听觉疲劳与后半程糊词` |
| ❌ 分轨提示词写“提取画面左边穿蓝衣的人 / 去掉背景杂音” → ✅ 改写正向听觉描述“清亮年轻女声的全部说话对白” | Use positive audible voice/instrument descriptions for stem separation, never visual clothing | `减少多轨串音残留` |
