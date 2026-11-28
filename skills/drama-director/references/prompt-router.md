# 一条链关键词路由表（主 Bot `yuanyi-drama-director` 专用）

> **用途**：主 Bot 收到用户大白话需求后，用**关键词命中**锁定唯一 `提示词ID`、`目标Bot` 与 `专属提示词批次文件`，严禁凭记忆复述或跨 Bot 塞入无关提示词文件。
> **数据来源**：提炼整合自「元一 AI 短剧赠送知识库全集压缩包」（含 5 大分类工具包 `S/A/C/P/E` 50 条 ＋ 实战速查 `Q01—Q08` 8 条 ＋ 六部商业视频执行剧本工业母版 `X01—X04` 4 条），**去重后合计 62 条唯一提示词（`P01—P62`）**。

## 一、架构总览：新版「1 主 4 子 ＋ 共用质检」

| 角色 | 代号 | 中文名 | 核心职责 | 专属挂载提示词文件 | 条数 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **主 Bot** | `yuanyi-drama-director` | 总控导演兼后期剪辑 | 对接用户、路由派单、人工卡点、**FFmpeg 剪辑混音字幕合成** | `prompts/00_master_edit.md` | 10 |
| **Bot 1** | `sub-script` | 编剧与九镜分镜师 | 编写剧本 → 拆影视执行剧本 → 提 `CHAR/LOC/PROP` 清单 → 15s 九镜分镜词 | `prompts/01_bot1_script_shots.md` | 22 |
| **Bot 2** | `sub-assets` | 美术资产生成师 | 写 `character_lock.md` → 人物**头部三视图 + `--ref` 全身三视图** + 场景/道具落盘 | `prompts/02_bot2_assets.md` | 14 |
| **Bot 3** | `sub-visual-grid` | 九宫格基准图视觉师 | 读锁词与 `--ref` → 生成 `3×3` 九宫格 → `split_grid.py` 切 9 张首帧 + 修图 | `prompts/03_bot3_grid.md` + `prompts/shared_qa.md` | 9 (+1共用) |
| **Bot 4** | `sub-animation` | 15s 无BGM动画师 | 结合九镜词与九宫格单帧 → 逐镜生成 9 段 `1—3s` **无 BGM** 视频 | `prompts/04_bot4_animation.md` + `prompts/shared_qa.md` | 6 (+1共用) |
| **共用质检** | `shared` | 实图/视频对照验收 | Bot 3 & Bot 4 共用：对照锁词与参考图判定可留用/需修改/需重生成 | `prompts/shared_qa.md` | 1 |

**整剧一条链顺序**：`sub-script (Bot 1)` → `sub-assets (Bot 2)` → `sub-visual-grid (Bot 3)` → `sub-animation (Bot 4)` → `yuanyi-drama-director (主Bot后期合成)`。

---

## 二、62 条提示词全量路由表（P01—P62）

