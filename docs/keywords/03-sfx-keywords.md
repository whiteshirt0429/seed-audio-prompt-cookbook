[← 返回关键词总览](./README.md) · [返回仓库首页](../../README.md)

# 03 · 音效（SFX & Foley） 关键词库（共 93 组）

<!-- 由 data/ 自动生成，请勿手改；修改 data/lexicon/*.yaml 或 data/presets.yaml 后运行 python3 scripts/build.py -->

## 1. 怎么放、选几个、先后顺序

- **放哪儿**：紧贴在对应台词前后，或放在独立动作时间段 `[起点s:终点s]` 内。
- **选几个**：单次事件 **12 ~ 35 字**；同一时间窗只写 **1 ~ 2 个核心发声动作**，避免把五个不相干声响挤在 2 秒内。
- **排列顺序**：`1. 时序/交叠连接词` → `2. 接触双方物理材质` → `3. 动作机制与次数` → `4. 起音质地与离开收束`

## 2. 即拷即用组合配方包（Preset Combos）

| 配方名称 | 适用场景 | 中文直接复制配方 | English Equivalent |
| :--- | :--- | :--- | :--- |
| **冰饮商业广告微距三连** | 饮料 / 咖啡 / 啤酒硬广特写 | `先是冰镇易拉罐拉环啪一声清脆开启与嘶嘶气泡声，紧接着三颗冰块叮当落入玻璃杯壁，随后冷饮咕嘟倾倒进杯中，倒满瞬间立即收住。` | `First a crisp chilled can tab pop and fizz, immediately followed by ice cubes clinking into glass, then a rich liquid pour stopping cleanly.` |
| **悬疑走廊逼近与开门链** | 惊悚探案 / 密室潜入 | `走廊远处清脆的皮鞋脚步声由远及近停在门前，随后金属门锁咔哒转动一声，老旧木门发出悠长吱呀声缓慢推开。` | `Crisp leather footsteps approach down the corridor and stop, followed by a metallic latch click and an old wooden door creaking open slowly.` |
| **职场审阅甩合同与签字链** | 商战律政短剧 / 审讯室对手戏 | `句首伴随着厚纸质卷宗啪地摔在桌面声，说话期间夹杂纸页快速翻动摩挲声，句尾紧接着钢笔尖在纸面利落签字的沙沙声。` | `Starts with a thick folder slapping onto the desk, rapid page turning under speech, ending with crisp pen strokes signing paper.` |
| **武侠亮剑与交锋急停链** | 古装刀剑对决 / 动作动漫 | `先是一声清脆悠长的长剑出鞘金属龙吟声，随后密集响起凌厉的刀剑交击火花声与破空声，最后靴底在碎石地面急滑三尺停住。` | `A ringing metallic sword unsheathing, followed by rapid blade clashes and sharp air slashes, ending with boots skidding across gravel to a halt.` |
| **漫剧/短剧反转卡点转场链** | 快节奏爽剧 / 悬念黑场收尾 | `反向吸气爬升特效音（Riser）迅速推高，在台词最后一字落下瞬间接一记沉重低频重击（Boom），随后瞬间归于纯静留白。` | `A sharp rising tension whoosh peaking into a deep sub-bass boom impact right on the final syllable, dropping into dead silence.` |
| **办公室日常近景微动作链** | 现代都市对谈 / 双人播客互动 | `说话期间伴随着轻微衣物布料摩擦声与转椅轻响，句中停顿处传来陶瓷咖啡杯轻放木质桌面的咔哒声。` | `Accompanied by subtle clothing rustle and chair creak while speaking, with a ceramic mug set gently onto the wooden desk during a pause.` |

## 3. 分层原子关键词表

> 推荐度标识：`🔥 高频核心` 表示实测听感最鲜明、最稳妥的基础词；`✨ 常用推荐` 表示通用进阶修饰词；`🎯 场景特化` 表示特定题材/语种/后期词。

### 动作拟音、物理材质与时间连接词（Foley Materials, Action SFX & Relational Connectors）

> **写作要点**：避免孤立罗列多句“传来一声……”，用时间连接词（如“说话期间伴随着”“句尾紧接着”“同时”）把衣物摩擦、脚步材质、器物碰撞锚定在对白起止点上，声音层次会自然连贯许多。

#### 事件时序与重叠连接词 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `说话期间伴随着…… / 对话中夹杂着……` | `accompanied by ... while speaking` | 让微动作自然垫在台词下方不突兀 |
| `句首伴随着一声…… / 句首出现……` | `right at the start of the line` | 开口瞬间同步动作（如拍桌、起身） |
| `在话音落下的瞬间响起……` | `right as the final word lands` | 关键台词收尾重音卡点 |
| `句中停顿间隙里传来……` | `during the brief pause mid-sentence` | 留白处塞入环境反应或他人轻笑 |
| `句尾紧接着出现…… / 话音刚落响起……` | `immediately as the line ends` | 台词收尾接挂断电话、关门或重击 |
| `随后 / 接着 / 紧跟着` | `shortly after / followed closely by` | 严格先后串行动作 |
| `同时 / 几乎同一时刻` | `simultaneously / at that exact moment` | 双事件并发叠音 |
| `先是……，然后……，最后……` | `first ..., then ..., finally ...` | 三步复合动作链（如开罐→落冰→倾倒） |
| `持续了约两秒后戛然而止` | `continues briefly then cuts off abruptly` | 精准约束持续型声源时长 |
| `接触时给钝实声响，离开时立即收住` | `crisp sound on contact, stopping cleanly on release` | 微距产品特写防拖尾技巧 |
| `瞬间归于纯静留白，不加多余声响` | `drops into pure silence with no extra Foley` | 悬疑窒息感留白 |
| `由弱渐强逼近 / 余响在空间中缓缓散去` | `swelling closer / decaying slowly into the room` | 动态包络与尾韵控制 |

#### 脚步声矩阵（鞋底材质 × 地面材质） `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `清脆响亮的皮鞋踩踏大理石/瓷砖地面声` | `crisp leather dress shoes on marble / tile floor` | 办公大厅、政商人物出场 |
| `节奏分明的高跟鞋踩踏硬质地面咔哒声` | `sharp high-heel clicks on hard floor` | 职场人物出场、长廊逼近 |
| `沉重缓慢的木地板脚步声与地板轻微吱呀声` | `heavy slow footsteps creaking wooden floorboards` | 老宅潜行、深夜悬疑 |
| `急促杂乱的水泥地奔跑脚步声` | `frantic running footsteps on concrete pavement` | 街头追逐、紧急逃生 |
| `运动鞋小跑摩擦塑胶/地面声` | `sneakers jogging with slight sole squeak` | 校园运动、现代青年角色 |
| `踩踏干燥碎石与枯枝落叶的咔嚓沙沙声` | `boots crunching gravel and dry fallen leaves` | 山林追踪、荒野夜行 |
| `踩过浅水洼飞溅的啪嗒水花声` | `footsteps splashing through shallow puddles` | 雨夜后巷奔逃 |
| `陷入厚重积雪的咯吱挤压脚步声` | `boots crunching deep fresh snow` | 雪地行军、冬日外景 |
| `踩上铁质逃生梯/金属网格板的叮当空响` | `boots clattering on metal fire-escape grating` | 工业厂房、攀爬天台 |
| `赤脚/拖鞋走过室内地板的轻柔啪嗒声` | `bare feet / slippers shuffling across indoor floor` | 居家起床、松弛日常 |
| `沉重军靴整齐划一的行进踏步声` | `heavy military boots marching in unison` | 卫队集结、压迫感出场 |
| `轻缓试探的垫脚摩擦蹭地声` | `hesitant tiptoeing shuffle` | 偷听、怕惊醒他人 |

#### 织物、肢体与日常微动作 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `轻微的衣物布料摩擦声` | `subtle clothing fabric rustle` | 近景转身、抬手微动作，消除干声生硬感 |
| `厚重风衣/披风随转身猎猎摆动声` | `heavy trench coat / cape swooshing on turn` | 武侠转身、特工出场 |
| `皮夹克/皮质沙发坐下时的挤压摩擦声` | `leather jacket / sofa creaking under weight` | 审讯落座、商务会谈 |
| `办公转椅转动与向后滑开的滚轮声` | `swivel chair creak and caster roll` | 现代办公室与控制室 |
| `拥抱时衣料贴合的轻柔闷响与拍背声` | `warm fabric thud and gentle pats during a hug` | 重逢和解情感戏 |
| `手掌重重拍击木桌的震响` | `open palm slamming hard onto a wooden desk` | 审讯发怒、拍案而起 |
| `手指骨节在桌面有节奏的轻敲声` | `knuckles tapping rhythmically on tabletop` | 思考盘算、倒计时施压 |
| `响亮清脆的一记耳光巴掌声` | `sharp crisp slap across the face` | 短剧冲突高潮高频音效 |
| `鼓掌声（零星慢速拍手 / 全场热烈掌声）` | `slow ironic clap / enthusiastic crowd applause` | 反派冷嘲或庆典现场 |
| `拳头攥紧时皮手套嘎吱摩擦与指节咔吧声` | `leather glove squeeze and knuckle crack` | 隐忍怒火、开打前兆 |

#### 门窗、锁具与室内陈设交互 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `金属门锁咔哒转动解锁声` | `crisp metallic door latch unlocking click` | 潜入房间、开门悬念 |
| `老旧木门缓慢推开的悠长合页吱呀声` | `old wooden door creaking open slowly` | 恐怖老宅、尘封密室 |
| `房门被猛力甩上摔合的沉重闷响` | `heavy door slamming shut with room resonance` | 争吵摔门离去 |
| `指关节急促敲击木门的三下咚咚声` | `three urgent knuckle knocks on wooden door` | 门外访客、催促开门 |
| `钥匙串细碎清脆的金属晃动碰撞声` | `jingling metal key ring` | 掏钥匙、门卫巡逻 |
| `老旧木窗框向上用力推开的摩擦撞击声` | `heavy wooden sash window sliding open` | 透气远眺、翻窗逃生 |
| `金属卷帘门哗啦拉下并重重落锁声` | `rolling metal shutter clattering down and locking` | 店铺打烊、封锁现场 |
| `沉重气密舱门液压泄气与向两侧滑开声` | `pneumatic hiss and heavy sci-fi bulkhead sliding open` | 太空舱、地下实验室 |
| `窗帘刷地一声猛然拉开声` | `curtain rings zipping open briskly` | 清晨唤醒、揭开真相 |
| `墙壁电源开关清脆啪嗒声 / 重型电闸拉下轰鸣` | `crisp light-switch click / heavy breaker lever clunk` | 开灯瞬间或断电黑场 |

#### 饮品餐具、纸张书籍与生活器物 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `冰镇易拉罐拉环啪一声清脆开启与嘶嘶气泡声` | `chilled aluminum can tab pop and carbonation hiss` | 饮料啤酒商业广告开场 |
| `冰块落入玻璃杯壁的清脆叮当碰撞声` | `ice cubes clinking brightly into a glass` | 冷萃咖啡、威士忌特写 |
| `液体倾倒进杯中的咕嘟流淌声` | `liquid pouring with a rich glug into cup` | 倒茶、倒酒、倒咖啡 |
| `陶瓷咖啡杯轻放木托盘的咔哒声与金属勺搅拌声` | `ceramic cup set on saucer and spoon stirring` | 咖啡馆谈判细节 |
| `玻璃酒杯清脆碰杯叮声 / 酒杯摔碎四溅声` | `crystal wineglasses clinking / shattering on floor` | 庆功宴或翻脸决裂 |
| `吃东西清脆咀嚼咔嚓声 / 喝水吞咽声` | `crisp biting crunch / sipping and swallowing` | 吃播ASMR、餐桌生活感 |
| `纸张快速翻动声 / 厚卷宗摔在桌上的啪声` | `crisp page turning / thick dossier dropped on desk` | 办公审阅、甩出合同 |
| `钢笔尖在纸面快速书写的沙沙摩擦声` | `fountain pen nib scratching briskly across paper` | 签署协议、写信独白 |
| `纸张被狠狠揉成一团或撕裂的刺耳声` | `paper crumpling tightly / tearing in half` | 撕毁合同、愤怒重写 |
| `打火机砂轮清脆擦火声与微弱火苗燃起声` | `metal lighter flint spark and small flame ignition` | 黑暗点烟、悬疑照明 |
| `老式怀表/机械钟表清脆规律的滴答声` | `crisp mechanical pocket-watch ticking` | 催眠、倒计时紧迫感 |
| `硬币/金属戒指滚落桌面并旋转停住的细碎清脆声` | `metal coin / ring spinning and settling on table` | 微距悬念定格镜头 |

#### 数码电子、机械装置与交通载具 `✨ 常用推荐`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `机械键盘密集清脆敲击声与鼠标点击声` | `rapid mechanical keyboard typing and mouse clicks` | 程序员、黑客攻防 |
| `手机屏幕震动嗡嗡声 / 老式座机急促振铃声` | `phone vibrating on wood / urgent landline ring` | 深夜来电、突发通知 |
| `电话挂断后的忙音嘟嘟声` | `disconnected phone call busy-tone beeps` | 被对方挂断电话的留白 |
| `相机快门清脆咔嚓连拍声与闪光灯充能声` | `DSLR shutter bursts and flash capacitor whine` | 取证拍照、红毯发布会 |
| `全息界面展开与手指滑动的清脆科技电子音` | `holographic UI desplegar chime and swipe whooshes` | 科幻交互、产品动效 |
| `红色警告弹窗刺耳低沉的电子报错警报音` | `harsh low electronic error / warning klaxon` | 系统拒绝、危机警报 |
| `汽车引擎点火轰鸣、急加速与刺耳急刹轮胎摩擦声` | `engine ignition roar, revving and tire screech` | 追车戏、车祸瞬间 |
| `厚重汽车车门沉闷合拢声与遥控落锁滴声` | `solid car door thud and remote lock chirp` | 上下车转场 |
| `绿皮火车/地铁进站铁轨摩擦声与汽笛长鸣` | `train wheels screeching on rails and horn blast` | 年代离别、都市通勤 |
| `直升机螺旋桨由远及近的低频拍击声` | `helicopter rotor blades chopping closer` | 救援抵达、大场面压迫 |

#### 冷热兵器、武打动作与影视转场特效音 `🎯 场景特化`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `利剑/长刀出鞘清脆悠长的金属龙吟声` | `sharp metallic sword unsheathing ring` | 武侠古装亮兵器卡点 |
| `密集凌厉的刀剑金属交击碰撞与火花破空声` | `rapid metallic blade clashes and air slashes` | 冷兵器打斗核心音效 |
| `盔甲甲叶随步伐沉重晃动的金属铿锵声` | `heavy armor plates clanking with movement` | 古代将领、奇幻骑士行进 |
| `弓弦绷紧嘎吱声与箭矢离弦尖锐破风声` | `bowstring creak under tension and arrow whoosh` | 古装射箭伏击 |
| `霰弹枪/手枪清脆金属拉栓上膛咔嚓声` | `crisp metallic firearm cocking / slide rack` | 持枪对峙威慑瞬间 |
| `震耳枪响与弹壳清脆坠地叮当声` | `sharp gunshot crack followed by brass casing bounce` | 刑侦动作戏 |
| `沉闷厚重的拳脚肉体搏击钝响` | `heavy visceral punch and body impact thuds` | 近身格斗 |
| `远处沉闷爆炸轰鸣与碎石瓦砾散落声` | `distant muffled explosion boom and falling debris` | 战争灾难背景 |
| `短促尖锐的“咻”式转场破空特效音` | `sharp fast whoosh transition SFX` | 短剧/漫剧镜头快切 |
| `反向吸气爬升音（Riser）接沉重低频重击（Boom）` | `rising tension swell into a deep sub-bass impact hit` | 预告片悬念揭晓卡点 |
| `急促沉重的心跳低频脉冲声` | `accelerating low-frequency heartbeat thump` | 极度紧张主观听感 |
| `清脆搞怪的综艺卡通弹出音 / 泡泡戳破音 / “叮”声` | `playful cartoon pop / bubble burst / bright ding SFX` | 喜剧吐槽、科普重点提示 |

### 多音轨分离与后期重混专用词条（Stem Separation & Post-Production Directives）

> **写作要点**：音频分离接口根据正向听觉特征（音域、性别、乐器声部、瞬态动作或持续环境底声）定位目标声音及组合轨，不支持按画面人物衣着外貌描述拆轨。

#### 人声与角色细粒度分离指令 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `全部人物对白干声轨（保留呼吸、轻笑与叹气，去除配乐与环境音）` | `clean dialogue stem (all spoken voices and breaths only)` | 通用对白干声提纯 |
| `男主角独立人声轨：声线低沉的成年男性全部说话与喘息声` | `Male Lead stem — deep-voiced adult male speech and breaths` | 多角色按性别/音区分拆 |
| `女主角独立人声轨：声线清亮的年轻女性全部说话与哭笑声` | `Female Lead stem — clear-voiced young female speech and laughs` | 单独重录或替换单人台词 |
| `隐藏背景人声轨：远处微弱的气声低语或童声合唱声部` | `Background vocal / choir stem — whispers or backing vocals` | 悬疑声景精细剥离 |
| `歌曲主唱与和声演唱声部合并为一轨` | `Lead and backing singing vocals combined into one stem` | 音乐类人声伴奏分离 |

#### 音效、环境与分乐器声部提取指令 `🔥 高频核心`

| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |
| :--- | :--- | :--- |
| `瞬态动作音效轨：脚步声、衣物摩擦、开关门与器物碰撞声` | `Transient Foley SFX stem — footsteps, cloth, doors and impacts` | 与持续雨声/风声拆开独立调音 |
| `持续环境底声轨：窗外暴雨闷雷、风声、鸟鸣与空气底噪` | `Continuous Ambience stem — rain, wind, birds and room tone` | 单独压低环境底噪电平 |
| `人声加动作音效组合轨（M&E 反向或无配乐成片轨）` | `Combined Dialogue + SFX stem without background music` | 一键抽掉不满意的 BGM 换新曲 |
| `背景音乐加环境音效组合轨（国际版 M&E 伴奏母带）` | `Music & Effects (M&E) stem without spoken dialogue` | 出海多语种人工配音伴奏底轨 |
| `独立背景音乐轨：全片所有器乐配乐声部` | `Background Music stem (all instrumental score)` | 单独压低或保留原片配乐 |
| `架子鼓与打击乐轨：底鼓、军鼓、通鼓、踩镲与镲片声部` | `Drums & Percussion stem — kick, snare, toms and cymbals` | 歌曲六轨乐器级拆分 |
| `贝斯低音声部轨：全曲电贝斯/合成器低音线条` | `Bass stem — electric or synth bassline throughout` | 歌曲低频声部独立提取 |
| `吉他声部轨：木吉他扫弦指弹与电吉他伴奏旋律合并为一轨` | `Guitar stem — acoustic and electric guitars combined` | 歌曲弦鸣声部拆分 |
| `钢琴与键盘声部轨：全曲钢琴分解和弦与间奏旋律` | `Piano & Keys stem — chords and melodic phrases` | 歌曲键盘声部拆分 |
| `其余伴奏乐器兜底轨：除上述已点名声部外的其他器乐声` | `Other Instruments residual stem` | 六轨拆歌防止残余乐器串入人声 |
