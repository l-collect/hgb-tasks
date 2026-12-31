# 护肝宝任务库（`l-collect/hgb-tasks` · 公开脚本源码仓库）

这里是 **护肝宝（HuGanBao）** 的官方自动化任务脚本公开仓库。所有自动化任务与共享片段均以**多行无转义中文任务脚本（`.hgb`）**的形式直接存放在主干分支中，完全透明可审计——任何玩家都可以直接阅读每一步点击的区域与判断条件，确保绝不触碰勾玉购买、御魂分解或高危确认按钮。

- 安卓客户端安装包下载请前往公开资源下载库：**[`l-collect/hgb`](https://github.com/l-collect/hgb/releases)**

---

## 17 个高内聚任务体系

| 序号 | 脚本文件 | 任务名称 | 涵盖玩法与核心能力 |
| :---: | :--- | :--- | :--- |
| 1 | `games/onmyoji/tasks/game-lifecycle.hgb` | **游戏启动、更新与退出** | 周三维护热更巡检（自动处理下载更新、重新启动弹窗）、登录进庭院、以及安全退回登录界面释放占号 |
| 2 | `games/onmyoji/tasks/daily-tour.hgb` | **日常琐事** | 每日礼包、花合战、庭院一键事务、邮件、友情点、寮资金、宠物小屋喂食与后院、寮集体任务30次提交、寮祈愿捐碎片（只捐 N/R/SR）、吉闻一键祝福 |
| 3 | `games/onmyoji/tasks/shikigami-foster.hgb` | **寄养** | 自动挑好友结界卡寄养式神，并可按设置换满级狗粮、收食盒酒壶 |
| 4 | `games/onmyoji/tasks/place-card.hgb` | **放结界卡** | 阴阳寮结界里按设定挑卡、核对灯笼后激活结界卡 |
| 5 | `games/onmyoji/tasks/wanted-quests.hgb` | **悬赏封印** | 自动领取已完成悬赏、追踪并前往章节/探索击败目标妖怪、回列表领奖 |
| 6 | `games/onmyoji/tasks/daily-activities.hgb` | **逢魔之时** | 町中顶部灯笼进逢魔之时：现世逢魔 4 次、逢魔密信自动答题与领达摩，可选参加首领集结 |
| 7 | `games/onmyoji/tasks/area-boss.hgb` | **地域鬼王** | 地域鬼王筛选热门挑战，按设定只数打 |
| 8 | `games/onmyoji/tasks/delegation.hgb` | **式神委派** | 式神委派收获已完成的委派并派发新任务 |
| 9 | `games/onmyoji/tasks/hyakkiyakou.hgb` | **百鬼夜行** | 町中百鬼夜行自动撒豆一次 |
| 10 | `games/onmyoji/tasks/weekly-routine.hgb` | **杂货铺每周采购** | 杂货铺用勋章、荣誉、魅力换黑蛋、蓝票 |
| 11 | `games/onmyoji/tasks/guild-shop.hgb` | **功勋商店** | 阴阳寮功勋商店每周采购 |
| 12 | `games/onmyoji/tasks/travel-shop.hgb` | **千物宝库** | 珍旅居千物宝库每周采购 |
| 13 | `games/onmyoji/tasks/share-collection.hgb` | **图鉴分享** | 式神图鉴每周分享领蓝票（只打开分享面板，不点分享渠道） |
| 14 | `games/onmyoji/tasks/shrine-exchange.hgb` | **神龛兑换** | 神龛先换御行达摩，余额够再换五星奉为达摩；开了「式神返魂」（默认关）把整叠 R（可选再开 SR）返魂换御札，认准「已选N张」N≥2 才返，每次默认只返 1 叠，SR 跳过限定，SSR/SP 不碰 |
| 15 | `games/onmyoji/tasks/feed-greedy-ghost.hgb` | **贪吃鬼进食** | 贪吃鬼立即进食：只在“吃哪些弃置御魂”里 5 星没勾时才点，奉纳不做；默认关，要先打开开关 |
| 16 | `games/onmyoji/tasks/soul-tidy.hgb` | **御魂整理** | 用账号「整理」里存的方案：弃置方案命中的标成已弃置（可恢复）、强化方案命中的批量强化（吃已弃置当材料）、奉纳页「已弃置」里长按选同星级未强化的奉纳换金币；带锁的、强化过的不碰 |
| 17 | `games/onmyoji/tasks/realm-breach.hgb` | **个人结界突破** | 个人结界突破 3×3 九宫格扫描，支持退四打九保级、正常全清与自动刷新；可在突破页套用队伍预设 |
| 18 | `games/onmyoji/tasks/guild-breach.hgb` | **阴阳寮突破** | 阴阳寮突破 2×2 网格扫描与自动翻页 |
| 19 | `games/onmyoji/tasks/soul-farming.hgb` | **御魂与觉醒刷本** | 八岐大蛇（魂十/悲鸣魂土/神罚魂王）、业原火（贪/嗔/痴）、日轮之陨、永生之海、觉醒材料（火/风/水/雷麒麟） |
| 20 | `games/onmyoji/tasks/spirit-realm.hgb` | **御灵与契灵** | 御灵之境（壹～叁层）、契灵之境（探查；结契还没做好） |
| 21 | `games/onmyoji/tasks/hero-trial.hgb` | **英杰试炼** | 源赖光鬼兵演武或兵藏秘境，按局数循环挑战 |
| 22 | `games/onmyoji/tasks/explore-chapter.hgb` | **困28 章节探索** | 进探索大地图清理第二十八章（困28），可开加成。已知限制：地图宝箱还不会自动点；困 28 卡住、御魂满等失败结束时，“打完关加成”不会跑，加成可能还开着，请自己关掉 |
| 23 | `games/onmyoji/tasks/exp-youkai.hgb` | **经验妖怪** | 组队大厅建队挑战经验妖怪（每局 12 体力），可开加成 |
| 24 | `games/onmyoji/tasks/gold-youkai.hgb` | **金币妖怪** | 组队大厅建队挑战金币妖怪（每局 12 体力），可开加成 |
| 25 | `games/onmyoji/tasks/tako-nian.hgb` | **石距与年兽** | 从探索地图的「妖气探索」进石距打一次（年兽暂不支持） |
| 26 | `games/onmyoji/tasks/team-farming.hgb` | **组队协战刷本** | 支持 **2人私密队 / 3人全自建队 / 2+1野人混合队**，主号建房自动联动唤醒 1～2 位协战小号跟车并同步收尾 |
| 27 | `games/onmyoji/tasks/duel.hgb` | **自动斗技** | 支持单人荣誉挂机、正常自动上阵、自动退场刷名仕荣誉，以及 **周末双号协同斗技（自动上阵3式神）** |
| 28 | `games/onmyoji/tasks/weekly-challenges.hgb` | **秘闻副本** | 秘闻副本每周挑战 1～10 层 |
| 29 | `games/onmyoji/tasks/weekly-orochi.hgb` | **真·八岐大蛇** | 探索地图出现真蛇时挑战一次 |
| 30 | `games/onmyoji/tasks/weekly-six-realms.hgb` | **六道之门** | 月之海挑战一次 |
| 31 | `games/onmyoji/tasks/guild-kirin.hgb` | **狩猎战·麒麟** | 周一至周四 |
| 32 | `games/onmyoji/tasks/guild-twilight.hgb` | **阴界之门** | 周五至周日 |
| 33 | `games/onmyoji/tasks/guild-dokan.hgb` | **道馆突破** | 打寮里选好的道馆 |
| 34 | `games/onmyoji/tasks/guild-abyss.hgb` | **狭间暗域** | 周五至周日，进去等寮长开；可选自己开启 |
| 35 | `games/onmyoji/tasks/guild-retreat.hgb` | **首领退治** | 周六 |
| 36 | `games/onmyoji/tasks/guild-banquet.hgb` | **寮宴会** | 按计划选的日子进宴会挂机，时长可设 |
| 37 | `games/onmyoji/tasks/version-event.hgb` | **版本活动爬塔** | 月度大型版本活动爬塔：从庭院进活动页按设定次数挑战 |
| 38 | `games/onmyoji/tasks/uber-boss.hgb` | **超鬼王** | 超鬼王自动召唤与征伐 |
| 39 | `games/onmyoji/tasks/frog-quiz.hgb` | **对弈竞猜** | 对弈竞猜自动押注 |
| 40 | `games/onmyoji/tasks/float-parade.hgb` | **花车巡游** | 夏境/花车巡游放置里程领取 |
| 41 | `games/onmyoji/tasks/lineup-setup.hgb` | **按攻略配阵容** | 用游戏内「阵容助手」官方推荐按本号式神御魂计算，存进式神录「攻略阵容」（第 7 组）第 1～4 套（御魂/觉醒/突破/御灵）；御魂刷本、结界突破的「队伍预设」设置在备战页套用 |

---

## 目录结构

```text
games/
  onmyoji/
    game.json             # 游戏配置、11 套官方预设计划、命名区域、取色点组、页面导航图与资源清单
    tasks/
      *.hgb               # 16 个高内聚中文任务脚本文件
    snippets/
      *.hgb               # 119 个中文命名的公共片段（关·游戏公告、导航·庭院到邮箱、阶段-战斗……），写法见下文「片段」
    templates/
      *.png               # 60+ 张纯 UI 图标模板（不含任何玩家隐私信息）
```

## 界面库与素材命名规范

`game.json` 里 `library.ui.pages` 是界面库：脚本只写 `页面.元素`，认法（文字、模板、取色、坐标）只写在这里。

**页面**
- 一个页面对应游戏里的一个画面或面板，用游戏里的中文叫法；页面图里已有的画面用同一个名字（庭院、探索地图、结界、式神育成、花合战、邮箱、好友、章节入口、章节场景、町中页、礼包屋日常、登录页……）。
- 多个画面都会弹的弹窗、结算页、通用返回键放 `公共`。
- 不再有 `未分页`：新元素一律先想清楚属于哪个画面再放（CI 会拦）。
- 页面状态只有一种写法：界面库页面的 `is`。页面图（`library.pages`）的 `state` 和干扰页（`library.interruptions`）的 `state` 都只写界面库页面名，不再手写整段条件，也没有 `library.states`（CI 会拦）。弹窗类干扰页也各占一个页面（断线提示、游戏公告弹窗、开卡动画……）。

**元素**
- 中文、说清是什么：认文字的就用那段字（`寮信息`、`一键收取`）；图标、颜色用“对象+用途”（`菜单卷轴`、`食盒气泡`、`寮结界返回`）。不用英文模板名当元素名。
- 同一个字在一页里要认好几处时，用 `字·用途/区别` 区分（`确定·双按钮`、`领取·邮件`、`选择·体力`）；不用 `·中中2` 这种方位加序号（CI 会拦）。
- 一排、一列重复的格子用序号放前面：`行1·前往`、`位3·满`、`追踪栏头像框2`。
- 名字全局唯一（页面、元素、区域之间也不能重名），最长 24 个字，不能以数字或“没”开头，不含点号、空格、引号、顿号、@ : , {}。

**样本（控制台「素材」里的截图）**
- 命名 `页面·画面说明`，页面用界面库的页面名，例如 `结界卡·空槽筛选`、`悬赏详情·只有秘闻`。控制台按名字里的页面名把“框成元素”放进对应页面。


## 片段：命名和怎么写

片段是几个任务都要用的一小段动作（关某个弹窗、从庭院去某页、打一局），放在 `games/onmyoji/snippets/<片段名>.hgb`，**文件名就是片段名**。

**命名**
- 用中文，写成 `类别·做什么`，最长 40 字，只用中文、字母、数字和 `· - . _`（不能有空格、斜杠）。
- 常用类别：
  - `关·X`：关掉弹窗 X，给干扰页用（`关·游戏公告`、`关·获得插画`）。
  - `点·X`：只点一下（`点·确定`、`点·取消`）。
  - `兜底·X`：认不出画面时的通用自救动作（`兜底·点跳过`、`兜底·点面板红叉`）。
  - `导航·A到B`、`导航·X返回`：页面图（`library.routes`）里走一条边（`导航·庭院到邮箱`）。
  - `进·X`、`退·X`：进入、退出某个玩法（`进·斗技`、`退·子玩法回庭院`）。
  - `玩法·做什么`：某个玩法内部的一段（`突破·打开突破页`、`狭间·打一场`、`阵容·计算`）。
  - `阶段-X`：流程用的阶段片段，整段只写 `阶段` 行（`阶段-战斗`，引擎认这个名字检查“体力不足怎么结束”）。
- 片段名全局唯一，不和任务、步骤重名；改名要把所有引用一起改（见下）。

**怎么写一个新片段**
1. 先确认要用的页面和元素都在界面库里（`game.json` 的 `library.ui.pages`），脚本里只写 `页面.元素`，不写坐标常数，也不要写 `"字"@区域` 认页面。
2. 新建 `snippets/<片段名>.hgb`，第一行用 `#` 写清楚它做什么、从哪个画面开始、结束在哪个画面，以及在哪台机器上实测过：
   ```text
   # 关“获得奖励”：点弹窗下方居中的遮罩区，等弹窗消失
   点 公共.获得奖励 偏 -60,555 大小 120,80 随 中上
   等 没 公共.获得奖励
   ```
3. 片段没有参数，要分情况就读调用它的任务的设置：`如果 设置.x = "…"`、`分情况` / `情况1 …`。
4. 在别处使用：
   - 任务步骤里：一行 `用 <片段名>`；整步就是一个片段时写 `[片段] <片段名>`。
   - 页面图、干扰页、兜底：`game.json` 里对应条目的 `"use": "<片段名>"`。
   - 流程里：`用 阶段-…`。
5. 可以把它加进 `game.json` 的 `snippetOrder` 控制在控制台里的顺序；不加也会按文件名排在后面。
6. 安全规则（编译会拦）：花资源的点击（勾玉、购买等）只能放在有开关的任务步骤里，不能放进干扰页、兜底、页面图会跑的片段；会毁号的按钮（分解、奉纳高星）不要写进片段。
7. 本地检查：在 hgb-private 里跑 `./gradlew :core:engine:taskRepo --args="check <hgb-tasks 路径>"`，再开 PR，CI 会再跑一遍完整编译。

**改名**：同时改文件名、所有 `用 旧名` / `[片段] 旧名`、`game.json` 里的 `use` 和 `snippetOrder`。改完用 `taskRepo pack` 打新旧两版对比编译结果，确认只有名字变了。


## 备选原则：首选不行就换下一个

任务里凡是“挑一个”的地方（卡种、好友、副本、阵容……），首选拿不到时**不能直接什么都不做**。按下面写：

1. **先列顺序**：设置里的单选只决定“先试哪个”，脚本按固定顺序把其余选项排在后面当备选（例：首选太鼓 → 太鼓、斗鱼、伞室；首选斗鱼 → 斗鱼、太鼓、伞室）。用 `反复 最多 1 次` 包住 `逐个 X 在 …`，成功就 `跳出`，一个都不行才写“都没有”的结果。
2. **目标用不了也算没有**：挑中了但进去发现用不了（好友结界满了、房间满了），退回来换下一个，不要停在“满了”。用计数记住看过的，换下一个时跳过：`如果 计.看过{X} < 1`；本轮遇到“用不了”时 `如果 计.用不了 < 1` 记一下，轮末 `如果 计.用不了 < 1` → `跳出`（成了），`否则` 退回重试。外层 `反复 最多 N 次` 限住总次数，`用完` 里写清“试了 N 个都不行”。
3. **要不要换由用户定**：会换成用户可能不想要的东西时（换别的卡种），加一个开关「没有时换别的…」，默认开；关掉时结果写“没有首选，没做（没开换别的）”。只是换同类里的下一个（下一位好友）不用开关。
4. **结果写明用的是哪个**：成了写“放的是斗鱼卡”“挑了好友的太鼓卡”，让控制台一眼看出走的是首选还是备选。

已按这个写的：寄养（好友结界满了换下一位，卡种按顺序退）、放结界卡（`cardFallback`）、探索没有经验怪（`noExpAction`）、组队等不到队友（`whenAlone`）。

## 元素核对表（CI 会查）

脚本（任务、片段）和页面 `is` 引用的每个元素，都要在**自己页面的真机样本**上认到过，记在 `checks/elements.json`：

- `核对`：控制台「元素核对」的结果。`ok` = 在本页样本（名字「页面·…」，`公共` 任意样本）上认到；`cut` = 模板是从本页样本上裁的。每条记着元素写法的指纹，元素改了就要重新核对。
- `缺样本`：真机暂时采不到的画面（只在特定状态出现的字、限时开放的玩法），手写原因。以「待核对」开头的是 2026-12-15 开始用核对表时的存量，CI 只提醒不拦，补采后会逐步清掉。

**新加或改了元素时**
1. 先在控制台「素材」采这一页的样本，命名 `页面·画面说明`，让它识别文字。
2. 在已登录的控制台页面里跑元素核对，拿到结果 JSON（直接核对 main 上的 game.json；改了还没合并的，把 URL 换成分支）：
   ```js
   const g = await fetch("https://raw.githubusercontent.com/l-collect/hgb-tasks/main/games/onmyoji/game.json", { cache: "no-store" }).then(r => r.json());
   const r = await fetch("https://api-hgb.l2cl.link/api/dev/games/onmyoji/elements/check", { method: "POST", credentials: "include",
     headers: { "X-YYS-Request": "1", "Content-Type": "application/json" },
     body: JSON.stringify({ library: g.target.library, resources: g.resources.map(x => x.id) }) }).then(r => r.json());
   ```
3. 存成文件后跑 `python3 tools/element_ledger.py update 结果.json`，提交 `checks/elements.json`。
4. 本地 `python3 tools/element_ledger.py check` 通过再开 PR。认不到就按样本改元素的位置或文字，不要拿别的页面的样本凑。

## 页面回归表（CI 会提醒）

每个带 `is` 的页面，都要在**全部真机样本**上判过一遍，结果记在 `checks/pages.json`：样本还认不认得自己的页面（「本页」），有没有被别的页面也认中（「也认成」，脚本等这一页时可能认错）。这是不碰真机的回归测试，发任务包前用它挡住「改了一个页面、别的页面认不出来了」。

**改了页面的 `is` 或它用到的元素时**
1. 在已登录的控制台页面里判全部页面、全部样本（改了还没合并的，把 URL 换成分支）：
   ```js
   const g = await fetch("https://raw.githubusercontent.com/l-collect/hgb-tasks/main/games/onmyoji/game.json", { cache: "no-store" }).then(r => r.json());
   const r = await fetch("https://api-hgb.l2cl.link/api/dev/games/onmyoji/judge", { method: "POST", credentials: "include",
     headers: { "X-YYS-Request": "1", "Content-Type": "application/json" },
     body: JSON.stringify({ library: g.target.library, resources: g.resources.map(x => x.id) }) }).then(r => r.json());
   ```
   全量判一次约 35 分钟，会拖慢线上调度：分批（每批 4 张样本）跑，别在计划集中的时段跑。现在 CI 只提醒不拦。
   只改了几个页面时，请求里加 `pages: ["页面名", …]` 只判这几个（全部样本仍要判，约 10 分钟），下一步的 update 加 `--partial`。
2. 存成文件后跑 `python3 tools/page_regress.py update 结果.json`。比上次差（原来认得自己页面的样本认不得了、或多被认成别的页面）会列出来并拒绝写入：先改 `is`；确认是预期变了才加 `--accept`。
3. 提交 `checks/pages.json`，本地 `python3 tools/page_regress.py check` 通过再开 PR。

## 历史作业回放（CI 会拦）

以前跑完的作业做成「录像」（每次等待认到了哪个页面、每次点击点了什么），放在 hgb-private `tools/replays/`。PR 检查把改之前和改之后的脚本各在录像上跑一遍，走法不同就报出是哪个任务、哪一步、做到第几次操作：

```
✗ guild-kirin-v3.1.111 run-hunt（做到第 2/6 次操作）：录像里没有「等 借协战 / 其他」的答案（当时画面：协战式神）
```

- `✗` 走法变了，会拦。`△` 操作一样、只有结果文字变了，不拦。
- 改错了：修脚本。
- 有意改的（换了点法、多等一个画面）：PR 说明里加一行 `Replay-Ok: 原因`，重跑检查。
- 只证明流程还照原样走。点的位置准不准、新页面认不认得，录像答不了，看上面两张表和真机。
- 改之前就和录像不同的步骤不比，只报个数。数字大了就补录像，做法见 hgb-private `tools/replays/README.md`。