| 提示词ID | 原始编号与名称 | 触发关键词（口语/专业词） | 目标执行Bot | 专属来源文件路径 | 核心用途一句话说明 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| P01 | S01 剧本体检 | 体检、剧本诊断、哪里弱、有没有救、帮我看看剧本 | `sub-script` | `prompts/01_bot1_script_shots.md` | 定位剧本薄弱点并给最小修改建议，不整篇重写。 |
| P02 | S02 故事变成可制作剧本 | 想法、写成剧本、成稿、出初稿、分场 | `sub-script` | `prompts/01_bot1_script_shots.md` | 把一句话创意写成可拍分场剧本并附全量资产清单。 |
| P03 | S03 人物动机与关系 | 人物卡、动机、人设、为什么这么做、人物关系 | `sub-script` | `prompts/01_bot1_script_shots.md` | 给角色建动机利益卡，检查行为是否自相矛盾。 |
| P04 | S04 让冲突逐步升级 | 太平、不够燃、冲突、推进、节奏平 | `sub-script` | `prompts/01_bot1_script_shots.md` | 用「目标—阻碍—尝试—代价—新问题」重排节拍。 |
| P05 | S05 对白说得自然且说得完 | 台词、对白、太长、说人话、念不完 | `sub-script` | `prompts/01_bot1_script_shots.md` | 长台词压成 1–3s 短句并给现场对白/闭嘴独白拆分。 |
| P06 | S06 分集结尾与追看理由 | 结尾、钩子、追看、悬念、下一集 | `sub-script` | `prompts/01_bot1_script_shots.md` | 出三种结尾方案并核对前文铺垫是否够。 |
| P07 | S07 一集拆成制作任务 | 拆任务、资产清单、编号、CHAR、LOC、PROP | `sub-script` | `prompts/01_bot1_script_shots.md` | 输出全量 CHAR/LOC/PROP 编号资产与状态清单。 |
| P08 | S08 多集连续性核对 | 连续性、前后不一致、多集、穿帮、道具换手 | `sub-script` | `prompts/01_bot1_script_shots.md` | 建六列连续性表，定位跨集矛盾与修复点。 |
| P09 | S09 剧本降低制作负担 | 太贵、角色太多、减场景、可拍性、预算 | `sub-script` | `prompts/01_bot1_script_shots.md` | 保留核心剧情前提下用声音/反应镜降低制作量。 |
| P10 | S10 剧本修改后再检查 | 复查、改完再查、老师意见、改后验收、回归 | `sub-script` | `prompts/01_bot1_script_shots.md` | 比对原稿/修改稿/意见，防修一个坏一个。 |
| P11 | A01 人物正侧背三视图（头→身双步） | 三视图、正侧背、头部三视图、全身三视图、定妆 | `sub-assets` | `prompts/02_bot2_assets.md` | 先写锁词出头部三视图，再 `--ref` 出全身三视图落盘。 |
| P12 | A02 人物表情与情绪参考 | 表情、情绪、同一张脸、表情组、近景 | `sub-assets` | `prompts/02_bot2_assets.md` | 传 `--ref` 头部图生成同脸不换性别的表情组。 |
| P13 | A03 同一人物服装状态版 | 湿衣、受伤、换装、战损、状态版 | `sub-assets` | `prompts/02_bot2_assets.md` | 基于基础全身图 `--ref` 只改指定状态，不建新角色。 |
| P14 | A04 场景空间基准图 | 场景、房间结构、场景基准图、空间母图、门在哪 | `sub-assets` | `prompts/02_bot2_assets.md` | 生成无人物无手持道具的纯净场景母图落盘。 |
| P15 | A05 同一场景换机位 | 换机位、换个角度、反向、另一个视角、空间 | `sub-assets` | `prompts/02_bot2_assets.md` | 传 `--ref` 场景母图换视角，不镜像、不增减门窗。 |
| P16 | A06 道具白底与多视角参考 | 道具、白底、多视角、钥匙、物品图 | `sub-assets` | `prompts/02_bot2_assets.md` | 纯净底独立出道具多视角图，细小刻字区留白。 |
| P17 | A07 道具损坏与使用状态 | 道具损坏、沾水、破损、版本、前后状态 | `sub-assets` | `prompts/02_bot2_assets.md` | 传 `--ref` 道具基础图生成破损/沾水状态版。 |
| P18 | A08 婴儿与动物姿态约束 | 婴儿、襁褓、动物、猫、翼族、抱姿 | `sub-assets` | `prompts/02_bot2_assets.md` | 约束安全承托支撑与物种真实骨架姿态，防拟人。 |
| P19 | A09 统一视觉风格板 | 风格、统一、美术、色调统一、视觉规则 | `sub-assets` | `prompts/02_bot2_assets.md` | 提炼全剧单一画风、色彩、光源与禁用跨时代元素。 |
| P20 | A10 资产清单与落盘一致性核查 | 资产表、对不上、资产自检、落盘核对、混用 | `sub-assets` | `prompts/02_bot2_assets.md` | 核对磁盘实图字节与锁词一致性，作为 Bot 2 交单门禁。 |
| P21 | C01 九镜十五秒分镜表 | 分镜、九镜、15秒分镜、出镜头表、拆镜头 | `sub-script` | `prompts/01_bot1_script_shots.md` | 把段落拆成 9 镜合计 15 秒的文字分镜表并复算时长。 |
| P22 | C02 九宫格剧情基准图 | 九宫格、3x3、九格构图、预演、九宫格基准 | `sub-visual-grid` | `prompts/03_bot3_grid.md` | 传 `--ref` 生成 3×3 九宫格并切分 9 张独立单镜首帧。 |
| P23 | C03 同一动作选择合适景别 | 景别、特写、远景、拍多大、选景别 | `sub-script` | `prompts/01_bot1_script_shots.md` | 按叙事重点在全景/50mm中景/65mm近景/85mm特写中择优。 |
| P24 | C04 对话正反打与视线 | 正反打、对话机位、轴线、视线、两人聊天 | `sub-script` | `prompts/01_bot1_script_shots.md` | 守 180 度轴线排双人对话机位、视线与口型归属。 |
| P25 | C05 发现线索的揭示镜头 | 线索、揭晓、发现、伏笔、给观众看 | `sub-script` | `prompts/01_bot1_script_shots.md` | 用「看向—85mm物证细节—65mm反应」组织揭示段落。 |
| P26 | C06 动作前后接得上 | 接不上、跳、动作衔接、换手、动作连不上 | `sub-script` | `prompts/01_bot1_script_shots.md` | 核对前镜尾状态与后镜起点的手别与动作切点。 |
| P27 | C07 内心独白跨镜 | 独白跨镜、长独白、旁白分镜、心理分镜 | `sub-script` | `prompts/01_bot1_script_shots.md` | 将一条闭嘴独白按源区间分配到多镜推进表。 |
| P28 | C08 主观镜头与人物反应 | 主观、POV、她看到、反应镜头、视点 | `sub-script` | `prompts/01_bot1_script_shots.md` | 固定真实视点高度设计主客观镜头对。 |
| P29 | C09 运镜服务剧情 | 运镜、推镜、跟拍、横移、固定机位 | `sub-script` | `prompts/01_bot1_script_shots.md` | 单镜限选一种 1–3s 可完成的运镜并写清起止构图。 |
| P30 | C10 镜头表拍前检查 | 拍前检查、超时、时长复算、镜头表复核 | `sub-script` | `prompts/01_bot1_script_shots.md` | 出图前复核九镜算术=15s、轴线、台词时长与资产缺口。 |
| P31 | P01 单帧图片通用公式 | 出图、图片提示词、画一张、单帧、关键帧 | `sub-visual-grid` | `prompts/03_bot3_grid.md` | 传 `--ref` 与锁词生成单一静态瞬间高清关键帧。 |
| P32 | P02 镜头首帧 | 首帧、第一帧、起点图、开头画面 | `sub-visual-grid` | `prompts/03_bot3_grid.md` | 生成或重绘动作开始前一刻的单镜首帧 `shot_XX.png`。 |
| P33 | P03 镜头尾帧 | 尾帧、最后一帧、落点图、结束画面 | `sub-visual-grid` | `prompts/03_bot3_grid.md` | 以首帧为 `--ref` 生成仅包含动作结果的尾帧图。 |
| P34 | P04 单镜视频动作与运镜 | 视频提示词、图生视频、动起来、单镜动画 | `sub-animation` | `prompts/04_bot4_animation.md` | 基于单镜首帧生成 1–3s 单一动作、无 BGM 的单镜视频。 |
| P35 | P05 现场短句与口型 | 口型、说话镜头、对嘴、现场台词、同步口型 | `sub-animation` | `prompts/04_bot4_animation.md` | 生成仅说话者同步口型、听者闭嘴的 1–3s 无 BGM 视频。 |
| P36 | P06 闭嘴的内心独白 | 闭嘴、不开口、心里想、独白画面、自述旁白画面 | `sub-animation` | `prompts/04_bot4_animation.md` | 生成嘴唇静止轻闭、眼神呼吸演戏的独白视频（无BGM）。 |
| P37 | P07 没有对白的环境音与音效 | 音效提示词、环境音生成、雨声、脚步声、拟音 | `sub-animation` | `prompts/04_bot4_animation.md` | 生成无对白无 BGM 的纯净环境底声与动作拟音要求。 |
| P38 | P08 光线与情绪组合 | 光线、打光、逆光、体积光、冷暖色调 | `sub-visual-grid` | `prompts/03_bot3_grid.md` | 指定场景物理光源方向、冷暖软硬，不堆矛盾词。 |
| P39 | P09 只修错的部分 | 修图、局部修改、重画手指、修一处、微调画面 | `sub-visual-grid` | `prompts/03_bot3_grid.md` | 保留脸与构图，传 `--ref` 最小范围修正局部错误。 |
| P40 | P10 参考图与生成结果对照 | 对照验收、能不能用、留用判定、视觉质检 | `sub-visual-grid` / `sub-animation` | `prompts/shared_qa.md` | 对照锁词与实图实片判定「可留用/需修改/需重生成」。 |
| P41 | E01 按剧情整理粗剪顺序 | 粗剪、拼接、顺片、剪辑顺序、串起来 | `yuanyi-drama-director` | `prompts/00_master_edit.md` | 主 Bot 按分镜顺序整理 9 镜粗剪入出点并调 FFmpeg。 |
| P42 | E02 对白剪辑与回应节奏 | 对白剪辑、接话、停顿、J-cut、L-cut | `yuanyi-drama-director` | `prompts/00_master_edit.md` | 主 Bot 调整说话/反应停顿与声画切点节奏。 |
| P43 | E03 一条独白跨多个镜头 | 独白音轨、一条音轨、跨镜铺设、避免重念 | `yuanyi-drama-director` | `prompts/00_master_edit.md` | 主 Bot 将一条完整独白音频按九镜区间连续铺轨。 |
| P44 | E04 环境音与动作音效表 | 音效表、声音使用表、对齐入点、音频清单 | `yuanyi-drama-director` | `prompts/00_master_edit.md` | 主 Bot 建立五栏声音表对齐持续底声与瞬时拟音。 |
| P45 | E05 为整集设计配乐简报 | 配乐简报、BGM规划、整集音乐、情绪曲线 | `yuanyi-drama-director` | `prompts/00_master_edit.md` | 主 Bot 围绕 60s 整集设计不重启的情绪配乐与留白。 |
| P46 | E06 可复制的纯音乐生成提示词 | 生成音乐、纯音乐提示词、无人声BGM、配乐词 | `yuanyi-drama-director` | `prompts/00_master_edit.md` | 主 Bot 输出无歌词无哼唱的原创纯音乐生成提示词。 |
| P47 | E07 混音先让人声听得清 | 混音、听不清、人声优先、压低BGM、音量平衡 | `yuanyi-drama-director` | `prompts/00_master_edit.md` | 主 Bot 执行对白区间 BGM 自动闪避与双设备试听核查。 |
| P48 | E08 字幕与画面重点 | 字幕、SRT、遮挡门牌、错别字、安全区 | `yuanyi-drama-director` | `prompts/00_master_edit.md` | 主 Bot 核对字幕断句、安全区避让并烧录 SRT。 |
| P49 | E09 作品交前六项自查 | 交作业自查、交片前检查、六项自查、成片验收 | `yuanyi-drama-director` | `prompts/00_master_edit.md` | 主 Bot 在导出成片后执行六维终检定位秒级问题。 |
| P50 | E10 成片与工程交付清单 | 交付清单、打包工程、文件命名、双版本提交 | `yuanyi-drama-director` | `prompts/00_master_edit.md` | 主 Bot 整理无BGM版/配乐版成片、分镜资产索引与工程包。 |
| P51 | Q01 剧本快速拆四类资产清单 | 快速拆资产、四类清单、衣装变化拆单、不改剧情拆单 | `sub-script` | `prompts/01_bot1_script_shots.md` | 不改原稿快速拆出人物、换装、空景、手持道具四类表。 |
| P52 | Q02 16:9 左头右身人物合一参考卡 | 合一卡、左头右身、人物参考卡、16:9人设卡 | `sub-assets` | `prompts/02_bot2_assets.md` | 生成 16:9 左侧头像特写+右侧正侧背衣装合一导入卡。 |
| P53 | Q03 上传原图最小改动修错处 | 快速修图、只改错处、背面衣领修图、上传原图改 | `sub-visual-grid` | `prompts/03_bot3_grid.md` | 基于已生成图用极简四行指令只改指定错处不伤脸。 |
| P54 | Q04 道具 16:9 纯白底三视并排图 | 白底三视图、16:9道具卡、并排道具图 | `sub-assets` | `prompts/02_bot2_assets.md` | 生成 16:9 纯白底正侧背并排独立道具参考卡。 |
| P55 | Q05 能拍剧情的空场景与回看换机位 | 空场景、行动空间、门口回看、空景母图 | `sub-assets` | `prompts/02_bot2_assets.md` | 锁定建筑布局与行动路线生成纯净空场景及反向机位。 |
| P56 | Q06 一小段剧情拆九镜15s（含测时拆组） | 一小段拆九镜、台词测时拆组、15秒放不下 | `sub-script` | `prompts/01_bot1_script_shots.md` | 快速拆九镜 15s 提示词并校验台词超长时自动拆多组。 |
| P57 | Q07 多参考图显式绑定生成 3×3 九宫格 | 多图绑定九宫格、图1图2图3九宫格、带参考图九宫格 | `sub-visual-grid` | `prompts/03_bot3_grid.md` | 按图1人物/图2空景/图3道具显式绑定生成 3×3 九宫格。 |
| P58 | Q08 九宫格指导生成 15s 九镜全屏视频 | 九宫格转视频、九宫格直出15秒、禁止拍拼图 | `sub-animation` | `prompts/04_bot4_animation.md` | 以九宫格为指导直出 15s 九镜独立全屏硬切无 BGM 视频。 |
| P59 | X01 单集 60s「4组×15s」与前 3s 回望钩子 | 60秒单集、四组九宫格、黄金前3秒、36镜全集结构 | `sub-script` | `prompts/01_bot1_script_shots.md` | 商业级 60s 单集（0–3s自述回望钩子+4组36镜+末3s悬念）。 |
| P60 | X02 跨集觉醒/伤势阶段锁控与防分身 | 跨集觉醒、后期形态防穿帮、防三视图分身、阶段锁控 | `sub-assets` | `prompts/02_bot2_assets.md` | 锁定各集外观阶段边界并声明防多视区复制分身规则。 |
| P61 | X03 50mm关系—85mm特写—65mm反应矩阵 | 焦距矩阵、50mm85mm65mm、三连递进九宫格 | `sub-visual-grid` | `prompts/03_bot3_grid.md` | 用关系中景→物证特写→眼神反应近景排布电影感九宫格。 |
| P62 | X04 工业级多图绑定+同一Take四类人声总单 | 视频执行剧本、同一take源区间、四类人声总单、工业母版 | `sub-animation` | `prompts/04_bot4_animation.md` | 商业全要素 15s 视频执行总单（多图顺序+切点+TAKE区间）。 |

