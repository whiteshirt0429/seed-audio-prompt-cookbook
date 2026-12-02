[← 返回关键词总览](./README.md) · [返回仓库首页](../../README.md)

# 04 · 环境音（Ambience & Space） 关键词库（共 65 组）

<!-- 由 data/ 自动生成，请勿手改；修改 data/lexicon/*.yaml 或 data/presets.yaml 后运行 python3 scripts/build.py -->

## 1. 怎么放、选几个、先后顺序

- **放哪儿**：放在整条 Prompt 开篇第一句先确立空间声场，仅在推门切景或时空转换时补一句 `环境转向……`。
- **选几个**：每次空间定义选 **2 ~ 3 个词**（25~55 字）：`1 个具体建筑/户外空间` + `1 个混响远近特征` + `1 个持续底声`。
- **排列顺序**：`1. 具体物理空间` → `2. 混响干湿/贴耳度` → `3. 持续自然/城市底噪` → `4. 持续范围（持续到结束）`

## 2. 即拷即用组合配方包（Preset Combos）

| 配方名称 | 适用场景 | 中文直接复制配方 | English Equivalent |
| :--- | :--- | :--- | :--- |
| **纯净播客录音棚干声** | 播客对谈 / 精品有声书 / 课程口播 | `安静专业的室内录音棚，声场干净贴耳，极低电平录音室底噪，无明显空间混响，持续到结束。` | `Quiet treated recording studio, dry close-mic soundstage with an ultra-low noise floor and no room reverb throughout.` |
| **雨夜木质书房贴耳密谈** | 悬疑夜话 / 侦探事务所 / 温情回忆 | `深夜狭窄的木质书房内，室内人声干涩贴耳，窗外持续传来淅淅沥沥的雨打玻璃声与极远处隐约闷雷，持续到结束。` | `Inside a small wooden study at night, dry intimate interior acoustics with steady rain pattering against window glass and distant thunder throughout.` |
| **空旷水泥地下车库冷回声** | 警匪交易 / 追逃对峙 | `空旷阴冷的水泥地下车库内，说话与动作均带有明显的硬质墙面反射长回声，伴随微弱通风管道低频嗡鸣。` | `Cavernous concrete underground parking garage, distinct cold reflective reverb on voices and footsteps with a faint ventilation hum.` |
| **夏日市井老巷蝉鸣烟火气** | 生活喜剧 / 青春校园 / 方言短剧 | `室外午后老街巷弄，持续响亮的夏日树荫蝉鸣底噪，夹杂远处街道隐约车流与市井人声，持续到结束。` | `Outdoor summer afternoon alleyway, steady cicada chorus overhead with faint distant street traffic and neighborhood chatter throughout.` |
| **近地轨道科幻金属控制舱** | 硬核科幻广播剧 / 机甲舰桥 | `密闭金属控制舱内部，人声带轻微金属舱壁短共鸣，背景贯穿低沉平稳的生命维持系统嗡鸣与微弱电子遥测脉冲声。` | `Enclosed metallic spacecraft control cabin, tight metallic room reflection with steady low life-support hum and faint telemetry pulses.` |
| **热闹江湖客栈酒馆底声** | 古装武侠群戏 / 饭局交锋 | `热闹喧嚣的木结构酒馆大堂内，背景持续铺垫邻桌食客嘈杂低语声、碗碟酒杯轻碰声与伙计远处招呼声，压在主角对话下方。` | `Bustling wooden tavern hall, continuous background bed of crowd murmur, clinking bowls and cups kept low beneath the main dialogue.` |

## 3. 分层原子关键词表

> 推荐度标识：`🔥 高频核心` 表示实测听感最鲜明、最稳妥的基础词；`✨ 常用推荐` 表示通用进阶修饰词；`🎯 场景特化` 表示特定题材/语种/后期词。

### 声学空间、环境声景与通道滤波（Acoustic Space, Ambience Beds & Channel Filters）

> **写作要点**：模型对具体物理空间和传输介质十分敏感：写明“木质小房间贴耳干声”或“空旷地下车库长回声”即可自然改变人声反射，无需填写混音台湿声参数。若需纯净口播，显式写明“极低电平录音室底噪，声场干净通透”。

#### 室内物理空间与混响声场 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `安静室内，声场干净贴耳，无明显混响` | `quiet treated studio, dry close-mic sound` | 播客、有声书、商业口播首选 |
| `极低电平录音室底噪，声场干净通透` | `ultra-low studio noise floor, clean transparent soundstage` | 抑制多余环境杂音，保持人声干净 |
| `狭窄木质房间，声音干涩紧凑` | `small wooden room, tight dry acoustics` | 密谈、卧室内景 |
| `温馨客厅/书房，柔和短混响与挂钟滴答底声` | `cozy living room / study with soft short reverb` | 家庭日常、深夜阅读 |
| `瓷砖浴室/洗手间，高频反射明亮的湿混响` | `tiled bathroom with bright reflective slapback reverb` | 洗漱独白、镜前戏 |
| `空旷水泥地下车库，绵长冰冷的反射回声` | `concrete underground garage with long cold echo` | 追逐、交易对峙 |
| `狭长楼道/楼梯间，脚步与说话带空洞回响` | `narrow stairwell with hollow echoing reflections` | 悬疑上下楼、邻里争执 |
| `密闭金属电梯轿厢，声场收紧伴随低频运行嗡鸣` | `enclosed metal elevator cab with tight acoustics and hum` | 职场偶遇、密闭惊悚 |
| `冷冽审讯室/病房，硬质墙面冷硬短混响` | `stark interrogation room / ward with hard reflections` | 刑侦审讯、医疗剧 |
| `高挑教堂/古老石廊，庄严悠长的穹顶大混响` | `high stone cathedral / corridor with long solemn decay` | 史诗对峙、古典婚礼 |
| `幽深山洞/地下墓穴，阴冷潮湿的多重回声与水滴余响` | `damp cavern / tomb with deep echoing reflections` | 探险、奇幻地牢 |
| `大型体育馆/演播大厅，开阔场馆混响与观众席底噪` | `indoor arena / auditorium with wide hall reverb` | 发布会、赛事、演唱会 |
| `开放式现代办公室，空调低鸣与零星键盘鼠标底声` | `open-plan office with HVAC hum and distant typing` | 都市职场短剧 |
| `热闹餐馆/江湖酒馆，碗碟碰撞与邻桌鼎沸人声` | `bustling restaurant / tavern with clatter and chatter` | 饭局交锋、武侠客栈 |
| `幽闭钢铁船舱/潜艇内部，低频结构共鸣与管道底噪` | `cramped steel hull / submarine with low resonant hum` | 深海科幻、灾难救援 |
| `空旷仓库/废弃厂房，高挑铁皮屋顶混响` | `cavernous warehouse with metallic roof reflections` | 动作决战、绑架谈判 |
| `密闭飞机机舱/高铁车厢，持续低频引擎与气流底噪` | `pressurized cabin with steady low turbine / rail hum` | 旅途对话、航空盲降 |
| `行驶中的轿车车内，贴耳干声伴随柔和胎噪与雨刷声` | `inside a moving car with muffled road noise and wipers` | 双人车内夜谈 |
| `地铁站厅转入封闭车厢，混响由空旷收紧为机械轰鸣` | `subway concourse cutting into enclosed train car rumble` | 通勤转场空间对比 |
| `环境从室内转向开阔室外，风声与环境底声变大` | `ambience shifts from indoors to open outdoors` | 推门出屋、镜头切外景 |

#### 自然气候与城市持续环境底声 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `轻微的空气底噪，持续到结束` | `subtle air room tone throughout` | 自然室内对话的通用轻底声 |
| `淅淅沥沥的雨打玻璃窗声` | `gentle rain pattering against window glass` | 室内夜谈、温情回忆 |
| `窗外倾盆暴雨、铁皮屋檐砸雨声与远处沉闷雷声` | `heavy downpour on tin roof with distant rolling thunder` | 雨夜悬疑高潮 |
| `凛冽暴风雪呼啸声与风卷雪粒拍打声` | `howling blizzard wind and sleet hitting surfaces` | 极地求生、冬日孤寂 |
| `室外微风穿过树叶的沙沙声与清脆鸟鸣声` | `gentle breeze through leaves and crisp birdsong` | 清晨公园、山林 |
| `空旷山谷山风声与远处乌鸦/老鹰长鸣回响` | `mountain valley wind and distant crow / eagle calls` | 古装荒野、边塞肃杀 |
| `夏日午后持续的蝉鸣底噪与树荫微风声` | `summer afternoon cicadas and warm breeze` | 青春校园、市井巷弄 |
| `静谧夏夜草丛蟋蟀虫鸣声与远处蛙鸣` | `quiet night crickets and distant frogs` | 乡村夜谈、露营庭院 |
| `咖啡馆/集市嘈杂的人群交谈声与餐具轻碰声` | `café / market crowd murmur and clinking dishes` | 生活对手戏背景 |
| `海浪拍打船舷礁石声与海鸥远鸣声` | `ocean waves slapping hull and distant seagulls` | 海岛度假、渔船冒险 |
| `篝火/壁炉木柴劈啪燃烧声` | `crackling campfire / fireplace logs` | 夜谈、温暖木屋 |
| `潺潺山涧溪流声与鹅卵石水花声` | `babbling brook over pebbles` | 古风山林、冥想疗愈 |
| `湍急江河奔涌声 / 磅礴瀑布轰鸣声` | `rushing river current / roaring waterfall` | 悬崖对决、自然奇观 |
| `繁华都市车流穿梭声与零星汽车鸣笛声` | `city street traffic flow and occasional car horns` | 现代街头外景 |
| `潮湿后巷滴水声与远处隐约警笛声` | `wet alley water drips and faint distant police siren` | 黑色犯罪电影经典底声 |
| `候机楼/火车站广播回声与拉杆箱滚轮滑行声` | `terminal PA echoes and rolling suitcase wheels` | 离别重逢场景 |
| `医院走廊监护仪规律滴答声与急促脚步声` | `hospital ICU monitor beeps and hurried footsteps` | 急救室外等待 |
| `校园操场远处欢呼哨声与上下课铃声` | `schoolyard distant cheering, whistle and bell` | 青春校园题材 |
| `工厂车间/锻造炉低沉机器轰鸣与蒸汽喷吐声` | `industrial workshop machinery hum and steam hisses` | 工业年代剧、铁匠铺 |
| `科研站服务器机柜低鸣与微弱电子遥测脉冲声` | `server rack cooling hum and subtle telemetry pulses` | 硬核科幻、控制中心 |
| `港口码头低沉轮船汽笛声与铁链晃动声` | `harbor foghorn and clanking mooring chains` | 走私悬疑、远航码头 |
| `古战场远处低沉战鼓、猎猎旌旗风声与战马嘶鸣` | `distant war drums, snapping banners and horse whinnies` | 历史战争、古装权谋 |
| `深夜老宅木梁轻微嘎吱声与老挂钟慢速滴答声` | `old wooden beam creaks and slow pendulum clock ticks` | 中式悬疑、寂静深夜 |
| `森林火场烈焰呼啸声与燃烧木梁断裂声` | `roaring fire and snapping burning beams` | 火场救援高潮 |
| `水下憋闷低通滤波水流声与气泡上浮咕噜声` | `submerged underwater low-pass rumble and rising bubbles` | 落水救援、主观水下听觉 |
| `耳鸣高频尖锐长音后环境声瞬间抽空静音` | `sharp tinnitus ring as ambient sound drops to dead silence` | 爆炸冲击或震惊主观声场 |

#### 传输通道、隔挡与立体声运动滤波 `🎯 场景特化`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `透过电话听筒传来，带窄带电子微失真` | `heard through a phone receiver with slight bandpass distortion` | 电话对谈、报警通话 |
| `手机免提外放声，带轻微扬声器单薄共鸣` | `smartphone speakerphone playback on table` | 桌上免提公放对话 |
| `无线电对讲机传声，伴随轻微电流杂音与按键音` | `over walkie-talkie radio with faint static and squelch` | 塔台调度、战术救援 |
| `受损通讯频道断断续续的信号碎裂与白噪干扰` | `breaking radio transmission with static bursts` | 失联求救信号、太空断联 |
| `老式收音机/黑胶唱机温暖沙沙底噪与窄频滤波` | `vintage AM radio / vinyl crackle warm filter` | 年代怀旧、店内背景声源 |
| `隔着厚重房门传来的画外闷响，带有明显隔挡感` | `muffled off-screen voice through a closed wooden door` | 门外敲门对峙 |
| `隔着玻璃窗/车窗传来的微弱闷声` | `muted voice heard through closed window glass` | 窗外呼喊、探监隔窗 |
| `隔壁房间穿墙传来的模糊争吵闷响` | `muffled argument bleeding through an adjacent wall` | 悬疑偷听、老旧公寓 |
| `老旧广播大喇叭/电视扬声器外放声，带空间回响` | `echoing PA loudspeaker / TV speaker playback` | 社区广播、商场通知 |
| `宇航服头盔/防毒面具内部沉闷呼吸共鸣` | `muffled resonance inside space helmet / mask` | 太空行走、生化险境主观音 |
| `水下闷响骤然破水而出转为清晰开阔空气声` | `muffled underwater sound snapping into crisp open air` | 入水出水声场切换 |
| `极近景双耳贴耳（ASMR近讲效应），气声触感清晰` | `ultra-close binaural proximity-effect whisper` | 微距香氛广告、悬疑贴耳 |
| `位于声场居中前置，清晰突出不带场景混响` | `centered dry upfront in the mix without room reverb` | 画外旁白标准声像 |
| `位于声场左前方 / 右后方，呈现立体声方位感` | `positioned front-left / rear-right in stereo field` | 多角色空间站位区分 |
| `由远及近快步走来 / 声音随距离拉远逐渐减弱` | `approaching briskly from afar / fading with distance` | 人物进出场动态距离 |
| `从左耳向右侧高速呼啸掠过（立体声横移）` | `whooshing swiftly from left to right across stereo field` | 赛车掠过、箭矢破空 |
| `走廊尽头远处传来的空旷呼喊回声` | `distant call echoing from far down a corridor` | 迷宫寻人、医院呼救 |
| `脑海回忆闪回柔化混响（尾音带朦胧回声）` | `flashback memory voice with soft dreamy reverb tail` | 往事台词闪回 |
| `贴近麦克风干声录制，保留细腻唇齿与呼吸细节` | `close-miked studio voice preserving subtle breath detail` | 精品有声剧与播客 |
