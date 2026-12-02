[← 返回关键词总览](./README.md) · [返回仓库首页](../../README.md)

# 01 · 人声（Voice & Speech） 关键词库（共 250 组）

<!-- 由 data/ 自动生成，请勿手改；修改 data/lexicon/*.yaml 或 data/presets.yaml 后运行 python3 scripts/build.py -->

## 1. 怎么放、选几个、先后顺序

- **放哪儿**：固定声线词放在角色首次出场圆括号 `（...）` 内；情绪、语速、呼吸与电话/隔门滤波放在括号外、冒号前。
- **选几个**：括号内选 **3 ~ 5 个词**（18~30 字）；括号外每句选 **1 ~ 3 个动作/语气词**（6~22 字）。切忌堆砌超过 6 个形容词引发提示词疲劳。
- **排列顺序**：`1. 年龄性别` → `2. 音区厚薄` → `3. 颗粒/鼻音/气声` → `4. 稳定气质` → `5. 口音或 @音频X`

## 2. 即拷即用组合配方包（Preset Combos）

| 配方名称 | 适用场景 | 中文直接复制配方 | English Equivalent |
| :--- | :--- | :--- | :--- |
| **深夜电台松弛女主播** | 文化播客 / 情感夜话 / 品牌故事旁白 | `青年女性，嗓音温润柔和，轻微气泡音，富有磁性，知性松弛` | `young adult female, warm velvety voice, subtle vocal fry, magnetic and poised` |
| **硬汉刑警 / 沧桑侦探** | 悬疑犯罪短剧 / 黑色电影独白 | `中年男性，嗓音低沉粗粝，略带烟嗓沙哑，气质沉稳有压迫感` | `middle-aged male, deep gravelly baritone, smoky rasp, composed and commanding` |
| **清冷古风女剑客** | 武侠仙侠 / 古装权谋对手戏 | `青年女性，声线清亮偏冷，吐字干脆利落，气质疏离克制` | `young adult female, clear cool timbre, crisp delivery, stoic and detached` |
| **少年感热血男主** | 漫剧二次元 / 奇幻冒险 / 校园剧 | `少年男性，声线明亮清脆，轻微鼻音，阳光有活力` | `teenage boy, bright crisp voice, slight nasal resonance, energetic and earnest` |
| **川渝爽利闺蜜** | 方言生活喜剧 / 市井日常短剧 | `青年女性，声线爽利响亮，略带鼻音，活泼跳脱，四川话口音` | `young adult female, brisk lively voice, slight nasal tone, Sichuan dialect` |
| **慈祥讲古长者** | 历史纪录片 / 童话绘本 / 家族回忆 | `老年男性，嗓音醇厚低沉，略微苍老沙哑，温和慈祥` | `elderly male, rich low voice, slightly weathered rasp, warm and kindly` |
| **阴冷幕后反派大佬** | 商战摊牌 / 密室审讯对峙 | `中老年男性，音调偏低，声线平滑阴冷，慢条斯理自带威压感` | `older male, low register, icy smooth timbre, unhurried and menacing` |
| **无感情科幻 AI 终端** | 太空舱告警 / 赛博客服 / 系统宣判 | `青年女性，中高音区，声线平滑机械无起伏，标准普通话` | `young adult female, mid-high register, flat synthetic robotic tone, even pacing` |

## 3. 分层原子关键词表

> 推荐度标识：`🔥 高频核心` 表示实测听感最鲜明、最稳妥的基础词；`✨ 常用推荐` 表示通用进阶修饰词；`🎯 场景特化` 表示特定题材/语种/后期词。

### 说话人固有声线与角色画像（Speaker Stable Vocal Profile）

> **写作要点**：角色括号内建议挑选 3~5 个具体的物理声线词（如“嗓音低沉”“轻微鼻音”“轻微沙哑”“富有磁性”），替代“声音好听”等笼统形容词，真人辨识度会显著提升。

#### 年龄段与性别基底 `🔥 高频核心`
*决定基频区间与共振峰的基础锚点。*

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `青年男性` | `young adult male (20s)` | 20-30岁男主、播客主持、青年角色 |
| `青年女性` | `young adult female (20s)` | 20-30岁女主、广告旁白、年轻主播 |
| `中年男性` | `middle-aged male (35-50)` | 成熟稳重男声、主管、刑警或父亲角色 |
| `中年女性` | `middle-aged female (35-50)` | 知性/母亲/职场高管女声 |
| `中青年男性` | `late-20s to 30s male` | 兼顾青年朝气与轻熟感 |
| `中青年女性` | `late-20s to 30s female` | 都市轻熟女声、主播、白领 |
| `中老年男性` | `late-50s older male` | 资深学者、老领导、父亲角色 |
| `中老年女性` | `late-50s older female` | 威严长辈、传统家庭母亲 |
| `老年男性` | `elderly male (65+)` | 苍老长者、历史回忆旁白 |
| `老年女性` | `elderly female (65+)` | 慈祥老妇或苍老威严声线 |
| `少年男性` | `teenage boy (13-18)` | 变声期后清亮单薄少年感 |
| `少女 / 少年女性` | `teenage girl (13-18)` | 清脆活泼青春期女声 |
| `小男孩` | `young boy (6-11)` | 清澈稚嫩男童声 |
| `小女孩` | `little girl (6-11)` | 甜美纯真女童声 |
| `幼童 / 奶声童音` | `toddler / babyish child voice` | 3-5岁软糯奶音、绘本角色 |
| `性别中性声线` | `androgynous neutral voice` | 少年反串、AI灵体或机甲系统 |

#### 音域声部与厚薄明暗 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `嗓音低沉` | `deep low-pitched voice` | 悬疑、纪录片旁白、沉稳角色常用 |
| `嗓音偏低 / 音调偏低` | `slightly low register` | 自然偏低不夸张 |
| `音调偏高 / 嗓音偏高` | `slightly high register` | 外向急切或喜剧人物 |
| `嗓音浑厚` | `rich full-bodied voice` | 胸腔共鸣饱满、纪录片旁白 |
| `嗓音醇厚` | `mellow resonant voice` | 高端商业广告、年代剧旁白 |
| `声线清亮 / 嗓音清亮` | `clear ringing voice` | 穿透力强、古风少侠/女主 |
| `嗓音明亮 / 声线明亮` | `bright vibrant voice` | 商业TVC、开朗主持 |
| `嗓音柔和 / 声线柔和` | `soft gentle timbre` | 治愈播客、情感对手戏 |
| `嗓音温润` | `warm jade-like timbre` | 儒雅公子、知性讲述者 |
| `清脆通透` | `crisp transparent timbre` | 高频干净无闷感、少女或童声 |
| `嗓音偏粗 / 声线偏粗` | `thick broad vocal cords` | 壮汉、豪爽北方角色 |
| `嗓音偏细 / 声线偏细` | `slender thin voice` | 内向敏感或年轻纤细感 |
| `声线尖细 / 尖锐` | `shrill high-pitched voice` | 夸张反派、卡通妖精或惊恐角色 |
| `声线单薄` | `light thin projection` | 虚弱病患、怯懦少年 |
| `胸腔共鸣明显` | `strong chest resonance` | 近麦磁性男低音、深夜电台 |
| `头腔共鸣明亮` | `bright head-voice resonance` | 美声唱段、礼仪播报 |
| `男低音 / 深沉低音炮` | `deep bass-baritone` | 预告片史诗旁白、冷酷统帅 |
| `清亮女高音 / 假声哼鸣` | `lyrical soprano / falsetto` | 歌剧垫乐、奇幻吟唱 |

#### 颗粒质感与声带特征 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `轻微沙哑 / 略带沙哑` | `slightly husky / lightly raspy` | 真人生活感与故事感首选 |
| `沙哑 / 嗓音嘶哑` | `raspy / hoarse voice` | 沧桑硬汉、哭喊过后或老者 |
| `轻微鼻音 / 有鼻音` | `slight nasal resonance` | 极高辨识度真人特征、亲昵或憨厚 |
| `鼻音较重` | `pronounced nasal tone` | 感冒状态、闷声抱怨或喜剧角色 |
| `有磁性 / 富有磁性` | `magnetic captivating timbre` | 电台主理人、成熟男女主 |
| `轻微气泡音` | `subtle vocal fry` | 近麦松弛感、深夜播客、耳语质感 |
| `烟嗓质感` | `smoky textured vocal` | 独立摇滚/爵士演唱、故事感女中音 |
| `颗粒感明显` | `distinct vocal grain` | 胶片电影人物、粗粝真实感 |
| `粗粝 / 粗犷豪放` | `gravelly rugged voice` | 江湖武侠、战场老兵 |
| `带气声 / 气音明显` | `breathy airy vocal` | 悬疑耳语、柔美民谣演唱或虚弱伤员 |
| `丝绒般顺滑` | `velvety smooth timbre` | 奢侈品/香水商业广告 |
| `干涩紧绷` | `dry taut voice` | 极度缺水、焦虑受审或心理压迫 |
| `苍老虚弱 / 声线发飘` | `frail wavering aged voice` | 重病长者、临终嘱托 |
| `甜美清脆 / 软糯` | `sweet crisp / soft plush tone` | 恋爱轻喜剧、萌系虚拟IP |
| `稚嫩奶气` | `innocent childlike timbre` | 儿童科普、动画幼崽配音 |
| `空灵缥缈` | `ethereal airy voice` | 奇幻神明、梦境画外音、美声吟唱 |
| `金属质感冷硬` | `cold metallic edge` | 铁血机甲、冷酷杀手 |
| `圆润饱满` | `rounded warm projection` | 纪录片解说、温和长辈 |
| `平滑机械 / 吐字均匀无起伏` | `flat synthetic robotic tone` | AI 客服、飞船终端、电梯播报 |
| `电子合成重音` | `vocoder / cybernetic vocal texture` | 赛博朋克义体人、机械守卫 |
| `戏腔韵白质感` | `traditional opera rhythmic cadence` | 国风戏曲念白、古装梨园角色 |
| `洪亮浑厚 / 穿透力强` | `booming resonant projection` | 广场演讲、将领号令 |

#### 声音气质与稳定人设 `✨ 常用推荐`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `沉稳 / 气质沉稳` | `calm composed demeanor` | 严肃叙事、理性对谈首选气质 |
| `成熟稳重` | `mature grounded` | 职场主管、长辈、严肃叙事 |
| `温和 / 气质温和` | `gentle mild-mannered` | 访谈主理人、心理咨询 |
| `亲和自然` | `warm approachable` | 生活Vlog、客服引导 |
| `知性优雅` | `intellectual poised` | 文化播客、商业讲师 |
| `职业干练 / 利落` | `crisp professional briskness` | 律政剧、新闻连线、特工汇报 |
| `朴实 / 憨厚` | `earnest down-to-earth` | 市井生活剧、年代剧角色 |
| `清冷 / 疏离` | `cool detached` | 高冷角色、悬疑旁白 |
| `温婉 / 娇柔` | `graceful tender` | 古风女主、情感对手戏 |
| `阳光有活力` | `sunny energetic` | 运动广告、校园少年 |
| `大大咧咧 / 豪爽` | `carefree boisterous` | 喜剧搭档、江湖朋友 |
| `慵懒松弛` | `laid-back languid` | 深夜电台、文艺短片 |
| `威严 / 自带压迫感` | `authoritative commanding` | 上位者、审讯官、史诗帝王 |
| `阴冷狡黠` | `icy cunning` | 幕后反派、悬疑对峙 |
| `儒雅书卷气` | `scholarly refined` | 古装文人、历史人文解说 |
| `圆滑世故 / 市侩` | `slick worldly-wise` | 掌柜、商贩、黑色幽默配角 |
| `怯懦拘谨` | `timid hesitant demeanor` | 职场新人、受惊证人 |
| `傲娇跳脱` | `sassy lively` | 漫剧二次元角色、轻喜剧女主 |
| `慈祥温暖` | `kindly warm-hearted` | 祖辈讲故事、公益短片 |
| `沧桑疲惫` | `world-weary weathered` | 黑色电影侦探、末日幸存者 |
| `俏皮灵动` | `playful sprightly` | 动画精灵、儿童节目主持 |
| `克制隐忍` | `stoic restrained` | 谍战潜伏、悲剧独白 |

#### 播讲与行业声线原型 `🎯 场景特化`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `纪录片解说旁白` | `documentary narrator` | 客观克制、空间留白感强 |
| `深夜情感电台主播` | `late-night radio host` | 近麦温暖、气声与停顿细腻 |
| `悬疑有声书演播者` | `thriller audiobook narrator` | 擅长压低声线制造悬念 |
| `新闻现场连线记者` | `live field reporter` | 语速紧凑、带环境紧迫感 |
| `体育赛事激情解说` | `energetic sports commentator` | 高音区爆发力与快速连珠炮 |
| `商业品牌TVC配音` | `luxury brand commercial VO` | 丝绒质感、从容笃定 |
| `绘本故事讲述人` | `children's storybook narrator` | 语调起伏鲜明、亲切生动 |
| `航空塔台/舰桥调度员` | `air-traffic / bridge controller` | 冷静简练、专业术语干脆 |
| `脱口秀/漫才搭档` | `stand-up comedy / podcast co-host` | 生活化接梗、停顿节奏感强 |
| `博物馆/文旅导览员` | `museum audio-guide narrator` | 温和舒缓、娓娓道来 |
| `法庭质证/审讯官` | `courtroom interrogator` | 咬字锋利、节奏步步紧逼 |
| `智能座舱/服务广播女声` | `public transit / smart-cabin PA voice` | 中性标准、清晰提示感 |

### 方言口音、30语种与音色克隆（Dialects, Accents, 30 Target Languages & Voice Cloning）

> **写作要点**：创作方言对白时，除在角色括号内写明地域口音外，引号内的台词文本也建议同步使用地道方言词汇与句尾语气词（如成都话“咯、嘛、噻”，东北话“咋整”），避免只标口音却写书面普通话。

#### 中文地域口音与方言 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `标准普通话 / 无明显口音` | `standard Mandarin` | 默认清晰基线 |
| `北方口音` | `Northern Mandarin accent` | 自然生活化北方儿化韵 |
| `京味口音 / 北京腔` | `Beijing accent` | 儿化音松弛、胡同生活剧与相声感 |
| `东北口音` | `Northeastern Mandarin accent` | 爽利幽默、重音鲜明，适合喜剧短剧 |
| `四川话 / 成都话口音` | `Sichuan / Chengdu dialect` | 配合“咋个、巴适、咯、噻”还原度高 |
| `重庆方言口音` | `Chongqing dialect` | 语速硬朗爽快、江湖气对手戏 |
| `台湾口音 / 台湾腔` | `Taiwanese Mandarin accent` | 尾音轻柔平缓、偶像剧与生活播客 |
| `广东普通话（广普） / 粤语` | `Cantonese-accented Mandarin / Cantonese` | 港风商战、茶餐厅市井戏 |
| `南方口音 / 江浙沪普通话` | `Southern / Wu-region Mandarin accent` | 平翘舌轻柔、细腻生活感 |
| `上海弄堂口音` | `Shanghainese-inflected accent` | 海派年代剧、精致都市小品 |
| `闽南口音 / 福建普通话` | `Hokkien / Minnan-accented Mandarin` | 沿海市井与家庭轻喜剧 |
| `陕西口音 / 西北口音` | `Shaanxi / Northwestern accent` | 厚重粗犷、黄土年代剧与武侠客栈 |
| `山东口音` | `Shandong Mandarin accent` | 敦厚朴实、年代正剧 |
| `湖南口音（塑普）` | `Hunan-accented Mandarin` | 鲜活市井烟火气、娱乐综艺感 |
| `河南口音` | `Henan Central Plains accent` | 乡土生活剧、幽默小人物 |
| `天津卫口音` | `Tianjin accent` | 自带包袱节奏感、市井调侃 |

#### 英语与海外地区口音 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `标准美式口音` | `General American English accent` | 海外商业广告、科技播客主力 |
| `英式标准口音（RP）` | `British Received Pronunciation` | 古典悬疑、奇幻贵族、冷面幽默 |
| `伦敦市井口音` | `London / Cockney-inflected British accent` | 街头犯罪片、硬汉帮派戏 |
| `苏格兰口音` | `Scottish English accent` | 渔村长者、奇幻老船长（辨识度极高） |
| `爱尔兰口音` | `Irish English accent` | 叙事民谣感、温情酒馆故事 |
| `美式南方口音` | `Southern US drawl` | 乡村公路片、牛仔西部风 |
| `纽约街头口音` | `New York urban accent` | 快节奏律政、警匪侦探剧 |
| `澳大利亚口音` | `Australian English accent` | 户外旅行Vlog、轻松对话 |
| `印度英语口音` | `Indian English accent` | 跨国科技职场、孟买街头场景 |
| `墨西哥西班牙语口音` | `Mexican Spanish (es-MX)` | 拉美短剧出海主力口音 |
| `欧洲西班牙语口音` | `Castilian Spanish (es-ES)` | 西班牙本土译制 |
| `巴西葡萄牙语口音` | `Brazilian Portuguese (pt-BR)` | 南美短剧出海高频语种 |

#### 多模态参考音色锁定语法 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `@音频1 ~ @音频6（即梦/剪映端）` | `@Audio1 .. @Audio6` | 在角色括号内直接绑定第 1~6 段参考音频 |
| `voiced by reference clip 1..6（API端）` | `keep voice and accent exactly as in clip N` | API 按 reference_audios 数组顺序一对一绑定 |
| `严格保持参考音频声纹，仅调整当句情绪` | `preserve reference timbre strictly while adapting emotion` | 防止跨集声线漂移 |
| `基于参考音频1，音色略微年轻化` | `based on reference clip 1 with slightly younger brightness` | 角色青年/老年时期微调 |
| `禁止两个角色共用同一把声音` | `strictly distinct timbre per speaker, no voice sharing` | 双人克隆防串音加固指令 |
| `参考图片设定场景声学氛围` | `score the scene shown in reference_image` | 原画/分镜图生声景（不可与参考音频同传） |

#### 视频翻配 30 种目标语种代码逐一对照 `🎯 场景特化`
*源视频语音目前限中文（zh）或英文（en）；输出覆盖以下全部 30 个语种代码。*

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `中文（普通话）` | `zh — Chinese` | 双向源语言与目标语言 |
| `英语` | `en — English` | 双向源语言与北美/全球出海主力 |
| `日语` | `ja — Japanese` | 日本漫剧与品牌广告译制 |
| `韩语` | `ko — Korean` | 韩国高情感张力短剧翻配 |
| `西班牙语（墨西哥/拉美）` | `es-MX — Mexican Spanish` | 拉美及北美西语区短剧大盘 |
| `西班牙语（西班牙）` | `es-ES — European Spanish` | 欧洲西语市场译制 |
| `葡萄牙语（巴西）` | `pt-BR — Brazilian Portuguese` | 南美第一大出海市场 |
| `葡萄牙语（葡萄牙）` | `pt-PT — European Portuguese` | 欧洲葡语区本地化 |
| `德语` | `de — German` | 德奥瑞高客单价电商与科普出海 |
| `法语` | `fr — French` | 法国、加拿大魁北克及法语非洲市场 |
| `意大利语` | `it — Italian` | 欧洲时尚与剧情短片本地化 |
| `俄语` | `ru — Russian` | 俄语区短剧与游戏宣发 |
| `阿拉伯语` | `ar — Arabic` | 中东高ARPU短剧与电商出海 |
| `泰语` | `th — Thai` | 东南亚短剧核心爆发市场 |
| `印尼语` | `id — Indonesian` | 东南亚最大人口市场本地化 |
| `越南语` | `vi — Vietnamese` | 越南短剧与带货视频翻配 |
| `马来语` | `ms — Malay` | 马来西亚与文莱本地化 |
| `菲律宾语（他加禄语）` | `fil — Filipino` | 菲律宾短剧与社媒视频译制 |
| `印地语` | `hi — Hindi` | 印度大众市场本地化 |
| `土耳其语` | `tr — Turkish` | 土耳其影视短剧高频语种 |
| `荷兰语` | `nl — Dutch` | 荷比卢市场译制 |
| `波兰语` | `pl — Polish` | 中东欧核心市场 |
| `瑞典语` | `sv — Swedish` | 北欧市场本地化 |
| `丹麦语` | `da — Danish` | 北欧丹麦市场 |
| `挪威语` | `no — Norwegian` | 北欧挪威市场 |
| `芬兰语` | `fi — Finnish` | 北欧芬兰市场 |
| `捷克语` | `cs — Czech` | 中欧捷克市场 |
| `匈牙利语` | `hu — Hungarian` | 中欧匈牙利市场 |
| `希腊语` | `el — Greek` | 南欧希腊市场 |
| `罗马尼亚语` | `ro — Romanian` | 东欧罗马尼亚市场 |

### 当句演绎、情绪光谱与副语言（Line-by-Line Emotion, Pacing & Paralinguistics）

> **写作要点**：把“愤怒、哭腔、语速加快”等单句状态写在括号外，能让角色在同一场戏里自然切换情绪；搭配“先轻叹一口气”“句中停顿半秒”“二人声音略有重叠”可显著增强对手戏真实感。

#### 发声与引出动词（切换发声机制） `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `说道 / 回应道 / 继续说道` | `says / replies / continues` | 自然对话基础引出词 |
| `解释道 / 补充道` | `explains / adds calmly` | 说明原委、交代规则 |
| `问道 / 追问道 / 反问道` | `asks / presses / retorts` | 自动带起疑问语调与句尾上扬 |
| `质问道 / 逼问道` | `demands / confronts sharply` | 审讯、抓包、激烈争执 |
| `平稳地讲述道 / 缓缓叙述道` | `narrates steadily / recounts slowly` | 纪录片、有声书与回忆旁白 |
| `轻声说道 / 低声自语道` | `speaks softly / mutters to oneself` | 深夜独处、暗自盘算 |
| `压低声音耳语道 / 贴耳气声说道` | `whispers close to mic` | 潜行密谋、ASMR贴耳秘密 |
| `大声喊道 / 高声呼喊道` | `calls out / shouts loudly` | 远距离叫人、紧急预警 |
| `咆哮道 / 歇斯底里地哭喊道` | `roars / screams hysterically` | 崩溃高潮、绝望控诉 |
| `附和道 / 抢话接道` | `chimes in / jumps in quickly` | 熟人播客对谈、多人抢白 |
| `小声嘟囔道 / 抱怨道` | `grumbles / mutters under breath` | 委屈不满、喜剧小声吐槽 |
| `哀求道 / 恳求道` | `pleads / begs softly` | 求饶、挽留对手戏 |
| `冷笑着嘲讽道 / 调侃道` | `sneers / teases playfully` | 反派压迫或好友互损 |
| `命令道 / 厉声喝道` | `commands / barks an order` | 战场指挥、持枪威慑 |
| `播报道 / 宣读道` | `announces / reads aloud formally` | 新闻、系统通知、法庭宣判 |
| `唱道` | `sings on the beat` | 触发旋律演唱模式（广告 Jingle / 歌曲唱段） |
| `轻声哼唱道 / 吟唱道` | `hums / chants melodically` | 摇篮曲、神秘祭祀、片尾吟唱 |
| `内心独白道` | `speaks in inner monologue` | 触发贴耳混响独白听感 |

#### 细粒度当句情绪光谱 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `语气平静 / 平和克制` | `calm and composed` | 日常叙述、暴风雨前的克制 |
| `语气严肃 / 凝重沉稳` | `serious and grave` | 危机通报、正式谈判 |
| `语气关切 / 担忧焦急` | `concerned and anxious` | 亲友询问伤势、紧急提醒 |
| `语气温柔 / 轻柔宠溺` | `gentle and affectionate` | 伴侣夜谈、哄劝孩童 |
| `语气坚定 / 斩钉截铁` | `firm and resolute` | 誓言、拒绝妥协 |
| `语气无奈 / 苦涩认命` | `resigned and wry` | 职场叹息、妥协退让 |
| `疲惫不堪 / 虚弱无力` | `exhausted and weak` | 重伤、熬夜加班、长途跋涉后 |
| `麻木冰冷 / 公事公办` | `numb detached bureaucratic tone` | 科幻系统、冷漠柜员 |
| `愤怒压抑 / 咬牙切齿` | `simmering suppressed rage` | 低音量高张力狠话 |
| `暴怒失控 / 怒不可遏` | `furious explosive anger` | 拍桌翻脸、正面冲突 |
| `紧张紧绷 / 惊慌失措` | `tense and panicked` | 被追捕、拆弹倒计时 |
| `极度恐惧 / 声音发颤` | `terrified and trembling` | 惊悚险境、绝境求生 |
| `委屈哽咽 / 强忍泪意` | `wronged and holding back tears` | 受冤屈、离别强撑 |
| `悲怆心碎 / 泣不成声` | `heartbroken and sobbing` | 悲剧高潮、痛失亲友 |
| `愧疚自责 / 低声忏悔` | `remorseful and apologetic` | 认错道歉对手戏 |
| `惊讶错愕 / 难以置信` | `shocked and incredulous` | 听到天价数字或惊天反转 |
| `疑惑不解 / 充满好奇` | `puzzled and curious` | 悬疑发现线索、儿童发问 |
| `警惕试探 / 半信半疑` | `wary and probing` | 谍战接头、卧底试探 |
| `嘲讽轻蔑 / 阴阳怪气` | `sarcastic and dismissive` | 反派羞辱、爽剧打脸 |
| `戏谑调侃 / 似笑非笑` | `playful teasing` | 暗恋拉扯、老友重逢 |
| `傲慢自得 / 胜券在握` | `smug and condescending` | 幕后Boss摊牌时刻 |
| `讨好赔笑 / 小心翼翼` | `ingratiating and cautious` | 小人物求情、汇报坏消息 |
| `心虚闪躲 / 支支吾吾` | `guilty and evasive` | 撒谎被戳穿、结巴掩饰 |
| `兴奋雀跃 / 喜出望外` | `thrilled and jubilant` | 中奖、重逢、好消息公布 |
| `爽朗愉悦 / 带着明快笑意` | `cheerful with a warm smile` | 广告口播、聚会寒暄 |
| `撒娇嗔怪 / 软磨硬泡` | `coquettish and playfully complaining` | 恋爱日常、家庭喜剧 |
| `嫌弃吐槽 / 冷面幽默` | `exasperated deadpan snark` | 搞笑漫剧、损友播客 |
| `循循善诱 / 煽动蛊惑` | `persuasive and mesmerizing` | 演讲家、反乌托邦领袖 |
| `庄重肃穆 / 充满敬畏` | `solemn and reverent` | 史诗祭祀、历史纪念旁白 |
| `怅然怀念 / 追忆往事` | `nostalgic and wistful` | 老年回忆录、青春散场旁白 |
| `如释重负 / 长舒一口气` | `deeply relieved` | 危机解除、平安落地 |
| `尴尬局促 / 欲言又止` | `awkward and hesitant` | 表白被拒、社死现场 |
| `焦急催促 / 火急火燎` | `urgent and rushing` | 赶火车、救援抢险 |
| `冷酷决绝 / 毫无波澜` | `icy and unforgiving` | 决裂分手、下达指令 |
| `恍然大悟` | `sudden realization` | 侦探破案解谜瞬间 |
| `慵懒迷糊 / 刚睡醒口吻` | `groggy half-awake tone` | 凌晨接电话、清晨赖床戏 |

#### 语速、停顿与句内重音控制 `✨ 常用推荐`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `语速较快 / 语速急促` | `fast-talking / brisk pace` | 紧急汇报、快节奏口播 |
| `语速适中平稳` | `steady conversational pace` | 默认最稳妥的叙事语速 |
| `语速缓慢 / 不紧不慢` | `unhurried slow pace` | 悬念铺垫、长篇有声书 |
| `越说越快 / 情绪层层递进` | `accelerating pace with rising intensity` | 争吵升级、倒计时恐慌 |
| `越说越慢，声音渐弱` | `slowing down and trailing into a murmur` | 力气耗尽、心虚底气不足 |
| `一字一顿，重音清晰鲜明` | `deliberate word-by-word emphasis` | 严肃宣誓、关键台词强调 |
| `句首加重，尾音下沉收弱` | `strong attack, trailing off at the end` | 消除句末机械感 |
| `句尾语调上扬保持悬念` | `rising inflection at the end` | 反问、设问与未完待续 |
| `句末尾音略微拖长` | `slightly drawing out the final syllable` | 撒娇、犹豫或意味深长 |
| `句中停顿半秒后再开口` | `pausing half a beat mid-line before continuing` | 欲言又止、审慎措辞 |
| `断断续续 / 惊慌结巴` | `halting and stammering` | 极度害怕、严寒发抖或撒谎 |
| `音量压低贴近耳畔` | `hushed low projection close to mic` | 密室私语、夜间哄睡 |
| `音量突然拔高破音` | `sudden sharp spike in volume` | 惊恐尖叫转折 |
| `前半句咆哮，最后两字转为无助哭腔` | `yelling the start then breaking into a helpless whimper` | 高阶戏剧层次演绎 |
| `二人声音略有重叠` | `voices slightly overlapping` | 真实争吵或熟人抢话 |
| `话未说完被对方强行打断` | `cut off mid-sentence by the next speaker` | 激烈交锋、审讯压制 |
| `多人齐声高喊 / 异口同声` | `speaking / shouting in unison` | 口号、聚会干杯、童声齐答 |
| `含着食物模糊不清地应答` | `muffled reply with mouth full` | 吃播、餐桌生活烟火气 |

#### 呼吸气口与生理副语言 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `先轻叹一口气` | `lets out a soft sigh first` | 开口前自然铺垫 |
| `长长地吐出一口浊气` | `exhales a long weary breath` | 卸下重担、精疲力竭 |
| `说话期间伴有轻微吸气声` | `audible natural breaths between phrases` | 真人近麦感 |
| `倒吸一口凉气` | `gasps sharply` | 惊吓或突发转折 |
| `急促喘息 / 呼吸颤抖` | `heavy panting / shaky breathing` | 奔跑后、极度恐惧 |
| `屏住呼吸后猛然大口换气` | `holds breath then gasps for air` | 浮出水面、劫后余生 |
| `轻笑一声 / 扑哧笑出声` | `chuckles softly / bursts into a short laugh` | 播客对谈、松弛互动 |
| `爽朗大笑 / 哄堂笑声` | `hearty belly laugh` | 喜剧聚会、豪爽重逢 |
| `低沉冷笑 / 鼻腔轻哼（“哼”）` | `low cold chuckle / derisive snort` | 轻蔑反派、傲娇不屑 |
| `苦笑两声 / 自嘲轻笑` | `bitter wry laugh` | 无奈认输、悲剧反讽 |
| `破涕为笑` | `laughs through tears` | 误会解除、重逢拥抱 |
| `压抑的低声抽泣 / 呜咽声` | `muffled sobbing / whimpering` | 躲在角落哭泣、捂嘴哭 |
| `鼻酸吸鼻子声` | `soft sniffling sound` | 委屈强忍眼泪细节 |
| `轻“啧”一声 / 清了清嗓子` | `clicks tongue softly / clears throat` | 不耐烦或开口准备 |
| `干咳两声 / 剧烈呛咳` | `dry cough / harsh coughing fit` | 烟尘环境、病弱角色或尴尬掩饰 |
| `痛苦闷哼一声` | `lets out a muffled groan of pain` | 受伤摔倒、撞击吃痛 |
| `紧张吞咽口水声` | `audible nervous gulp` | 悬疑对峙、嘴馋特写 |
| `困倦打哈欠声` | `sleepy yawn` | 清晨起床、深夜值班 |
| `突然打喷嚏声` | `sudden sneeze` | 着凉喜剧桥段、灰尘反应 |
| `惊呼一声（“啊！”）` | `short startled exclamation` | 突发险情瞬态人声 |
| `疑惑鼻音（“嗯？” / “咦？”）` | `questioning nasal hum (Hmm?)` | 发现异常微表情配音 |
| `赞叹气音（“哇……”）` | `awed breathy murmur (Whoa...)` | 奇观推镜、开箱惊艳 |
| `嘘声示意安静（“嘘——”）` | `prolonged shushing sound (Shhh)` | 潜行躲避、悬疑噤声 |
| `咬牙发力低喝声` | `strained effort grunt` | 搬重物、拔剑挥砍发力 |