---

## 三、冲突消解判定表（关键词命中多个 ID 时按此分流）

判序：**① 命中关键词数多者优先 → ② 用户当前所处阶段优先 → ③ 下表「对象判据」**。

| 冲突簇 | 候选 ID | 精准分流判据 |
| :--- | :--- | :--- |
| **人物设定图** | P11 / P52 / P60 | 标准「头部三视图 → `--ref` 全身三视图」双步落盘 → **P11**；需要单张 16:9 左头右身合一导入卡 → **P52**；多集觉醒/伤势防超前穿帮锁控 → **P60** |
| **九宫格生成** | P22 / P57 / P61 | 常规分镜转 3×3 九宫格 → **P22**；已备齐人物/空景/道具多图需显式按图号绑定 → **P57**；需要 50mm/85mm/65mm 电影焦距递进构图 → **P61** |
| **动画/视频生成** | P34–P37 / P58 / P62 | 逐镜 `gen_video.py` 生成 1–3s 单镜视频 → **P34–P37**；上传九宫格一体生成 15s 九镜视频 → **P58**；含多图绑定与同一 Take 跨镜台词源区间的工业总单 → **P62** |
| **内心独白 / 旁白** | P27 / P36 / P43 | 文字分镜排时长（Bot 1）→ **P27**；生成闭嘴不开口画面（Bot 4）→ **P36**；后期合成铺连续音轨（主 Bot）→ **P43** |
| **局部修图** | P39 / P53 | 需先评估最小修改范围与遮罩建议 → **P39**；已知具体错处直接四行极速垫图重修 → **P53** |
| **质检与核查** | P01 / P10 / P20 / P30 / P40 / P49 | 剧本初查 → **P01**；改稿复查 → **P10**；Bot 2 资产落盘核查 → **P20**；Bot 1 镜头表拍前算术检查 → **P30**；Bot 3/4 九宫格与视频对照参考图质检 → **P40**；主 Bot 合成成片终检 → **P49** |
