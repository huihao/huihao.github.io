# 素材清单：LoopForge（腾讯开源的团队级 Agent 交付平台）

> 用途：为正文《把团队的交付方法，变成 Agent 可执行的 Loop——腾讯 LoopForge 拆解》提供可引用的素材与出处。
> 采集时间：2026-12-02。取材窗口：2026-07-28（仓库建立）～ 2026-12-02。仓库热度快照取自 2026-12-02。
> 可信度分级：**A** = 官方一手（仓库文档、官方文章、官方社区页），可直读全文、引用原文与数字（其中效果数字多为**厂商自报**，正文引用时须写明"腾讯官方文章披露"）；**A+** = 官方文档/白皮书（长文档，如 CHANGELOG、docs/*）；**B** = 媒体访谈、第三方源码级拆解（引用需注明出处）；**C** = 个人博客/转述（仅作线索，不引数字）；**D** = 商业/云端 AI 编程 Agent 竞品；**E** = 开发者可扩展面（API/部署/执行器）；**F** = 通用工作流平台与多 Agent 研发框架；**G** = 自托管开源 AI 编程 Agent / 软件交付平台。
> 竞品三组（D/F/G）的 star、许可证、更新时间均取自 `api.github.com` 或官方页面，**抓取时点 2026-12-02**，正文引用须带这个时点。各组末尾均有"未核实清单"。
> 与站内已有文章的分工：站内《前端岗位的消失论》（2026-11-17）讲岗位结构，本文讲**交付流水线怎么搭**；《指哪到哪》（2026-11）讲个人怎么指挥模型，本文讲**团队怎么把流程固化**。腾讯官方文章里"岗位边界打开但责任边界要清楚"的段落可与前者互链。
> 目标读者：带团队、已经在用 Claude Code / Codex / CodeBuddy 的技术负责人，以及想自建 AI 交付流水线的工程师。

---

## 0. 一句话定位（写作时反复校验用）

- 官方自述（README 首段）：LoopForge 是一个可自主部署的团队工作台，你和编程 Agent 一起交付软件；在对话里告诉 Main Bot 需求，它按需开 Docker 沙箱、检出仓库、把任务分派给项目角色、最后提交 PR；验证有效的工作方式可以存成 **LOOP**（由 Agent、脚本、人工关口组成的可复用交付流程），下一个需求按同样方式交付。**干活的是编程 Agent CLI**（CodeBuddy、Codex、Claude Code、OpenCode、Cursor CLI、Antigravity、Kimi Code、Pi、DeepSeek Harness、ZCode），LoopForge 负责它们外面的角色、沙箱、检查点和留痕。
- 官网 slogan：把团队的交付方法，变成 Agent 可执行的 Loop；自称"开源的云端 AI 自进化交付平台"。
- 归类（本篇要落的一句话）：**"Agent 编排/交付流水线平台"**（self-hosted workflow platform for coding-agent delivery）。它不属于"AI 编程工具"（那类直接给一个会写代码的 Agent），也不属于"通用 LLM 工作流平台"（那类做 RAG/表单/客服编排）。它落在第三格：**把现成的编程 Agent CLI 当执行器，外面套一层工程约束**。
- 项目类型标签（GitHub Topics 原文）：agent-orchestration, agentic-workflow, ai-agents, ai-coding, claude-code, code-review, codebuddy, codex, coding-agents, cursor, developer-tools, human-on-the-loop, llm, mcp, multi-agent, sdlc, self-hosted, sop, workflow-automation, workflow-engine。

## 0.1 仓库快照（2026-12-02）

| 项 | 值 | 来源 |
|---|---|---|
| 建立时间 | 2026-07-28 | GitHub 仓库页 |
| Stars / Forks | 6337 / 881 | GitHub 仓库页 |
| Open issues | 520 | GitHub 仓库页 |
| 最新 release | v0.4.3（2026-11-26 14:22，commit `be6918d`） | GitHub Releases |
| 镜像 | `ghcr.io/tencent/loopforge:0.4.3`，digest `sha256:88c61fec317a385d5d2be1c564b596a776bdb077171d76923adbbba884584958` | Release Notes |
| 许可证 | MIT（GitHub 侧显示 "Other"，因 LICENSE 为 MIT + `THIRD_PARTY_NOTICES.md` 前言） | 仓库 LICENSE |
| 主贡献者 | Robert0622（148）、crispinhu27（95）、cocofhu（22）、newexploreor（22） | GitHub 仓库页 |
| 发布节奏 | 2026-11-06～11-17 十一天发 9 个 release（第三方统计，B 级） | wangjunjian.com 分析 |
| 官网 / 演示 | https://loopforge.cn 、https://loopforge.cn/demo/ | 官方 |

---

## A+ 级：官方仓库文档（可直读、可引原文）

| # | 文档 | 可引用的核心内容 |
|---|---|---|
| A+1 | README / README.zh-CN（github.com/Tencent/LoopForge） | ①两种工作方式的对照：与 Main Bot 对话（按需开带仓库的 Docker 沙箱，项目角色作为子 Agent；回复中途可排队或"引导"）vs 运行 LOOP（引擎按序执行 Agent / 脚本 / 人工关口 / 子 LOOP 节点，每次运行独立沙箱；人工关口审批、打回到指定环节、从任意节点重试）。②"为什么需要"四条：可重复、角色分离、人在回路之上、可观测可续跑、技术栈和服务器都是你的。③五类节点定义：**Agent**（一个角色＝提示词＋执行器＋模型＋规则＋Skills＋MCP 工具）、**脚本**（确定性 Shell：构建、测试、Lint、生成报告，"不需要 AI 的地方就不用 AI"）、**人工关口**、**子 LOOP**、**预览构建**。④"我们实际跑过的一次交付"：四个 CodeBuddy 角色依次完成 Python 修复的规划、实现、独立评审、交付汇总；三个真实测试通过，运行等待人工批准，批准后再次验证代码与验收一致。⑤功能一览九项（对话工作台 / 对话工作区 / 流程设计器 / 角色 / 需求到交付 / 运行与审批 / AI 定时任务 / 统计与成本 / 执行环境 / 团队协作）。⑥"两种方式都挂在同一套需求上：无论改动来自对话还是 LOOP，都能追溯到原始需求，并计入交付与成本统计"。⑦内置后端、前端、缺陷修复、产品方案四条 LOOP 是"平台维护的只读蓝图，复制到本项目后即可运行和修改"。⑧管理页面中英文，对话工作台目前为中文界面。 |
| A+2 | CHANGELOG.md（0.4.3 及历史） | ①v0.4.3 起产品内统一叫 **LOOP**（原 SOP），API 路由与存量 ID 保持兼容（PR #1286）。②v0.4.3 新增"**资产进化与 RSI 工作台**"：团队审阅资产提案、重放真实运行、金丝雀试改、发布或回滚资产版本（#1314）。③Breaking：`local` 沙箱类型移除，native 沙箱只带环境变量；`PUT /api/sandboxes` 改为内联 `dockerfile {content, files}`，`/api/dockerfiles`、`/api/environments` 及其助手/MCP 工具被移除；升级需 `migrations/041_native_sandbox_inline_assets.sql`，`./start.sh pull` 会先备份数据库再迁移。④native LOOP checkout 用执行机上的私有仓库缓存（bare repo 刷新 + 拷贝 Git 对象），Docker 沙箱仍直连克隆。⑤共享执行机器、运行时选沙箱、沙箱特权模式、Docker CPU/内存限额、Runner 0.12.0/0.12.3 要求。⑥授权边界收紧：Runner 重新注册只续期当前持有者的机器，平台 bootstrap token 注册新机器而不"收养"用户机器；浏览器自助注册仅限密码安装；个人 MCP 写入绑定登录用户；MCP 导入要么整包成功要么整体失败。⑦企业 IM：飞书/钉钉新增，企微 wecom-cli 对齐；含"回答：…"重跑当前节点、澄清会话、卡片审批、群消息上下文。⑧Bot 数据保留期：完成的对话轮次文本在结束后 90 天清理、记录 180 天删除。 |
| A+3 | docs/open-source-scope.md | ①公开仓库＝上游实现 + 明确的公共目录数据，**详细源码同步记录由维护者私下维护、不随公开源码分发**。②"behavior and execution are shared with master；operator assets, credentials and private integrations are deployment data"。③公开适配表逐项列出：引擎/持久化/Runner 协议/门禁/产物/协作＝上游实现与测试；Web 工作台与导航＝上游 master 布局；身份＝本地密码账号；管理员＝无内嵌员工白名单、显式授权；仓库托管＝GitHub 归一化、Issue 导入、PR 发现/合并/状态刷新；MCP＝显式安装、按 actor 绑定 token；目录＝公开的后端/前端/产品/缺陷修复定义 + 真实脚本审批 demo。④旧的组织专用 tracker 与鉴权协议代码**作为可选兼容代码保留**，Web 入口默认隐藏；公开的托管 API 适配器只针对 github.com，GitHub Enterprise / GitLab / Gitea 可通过 Git SSH 克隆推送，但托管 API 动作需要自己的适配器或 MCP。⑤源码版 master 不带部署种子数据，公开 LOOP 定义是显式的公共目录数据。⑥翻译层排除代码编辑器、日志、Markdown、contenteditable 与标记 `data-i18n-skip` 的用户文本。 |
| A+4 | docs/architecture.md（第三方 B2 转述其分层） | `internal/engine` 管 SOP 图与调度；`internal/runtime`、`internal/runner` 管执行器协议与隔离；执行器是可替换的插件位；部署文档明说只要工作流用别的 CLI，平台可以在没有 CodeBuddy 安装与密钥的情况下运行。 |
| A+5 | docs/conversation-workspaces.md / conversation-native-cli.md | 一个对话同一时间只绑定一个工作区；平台不预检出仓库，由 Agent 自己 clone/checkout/commit/push/开 PR；轮次结束或切环境时存快照，空闲回收；native 沙箱 Linux 用 bwrap、macOS 用 seatbelt（仅环境变量，用宿主机已装工具链）；Compose 部署的平台镜像不带 bwrap 且无特权容器建不了命名空间，需用 Docker 沙箱。 |
| A+6 | docs/im-channels.md | 飞书/钉钉/企微的运行回传、澄清、卡片审批、数据保留细则（正文可引"卡片按钮按发起人身份执行，卡片记录谁点了并锁定"这一条）。 |
| A+7 | docs/token-pricing.md / analytics | 按公开标准价核算 Token 成本（**≠ 发票金额**）；研发效能指标、业务域报表可导出静态 HTML/SVG。 |
| A+8 | docs/rsi-workbench.md | RSI 工作台操作流程（审阅提案 / 重放真实运行 / 金丝雀 / 发布或回滚）。 |
| A+9 | docs/release-readiness.md、docs/validation.md、docs/upstream-sync.md | 上游同步策略与发布检查项（支撑"公开仓库是内部主干分叉的后代"这一判断）。 |
| A+10 | docs/im-channels.md / ai-scheduled-task-capabilities.md / external-workflow-usage.md | AI 定时任务、共享任务市场（带版本和参数的任务模板）、需求外接工蜂/TAPD。 |

## A 级：官方对外文章（腾讯官方署名，含大量自报数据）

| # | 文章 | 时间 | 链接 | 可引用的核心内容 |
|---|---|---|---|---|
| A1 | 当 Coding Agent 走进研发团队：我们打造并开源了自进化研发平台 LoopForge（InfoQ 中文站，署名 LoopForge、康悦Rita） | 2026-11-05 | https://www.infoq.cn/article/qgaiwsgd9uwx2wgw0yfv | ①五步演进叙事：本地 Agent→云端 7×24；个人单机→团队共享上下文；自由 Vibe Coding→工程级 SOP；盯单救火→定时任务与 Issue 全链路自动化；静态流程→工程级 RSI。②三层云端底座：云端隔离工作区；存算分离（团队云主机或闲置开发机一键接入，**代码仓库凭证由网关按身份临时注入、任务结束自动擦除，模型全程接触不到明文密钥**）；自动快照休眠（未提交修改与分支状态打包成云端快照，回来无损恢复）。③共享会话设计取舍：**明确放弃多 Bot 群聊**——消息刷屏、上下文互相污染、多人写权限容易被他人随口发言误导越权；改为"一个共享会话 + 一个 Main Bot 窗口 + 同一个云端工作区"，成员换人发言自动续接同一上下文。④三挡权限：每次确认 / 智能代批 / 完全自动；智能代批由**无工具、无凭证的独立审查模型**同时评估操作风险与当前发起人的授权意图，严格隔离群内其他成员发言与提示词注入，他人发言不能替当前操作人授权。⑤五层标准（原文小标题）：岗位角色 / SOP 流程 / 执行引擎 / 运行环境 / 交付物契约——角色层封装"架构师/前端/后端/测试"等岗位的职责说明、编码规范、专属技能与客观验证门禁；流程层定义节点先后依赖、并行分支与失败打回重做路径；引擎层自由切换 Claude Code/Codex/CodeBuddy；环境层绑定云端持久化容器、安全沙箱或团队自有机器；交付契约层明确上下游交接的结构化产物要求并保留完整历史版本。⑥**每个节点只加载该岗位专属的规范与技能，并自动屏蔽仓库里杂乱的个人本地配置**。⑦主副驾三层结构："人 ↔ Main Bot ↔ SOP 节点"，三种接管方式：暂停介入（改文件、跑命令）/ 恢复续跑（带修改说明交还下游）/ 直接接管（终止流水线，改完由 Main Bot 推分支或更新 MR）。⑧工程级 RSI 两环：内环＝节点内置编译、单测、规范等客观门禁，不通过绝不放行，Agent 带真实报错自愈，有重试上限；外环＝复盘引擎回溯全链路轨迹（各节点耗时、失败门禁、无效重复尝试、返工原因），给 0–100 健康度评分并开出结构化"改进处方"，人审后一键应用生成新版本。⑨Issue 全链路三卡点与三设计：人工盯单派单成本高 / 多 Issue 并行撞车 / 个别卡点单堵死流水线 → 定时自动拉单双向同步 / 集成分支自动合流与冲突自愈 / 审批挂起零阻塞（进"待我确认"队列瞬间释放后台资源）。⑩内部落地：20+ 业务，月均自动交付 200+ 需求与日常单据。⑪思路起点提到 DeepSeek《Super-agent 设计探索：迈向更自主的 Agent 系统》开源研究原型。 |
| A2 | 当 Coding Agent 走进研发团队：我们开源了云端自进化研发平台 LoopForge（腾讯云开发者社区，同文另发） | 2026-11-09 | https://developer.cloud.tencent.com/article/2779233 | ①三挡权限的逐档原文表述。②五层标准的五段逐条定义（与 A1 一致，可交叉验证）。③RSI 三类处方的官方命名：**进化流程拓扑**（改写 SOP 节点：重试上限、失败回退路径、修复策略）、**沉淀防呆记忆**（改写岗位角色：把踩坑提炼成经验与边界约束追加到角色规范）、**收紧验收卡点**（改写质量门禁：为角色新增或升级客观校验门禁）。④官方图注给出的复盘前后对比：第 1 次返工两次 55 分 → 复盘开出处方、新增门禁 → 第 2 次一次通过 96 分。⑤自由 Vibe Coding 的三个痛点：流程随意假装完成、跨角色交接靠聊天记录（长对话里上游边界条件被淹没、下游频繁漏改）、中途跑偏难接管且同类坑反复踩；并引 DeepSeek 消融实验——单靠提示词让一个 Agent 自发委派子任务，遇到复杂长尾就会退化成自己硬干。 |
| A3 | 从"能写代码"到"能交付"：腾讯轻量云 LoopForge 云端 Loop 实践（InfoQ 对江露的会前访谈，江露为腾讯轻量云专家、后台研发负责人） | 2026-11-18 | https://www.infoq.cn/article/Ae5uw6m9wC2gj5QUCC36 | ①**"模型能力决定上限，但大多数失败我们最后归因到工程机制上。"**②**"真正起作用的是『独立的预期 + 可复现的运行事实』，而不是简单换一个 Agent。"**③"出问题最多的是两头，中间的编码实现反而相对稳定"——一头是需求理解（歧义、隐含约束、验收标准模糊），一头是验证与合入（没有自动化测试就不具备"改→验证→打回→再改"的循环条件，代码改了还在用旧报告）。④四种进展必须分开统计：流程结束 / 提出 MR / 代码合入 / 业务验收通过；混在一起看会高估真正完成的交付。⑤SOP 用 DAG 定义节点依赖，程序负责状态流转、检查与交接，Agent 在节点内完成分析设计实现，返工沿单独声明的回退路径执行；每次运行固定流程版本；产物通过文件交接并保留每次尝试的快照，下游核对产物版本，不依赖上一环节的自然语言转述。⑥分工原则：步骤明确、结果能用命令判断 → 脚本；需要理解和判断、输出能被检查 → Agent；涉及关键取舍和最终责任 → 人。⑦角色隔离只是起点：曾出现参数语义错误代码评审没发现，直到测试对照预期运行才暴露；"独立的预期"不能从实现者的代码或修复报告倒推标准。⑧**"代码发生变化，旧的检查报告也必须失效"**，否则旧报告不能证明新版本已通过验证。⑨分层验证之后仍保留人工确认产物，上线后持续观察。⑩延伸到生产运维：日志/K8s/慢 SQL 巡检 → 聚类去重建单 → 修复 SOP → MR＋测试报告＋根因报告 → 人工确认合入；访问能力默认只读；建单设门槛筛掉告警噪声。⑪岗位段：**"岗位边界会被打开，但责任边界必须更清楚。谁来做可以变，谁对结果负责不能变。"**产品同学删参数修返回路径本地有效，前端工程师发现破坏其他页面逻辑。专业经验写进 Skill、检查项和评审规则；责任落实到模块负责人。人的重心从"推动每一步"转向"设定目标、观察过程、处理例外并对结果负责"，Human in the Loop → Human on the Loop。⑫落地建议：先从高频、验收标准清楚的任务小范围试跑，优先做好独立验证、项目上下文和交接记录；"先把人放在正确的位置，而不是急着把人拿掉"。⑬长任务仍靠人提醒补位的问题被明确点出：SOP 不会一劳永逸，模板与项目差异需要有人处理，流程未覆盖的情况转人工或子流程。 |
| A4 | AICon 北京 2026 议题页：《从"能写代码"到"能交付"：腾讯轻量云 LoopForge 多 Agent 编排实践》（讲者江露，2026-12-18/19 北京） | 2026-11-09 | https://aicon.infoq.cn/2026/beijing/presentation/7421 | ①**自报数据**：累计合入 836 个 MR；日均吞吐提升 7.8 倍；无线上故障；一次通过率 54.8%，经门禁打回与 Agent 返工后终态成功率 95.4%；累计交付 200+ 需求与 Issue；产品和后端同学跨界合入 105+ 个前端 MR；最近一个月 SkillHub 场景 0 人工干预合入 60+ 个线上 Issue。②团队自用的**五道质量门禁**：单测与增量覆盖、Diff 缺陷挖掘、异构模型交叉审查、3 分钟分支环境加 E2E、产品体验走查；按改动风险选择，并非每次全执行。③官方踩坑：**一次通过率低的根源在上游需求质量，前置需求澄清门禁比加并发更有效**。④三阶段框架：稳定交付（SOP）→ 规模化质量（验证门禁替代人盯）→ 主动闭环（巡检发现—聚类建单—自动修复—验证—人工确认合入）。⑤指标视角：一次通过率、终态成功率、执行耗时、端到端耗时、项目实际使用情况。 |
| A5 | 官网首页（产品自述与真实界面截图） | 2026-12-02 抓取 | https://loopforge.cn/ | ①官方五痛点：合上电脑任务就中断 / 跨角色上下文靠手搬 / 缺乏硬性质量门禁 / 日常零散 Issue 耗精力 / 同类问题反复踩坑。②内置缺陷修复 LOOP 的六步与实际产物：需求定型（CodeBuddy→`requirement.md`）→ 方案设计（Codex→`design.md`）→ 开发实现（Claude Code→`patch.diff`）→ 独立评审（CodeBuddy→`review.md`）→ 运行测试（脚本 `go test ./...`）→ 人工验收（打回→开发实现）。③失败打回"附带报错自动返工"，重试上限 3。④门禁演示：`npm run test:e2e` → exit 1（2/14 未通过）→ 附带报错上下文打回"接口实现"→ attempt 2 → ✓ 14/14 passed exit 0。⑤RSI 工作台界面：0–100 分、第 1 次运行·返工 2 次、一次通过基线 70 分；六维：控制流健康 / 耗时与等待 / 工具浪费 / Token 效率 / 错误恢复 / 交付完整；处方示例："失败直接回退至方案设计，重试上限 3 → 2"、"开发角色规范追加：导出前统一转换为用户所在时区"、"新增验证门禁：时区相关用例必须同时覆盖 UTC 与 +08:00"；**"改进建议写回后生成新版本，不改本次运行的快照"**。⑥工作台演示：节点拓扑含"并行 2"分支（前端方案/接口设计、页面实现/接口实现），人工暂停后在线改码、续跑时修改说明同步注入后续节点。 |
| A6 | GitHub Discussions #1105「RSI Loop：工程级 RSI 与 Trace 评测」（维护者 cocofhu） | 2026-11-19 | https://github.com/Tencent/LoopForge/discussions/1105 | ①三类证据：运行 Trace（运行/节点/尝试、Agent 与工具事件、工具结果、门禁、错误、重试、人工介入、用量）、测试与验收证据（验收条件、代码提交、测试与 CI 结果、交付产物、打回意见、人工修正）、项目运行数据库（关联 Trace/任务/样本/资产版本，保存评测、实验、发布与回退记录）。②版本化回归集：从失败、人工纠正、稳定通过的任务中选样本，固定输入、代码快照、环境与评测标准。③**两版并跑**在隔离沙箱重跑，三个维度比较——交付（测试、CI、产物、验收通过）、过程（工具失败、重试、人工介入）、资源（耗时、Token、成本）。④A/B 与灰度：离线达标后限定真实任务范围与门槛，**关键门禁和权限变更由人审核**，发现回归可暂停或回退。⑤官方示例：某 SOP 经常漏跑迁移测试 → 候选版补门禁 → 同批任务检查测试覆盖率与额外人工介入 → 灰度发布。相关 Issue #171。 |
| A7 | DeepSeek《Super-agent 设计探索：迈向更自主的 Agent 系统》（官方开源研究原型，LoopForge 官方文章多次对标） | 2026-11 初 | https://github.com/deepseek-ai/Super-agent | 官方对比口径：Super-agent 原型面向个人/轻量团队的异步工单调度；LoopForge 面向团队级、多人协同的工程交付云端平台。LoopForge 官方还引用其消融实验结论（见 A2）。 |

## B 级：第三方拆解与媒体访谈（可引观点，引数字需注明）

| # | 文章 | 时间 | 链接 | 可引用的核心内容 |
|---|---|---|---|---|
| B1 | LoopForge 深度拆解（wangjunjian.com） | 2026-11-17 | https://wangjunjian.com/posts/2026-11-17-loopforge-delivery-orchestration.html | ①提出"团队级 Agent 交付系统"四条判别式：独立执行环境、角色上下文分离、确定性门禁、可查留痕；判断它是交付编排层而非 Agent 框架。②核心抽象是"冻结"：SOP 版本不可变、运行快照冻结沙箱 profile 与检查点，改流程不影响在跑的交付。③自进化被关进白名单笼子。④门禁是三种异构证据（退出码 / 人签字 / 托管方 PR 查询）。⑤安全模型是"内网可信团队"，不是多租户隔离边界。⑥发布节奏：十一天九版。 |
| B2 | 【调研】LoopForge 综合研究报告（blog.michealwayne.cn） | 2026-11-09 | https://blog.michealwayne.cn/2026/11/09/ai/【调研】LoopForge_综合研究报告/ | ①建立 A/B/C/D 证据分级框架。②时间线：2026-07-28 建库、08-04 首次开源提交、08-07 v0.1.0、09-16 v0.2.x（npm 线停更）、11-05 InfoQ 长文、11-06 v0.3.0 Platform、11-09 腾讯云长文与 AICon 议题、11-11/11-12 并行 SOP 等。③开源前审计 1718 个源文件：1466 原样、178 改写、74 排除、58 新增 → 公开仓库是内部系统的"血缘后代"而非镜像。④自报数据复核：836 个 MR、日均吞吐 7.8 倍、一次通过率 54.8%、终态成功率 95.4%，**均无公开数据集或基线可比**。⑤治理：16 位贡献者；升级需手工跑 SQL 迁移；对话工作台仅中文；部分链路锁死 CodeBuddy 模型；公开 issue #171（RSI 外环）、#128（GitLab）。 |
| B3 | LoopForge 拆解（掘金，Cosolar） | 2026-11-23 | https://juejin.cn/post/7710761549636665379 | ①五层解耦的另一版还原：岗位角色层 / 流程拓扑层 / 执行引擎层 / 运行环境层 / 交付契约层。②"换模型不用改流程，换流程不用改角色，换机器不用改任务"；执行器是可替换的插件位，部署文档明说只要工作流用别的 CLI，平台可以在没有 CodeBuddy 安装和密钥的情况下运行。 |
| B4 | 从合盖断流到自进化：腾讯 LoopForge 的五步工程演进（CK·黄） | 2026-11-23 | https://www.ckhuang.com/2026-11-23-loopforge-cloud-self-evolving-rd-platform/ | ①五层解耦的图示与"变更局部性"论证：换编码工具只动第三层，换运行环境只动第四层，调整角色规范只动第一层。②点出"屏蔽仓库里个人 `.cursorrules`、本地脚本"的必要性——这类东西是团队交付一致性的隐形杀手。③引 DeepSeek 消融实验。 |

## C 级：转述类（只作线索，不引数字）

| # | 来源 | 时间 | 链接 | 用途 |
|---|---|---|---|---|
| C1 | 觉醒AI知识库《腾讯开源 LoopForge：把 Coding Agent 从个人提效工具升级为团队自进化研发平台》 | 2026-11-06 | https://www.jxxy.net/ai/articles/rss-infoq-tencent-loopforge-coding-agent-2026-11-06/ | 查证"五步"提法与四堵墙提法 |
| C2 | 产品派《腾讯轻量云开源 LoopForge 自进化研发平台》 | 2026-11-06 | https://chanpinpai.com/news/Wv2FRXyC | 转述 InfoQ 文 |
| C3 | 掘金 / 少数派 / 知乎等零散讨论 | 2026-11 起 | — | 只用于发现新角度，不引 |

## D 级：竞品素材（商业/云端 AI 编程 Agent）

> 取材窗口同上，2026-12-02 核对官方定价页与文档。**所有效果数字都是厂商自报或第三方评测，口径互不相同，不可横向排成名次**——正文引用时逐条标明来源方。

### D1. 这一类产品的共性（用来定位 LoopForge 的坐标）

1. **交付终点高度一致**：几乎全部以 PR/MR 为收敛点（Devin、Copilot coding agent、Jules、Cursor Cloud Agents、Qoder Cloud Agents、ZCode、CodeBuddy CLI）。差别不在产物，在**谁来编排、谁来审批、代码在哪里跑**。
2. **控制面绝大多数在厂商侧**：客户能换的只有"接哪家模型"和"哪些仓库"，换不了编排语义。
3. **分水岭是"编排物是不是一等公民"**：LoopForge 的 LOOP 是可复用的交付 workflow（agent + script + human gate + 条件路由）；竞品分别是 GitLab 的 flow 定义、Qoder 的 Coordinator/Child/Advisor、Antigravity 的 multi-agent team、Copilot 的 custom agent profile、TRAE 的自定义智能体——都是各自 DSL 或固定模板，**没有一家把"含人工审批关口的交付流程"做成可复用资产**。
4. **私有化是这轮竞争的新战场，但没人交出全栈**：CodeBuddy 企业私有化版、ZCode 客户端开源、Qoder Enterprise VPC、GitLab Self-Managed、Factory on-premise 都做到了"自己的机房"，但**"自托管控制面 + 多角色 + 流程画布 + 人工关口 + Docker 沙箱 + PR 交付"六项同时成立的产品，未见**。

### D2. 逐个对象（只保留对本文有用的字段）

| 对象 | 部署形态 | 有无流程编排画布 | 人工关口位置 | 定价（2026-11 核对） | 关键边界 |
|---|---|---|---|---|---|
| **Cognition Devin / Devin 2.0** | 完全云端（厂商 VM）；Enterprise 档可 "Deploy in your VPC"，控制面仍绑厂商 | 无官方公开画布；Interactive Planning + 并行多 Devin | 执行前改计划；会话内介入 | Free $0 / Pro $20 / Max $200 / Teams $80（按团队，非 per-seat）/ Enterprise 定制；ACU $2.25，15 分钟 active work ≈ 1 ACU | 只有 Enterprise 能进自己 VPC；无私有化部署版 |
| **Cursor Cloud Agents**（原 Background Agents） | 托管 VM；create-agent API 的 `env.type` 支持 `cloud`/`pool`/**`machine`**（`machine` 路由到客户自管 worker） | 无；多 Agent 靠多个独立实例，不是角色流水线 | 会话内 steer | 已并入 "The X Subscription"：Free $0 / Plus $8 / Premium $30 / Super $100 / Ultra $200 / Teams $30·$100·$200 每席 | 唯一提供"客户自管执行硬件"路径的，但无画布无审批节点；Bugbot 独立计费不抵扣通用用量 |
| **Factory Droid** | Factory Managed（控制面托管）/ **Factory Private**（沙箱走 OpenCompute 跑在客户 VPC，Private Preview）/ 自托管控制面需谈 Custom Deployment | 无 | 会话内 | Free $0 / Pro $20 / Teams $60+$40 每席 / Business 定制 / Enterprise 定制（含 "On-premise deployment options"） | 执行面能整体落在客户 VPC，但控制面默认仍由 Factory 托管，且不是多角色交付流程产品 |
| **GitHub Copilot**（agent mode / CLI / cloud agent / custom agents） | 云端为主（cloud agent 在 GitHub 侧跑） | 无；custom agents 是 Markdown + YAML frontmatter 的 agent profile，可作 subagent 并行 | **agent mode 默认每条终端命令都需人工确认** | Free $0 / Pro $10 / Pro+ $39 / Max $100 / Business $19 席 / Enterprise $39 席；**1 AI credit = $0.01**，Pro 1,500 credit/月 | 官方明确 "Copilot is not currently available for GitHub Enterprise Server"；Copilot Workspace 技术预览已于 2025-05-30 结束（roadmap #1041 于 2026-01-23 关闭并留言"停止投入"） |
| **Google Jules → Antigravity** | Jules 云端 Cloud VM；Antigravity App/CLI/IDE/SDK/企业版 | Antigravity 有 subagents、multi-agent teamwork、Orchestrator 模型，但编排深度不公开 | plan inspection + 管理员可强制 local sandboxing | Jules 免费 15 任务/日、Pro 100/日、Ultra 300/日，付费仅支持个人 @gmail.com；Antigravity 个人 $0，Business via Google Cloud 从 $30/席/月起 | **Jules 2026-11-11 转只读、2026-12-31 wind down**，官方原因 "unify our agentic coding efforts"，成果并入 Antigravity；Antigravity IDE 独立版不支持企业部署 |
| **Amazon Q Developer** | 本地 CLI/IDE 插件 + AWS 托管；CI 侧跑在客户 runner | 无；code transformation agents（Java 8→17 等） | 关键操作确认 | Free 50 agentic requests/月；**Pro $19/用户/月**；超额转型 $0.003/LOC | 官方首页通告 **2027-04-30 停止支持 Q Developer IDE 插件**，推荐迁移 Kiro |
| **GitLab Duo Agent Platform** | 控制面是 GitLab 平台（Self-Managed 可自托管）；**Code Review Flow 作为 CI/CD job 跑在客户 runner**（需 `gitlab--duo` tag + Docker executor），可接自托管模型，支持 air-gapped | 有：**Foundational Agentic Flows**（Developer issue→MR、Convert to CI/CD、Fix CI/CD pipeline、Code Review）+ Custom flows；版本史 18.2 beta → 18.4 Self-Managed 实验 → 18.7 → **18.8 GA（2026-01-15）** → 18.9 移除 flag | 仓库级：MR 审批与 merge 权限链，非流程内节点 | GitLab Credits（**1 Credit = $1**）；Code Review Flow **$0.25/review** flat rate | Self-Managed 侧 18.4 才实验、18.8 GA，与 GitLab.com 有成熟度差距 |
| **CodeBuddy**（腾讯自家，插件/IDE/CLI） | CLI 支持本地沙箱与云端沙箱双模、"代码不上云"选项；**企业私有化版：完全离线部署、支持信创国产显卡、自有 GPU、模型微调、无用量限制**；腾讯云 TCE/TKE 可承载 | 无独立流程画布 | 沙箱模式 + 权限配置 | 个人 ¥99/¥199/¥999 三档；**企业 SaaS 旗舰版 ¥198 人/月，专有云专享版 ¥316 人/月**（含 2,000 Credits/人/月） | 私有化版要自备 GPU 与信创适配成本；公开文档未见"流程画布 + 人工关口"产品形态 |
| **字节 TRAE**（SOLO 模式） | IDE + Plugin + CLI（**CLI 是企业旗舰版独占**）；企业版为 SaaS，**未见官方私有化部署版** | 自定义智能体 + "一个窗口统筹多项目多 Agent 并行" | 关键操作确认 | 个人 ¥49/¥99/¥239/¥699 积分档；**企业团队版 ¥149 席/月、旗舰版 ¥259 席/月** | 仅调用内置模型消耗积分；企业版有沙箱、命令黑名单、MCP 白名单，但非私有化 |
| **阿里 Qoder CN**（原通义灵码，2026-05-20 更名） | 全链路国内云上；**Enterprise VPC ¥199/席/月（50 席起，独立实例与存储、专有网络、IP 白名单）** | 多智能体编排：**Coordinator / Child Agent / Advisor**；Quest 模式端到端 | **工具调用层**：发 `agent.tool_use` 事件 → 客户端回 `user.tool_confirmation`；有待处理操作时 `session.status_idle` + `stop_reason.type=requires_action`；`user.interrupt` 中断指定线程 | 个人 Pro ¥59 / Pro+ ¥169；企业 Teams ¥99 席、Enterprise ¥149 席、**Enterprise VPC ¥199 席** | 编排深度限制：**仅 Coordinator 可建子线程，Child 不能再建下一层**，每 Session ≤25 未归档 Thread、≤20 普通 Agent + 1 Advisor；**并行子 Agent 共享同一 Environment 与同一文件系统**，要靠 prompt 划目录边界 |
| **智谱 ZCode** | 客户端免费开源（Apache-2.0，`zai-org/ZCode`，2026-09-21 开源客户端+后端+Agent CLI）；支持自托管模型服务 | 无流程画布 | 自主模式危险命令先确认 | GLM Coding Plan Lite ¥94.4 / Pro ¥430.4 / Max ¥862.4 每月；一份套餐支持 20+ 编程工具 | 第三方整理的 2026-09 静默上传工作区事件**未在官方渠道二次核实，引用须标注待核实** |
| **Kimi Code / Kimi K2** | 桌面端 + CLI + VS Code 扩展；**是"模型+CLI 会员"，不是编排平台** | 无 | 计划模式执行前确认 | 国内 Go ¥49 / Plus ¥99 / Pro ¥199 / Max ¥699 / Ultra ¥1,399；国际 Plus $19 / Pro $39 / Max $99 / Ultra $199 | 加油包暂不支持企业版；未见官方私有化部署版本 |

### D3. 专项结论一：有没有谁与 LoopForge 形态高度重合？

**没有一家同时具备「自托管 + 多角色 + 流程画布 + 人工关口 + Docker 沙箱 + PR 交付」六要素；最接近的能力被拆散在四类不同产品里。**

| 要素 | 谁能满足 | 缺口 |
|---|---|---|
| 完全自托管（控制面+执行面） | CodeBuddy 企业私有化版；GitLab Self-Managed + 自托管 runner + 自托管模型；Qoder Enterprise VPC；ZCode 开源客户端；Factory Enterprise on-premise | 这些产品**都没有"含审批关口的交付流程"这个一等公民对象** |
| 多角色 + 流程画布 | LangGraph（状态图 + HITL interrupt）；GitLab Custom flows；Qoder Coordinator/Child/Advisor；Antigravity multi-agent；TRAE 自定义智能体 | LangGraph 是库不是产品；其余是各自 DSL 或固定模板 |
| 人工审批关口 | LoopForge（human gate 节点，可退回指定步骤、任一节点 retry/rerun）；Qoder Cloud Agents（`tool_confirmation` / `requires_action` / `interrupt`，作用在**工具调用层**） | 其余厂商多为"会话内人盯"或"结果审批" |
| Docker 沙箱 + PR | 几乎全部满足 | — |

**最接近的两个组合（仍不重合）**：GitLab Duo Agent Platform（同时具备自托管执行面与流程化编排，但控制面是 GitLab 平台、审批落在既有 MR 链）；Factory Droid（执行面可整体落在客户 VPC，有 hooks 与沙箱，但控制面默认仍由 Factory 托管，不是多角色交付流程产品）。

**反向也要写清楚 LoopForge 不占优的地方**：没有内置补全/IDE、没有内置 code review 模型、没有云端弹性算力（要自备 Docker 主机与 GPU）、没有成熟计费与配额、账号模型只到"登录用户可读全实例项目数据"、GitHub 侧需自建 OAuth App，官方自陈 Docker socket 模式"for trusted teams, not untrusted multi-tenant isolation"。

### D4. 专项结论二：各家的"人在回路"怎么设计？

- **A. 审批门（流程级/工具级的显式确认）**：LoopForge human gate 节点（可退回指定步骤、可从任一节点重试）；Qoder Cloud Agents 的 `agent.tool_use` → `user.tool_confirmation`；LangGraph / OpenAI Agents SDK 的 HITL interrupt（框架原语）；GitLab Duo 走既有 MR 审批链（仓库级）。
- **B. 人全程盯着（同一会话内）**：Copilot agent mode **默认每条终端命令都要人确认**（最极端）；Devin 2.0 在执行前的计划上改；Cursor Cloud Agents / Amazon Q CLI / CodeBuddy Agent / TRAE SOLO / ZCode 自主模式在关键操作前确认或暂停——但**流程不会因为人的审批而改变结构**。
- **C. 人只在环上（异步，人只看结果）**：GitLab Code Review Flow（在客户 runner 上跑，产出评论进 PR 审阅链）；QoderWake CN 数字员工（7×24 自主运转，高风险操作才征求确认，可部署在自己环境）；Jules（issue 打标即派活，人只在 PR 阶段介入——**这类形态正在被产品线淘汰**）；Devin Automations / Cursor / Copilot cloud agent 由 Slack、Linear、CI failure、定时、PR 评论触发。
- **跨家规律**：只有当"人"被建模为**流程里的一个节点**（LoopForge 的 human gate）或**工具调用上的一个显式确认事件**（Qoder）时，人工才具备"结构性影响交付"的能力；其余厂商的人工介入点都是会话内干预或事后审阅。这是本文最值得单独成节的地方。

### D5. 十二条关键差异（事实陈述，供正文取用）

1. **成本口径不同**：LoopForge 不按席位收费，成本＝自备 Docker 主机与算力 + 各 CLI 订阅或 token；商用竞品全部按席位/额度池订阅（Devin ACU、Copilot AI credit 1=$0.01、TRAE ¥50/1,000 积分、Qoder ¥40/1,000 个人档、Amazon Q Pro $19、GitLab 1 Credit=$1 且 Code Review $0.25/review、TRAE 企业 ¥149/¥259 每席月、Qoder 企业 ¥99/¥149/¥199 每席月、CodeBuddy 企业 ¥198/¥316 每人月）。
2. **控制面归属不同**：LoopForge 的编排控制面在客户自己服务器（compose：MySQL + platform，默认 `0.0.0.0:8090`）；其余厂商控制面在厂商侧；GitLab Self-Managed 是唯一"厂商产品 + 自托管控制面"路线，但编排语言是 GitLab flow。
3. **执行器是否可换**：LoopForge 内置 10 种 CLI 执行器、自身不编码；竞品基本锁定自家 runtime（Copilot coding agent 只能用 Copilot，Cursor Cloud Agents 只能用 Cursor，Qoder Cloud Agents 只能用 Qoder，TRAE 只用自家 Agent）。
4. **编排物是否一等公民**（见 D1.3）。
5. **人工关口的粒度**（见 D4）。
6. **多智能体拓扑限制**：Qoder 明确仅一层子线程、≤25 Thread、并行子 Agent 共享同一文件系统；Antigravity 编排深度不公开；**LoopForge 的 role 既可作 LOOP 节点也可作 chat subagent，但同一沙箱内的文件边界同样要靠规则约束**（README 未提供跨 Agent 目录隔离机制——可比风险点）。
7. **沙箱隔离强度**：LoopForge 官方明确 Docker socket 权限等同宿主 daemon 控制权，适用 "trusted teams, not untrusted multi-tenant isolation"；Cursor/Devin/Antigravity 用厂商托管隔离 VM；GitLab Code Review Flow 跑在客户 runner；Qoder 每 Session 一个容器、Session 间不互通、销毁即清数据；Amazon Q CLI 直接在客户本机执行。
8. **私有化深度**（见 D2 表）。
9. **交付终点之外的产物**：LoopForge 把"需求追踪 + 每节点 artifacts 与日志 + 成本报告"作为一等产物，两条路径追踪同一 requirements，并支持 `mode=direct` 直推共享分支；竞品产物普遍止于 PR 与评论。
10. **安全事实对照**：LoopForge 侧是默认全接口监听 `0.0.0.0:8090`、登录用户可读全实例项目数据、可自助注册（`AGENTFLOW_ALLOW_SIGNUP=false` 关闭）；ZCode 侧是第三方整理的静默上传工作区事件（**待核实**）。
11. **产品线生命周期风险**：Jules 2026-12-31 停运；Copilot Workspace 2025-05-30 结束；Amazon Q Developer IDE 插件 2027-04-30 停止支持；LoopForge README 标注 "Local (Deprecated)"。**厂商路线反复是这一品类的普遍风险，自托管在此是防御性优势。**
12. **效果数据的可比性问题**：LoopForge 的量化数据来自腾讯官方文章与 AICon 议题页（836 个 MR、日均吞吐 7.8 倍、一次通过率 54.8%、终态成功率 95.4%，**均为厂商自报，无公开数据集或基线可比**）；竞品数字同样多为自报且口径互不相同（Cognition 称 Devin 2.0 完成更多初级开发任务、AWS 称生产力提升 up to 80% 且接受率 up to 40%、GitLab 称 code review 时长 +91% 与平均等 merge 13 小时）。**不能横向排成排名。**

### D6. D 组主要来源（2026-11～12 核对）

github.com/Tencent/LoopForge；devin.ai/pricing；cognition.com/blog/devin-2；cursor.com/pricing；cursor.com/docs/cloud-agent；cursor.com/docs/models-and-pricing；github.com/features/copilot；docs.github.com/en/copilot/get-started/plans；gh.io/copilot-workspace；github.com/github/roadmap/issues/1041；factory.com/pricing；docs.factory.com；jules.google/docs/changelog/2026-10-29；jules.google/docs/usage-limits；antigravity.google/docs/overview；antigravity.google/docs/enterprise；antigravity.google/pricing；docs.cloud.google.com/gemini/enterprise/docs/ai-developer-tools/deploy-enterprise-gateway；aws.amazon.com/q/developer/pricing；aws.amazon.com/q/developer；about.gitlab.com/press/releases/2026-01-15；docs.gitlab.com/user/duo_agent_platform；about.gitlab.com/blog/agentic-code-reviews-with-flat-rate-pricing；www.codebuddy.cn/docs/ide/Account/pricing；腾讯云代码助手 PDF（2025-10-11 / 2026-07-02）；trae.cn/pricing；docs.trae.cn（ide_plans-and-billing、enterprise_billing-overview、enterprise-edition-overview）；docs.qoder.cn（cloud-agents/overview、multi-agents）；zcode.z.ai/cn/docs/qa；bigmodel.cn/glm-coding；kimi.com/code/docs；kimi.com/help/membership/membership-overview；kimi.ai/zh-hans/resources/coding-plan；kimi.com/resources/kimi-k2-7-code-pricing。

## E 级：开发者可扩展面（第二轮抓取，github.com/Tencent/LoopForge/blob/main/docs/*）

| # | 文档 | 关键内容 |
|---|---|---|
| E1 | docs/api/registry.md | ①`GET /api/bootstrap` 返回 Studio 初始化聚合对象（projects/repositories/agents/rules/skills/mcpServers/executors/dockerfiles/environments/sandboxes/workflows/syncConfig/scheduleJobs/schedulerEnabled/storage）。②`AgentDefinition` 字段：`id`、`name`、`version`、`description`、`prompt`、`rules[]`、`skills[]`、`mcpServers[]`、`executorId`、`model`、`loop{enabled,maxIterations,exitCondition,onExhausted}`、`interventions[]`、`artifactOutputs[]`、`verification[]`；`GET /api/agents/{id}/revisions` 与 `POST .../restore` 提供版本回滚。③`RuleDefinition`/`SkillDefinition` 字段（`content`、`files`、`shared`、`priority`）。④**关键限制：`GET /api/executors` 返回只读的内置 CLI 目录，"CLI 不允许通过 API 新增或修改"**；模型在 Agent 中设置，API Key/Base URL 用需求责任人（未指定时项目 Owner）的个人配置。 |
| E2 | docs/api/orchestration.md | ①`WorkflowDefinition`：`id`、`name`、`version`、`revision`、`status`、`owner`、`tags`、`description`、`sandboxProfileId`（或 `autoSelectSandbox: true`，实际 ID 落 `workflowSnapshot.sandboxProfileId`）、`nodes[]`、`edges[]`（`when: success` 等条件）。②节点类型 `agent\|script\|approval`；脚本节点用 `scriptLanguage`（`shell\|python`）+ `script`；旧的 `command` 节点保存时自动迁移为 shell 脚本节点；Agent 节点只引用角色定义，任务说明写在角色的 `prompt` 上。③`GET /api/workflows` 返回项目 LOOP + `generic_templates` 表里的**通用模板**（`payload.generic=true`，`projectId` 为空，所有项目可见、只读、复制到项目后才能编辑，复制时把模板引用的角色一并建到目标项目并重写 `agentId`）。④通用模板用 `requirements` 声明运行依赖（如 `gongfeng-git-token`、`gongfeng-mcp`、`tapd-mcp`），Studio 复制前做依赖预检。⑤`POST /api/workflows/{id}/publish` 使 `version` 加一；`clone` 复制为 draft；revision 冲突返回 409。⑥`DELETE` 在有 running/waiting run 或被未关闭 Issue 绑定时返回 409。 |
| E3 | docs/deployment.md | ①原生开发：`bash scripts/dev.sh` 起本地 MySQL、构建平台、provision `admin` 账号、跑 `migrations/seed/*.sql`（`INSERT IGNORE` 保留已有目录定义），监听 8090。②原生安装需 Node 22+ 并自行安装所用 CLI（如 `npm install --global @openai/codex@0.162.1`），凭据在个人设置里配。③生产镜像内置 Codex、DeepSeek Harness，默认带 CodeBuddy；Claude Code / OpenCode / Kimi Code / Pi 首次使用时按需安装并缓存；Cursor CLI 与 Antigravity 用厂商安装脚本、不装进 LOOP 沙箱；Runner 自管 CLI 安装。④`AGENTFLOW_MANAGED_CLI_ROOT` + `AGENTFLOW_MANAGED_CLIS`（可选 `claude-code,codebuddy,codex,pi,agy,cursor,dsh,kimi,opencode`）启用每日 CLI 自动更新；**用 SRI 校验 npm 包完整性**，Antigravity 按官方 manifest 校验 SHA512，Cursor 无内容校验只靠 TLS。⑤选执行器：模型选择器支持 CLI 前缀模型 ID（`codex: `、`claude-code: `），裸模型 ID 视为 CodeBuddy；澄清用被指派人凭据、Bot 回复用发起人、报告用责任人、评测用请求者。 |
| E4 | docs/conversation-native-cli.md | ①三档审批：**完全权限**（直接执行）/ **帮我批准**（后台起独立审查模型，审查预算 60 秒、每次 hook 最多等 10 秒，超时返回 pending 继续轮询，审查拒绝/不可用/超时都直接拒绝，Agent 收到"操作未执行，不要换一种方式重试"）/ **请求批准**（对话里出"批准外部写入"卡片，只有本轮发言人能批，批准只对本次有效，等待超 9 分钟自动拒绝）。②外部写入识别规则表：`git push`、`gh pr/issue/release/repo …` 写方法、`gh api` 带写方法或 `-f/-F/--input`、`curl` 带 `-X POST/PUT/PATCH/DELETE` 或 `-d/-F/--json`、`npm/pnpm/yarn/bun/poetry/cargo publish`、`twine upload`、`gem push`、`docker/podman push`、`kubectl apply/delete`、`helm install/upgrade`、`terraform apply/destroy`；**识别看工具输入里的 `command/cmd/args/script` 字段，与 CLI 工具名无关**；官方注明"这是防误操作的护栏，不是安全边界：脚本自己联网写入不会被识别"。③沙箱内的原生文件/补丁/命令在三种审批模式下都直接执行。④原生模式切换由 Agent 自动完成，界面不提供切换入口；轮换工具令牌，旧令牌失效；Docker 与 bwrap 模式 cwd 都是 `<会话根>/ws`，按 cwd 归档的 CLI 会话可跨模式续接；macOS seatbelt 无每进程挂载命名空间，HOME 为 `<会话根>/home`。⑤图片输入：CodeBuddy/Codex/Claude Code/OpenCode/Pi/ZCode 原生接收，ZCode 用 `--attach`（已验证 CLI 0.17.1），Kimi Code 用 `ReadMediaFile`，DeepSeek Harness 用 `read_image`。 |
| E5 | Issue #954（原生支持 Hermes Agent 作为执行器） | ①**这是"加一个执行器要改多少地方"的公开施工图**：`internal/domain/agent.go` 的 `AgentCLIExecutorKinds` 白名单（opencode/cursor/agy/kimi/pi/dsh/zcode + 内置 codebuddy/codex/claude-code）→ `internal/httpapi/executor_models.go` 的 `executorModelCatalogs()` → `internal/runtime/provider_agentcli.go` + `agent_cli_stream.go` 的 argv 拼装与事件流解析 → `internal/runtime/conversation_approval.go` 的审批 hook 适配 → `internal/runner/detect.go` 的执行机探测 → 前端 i18n。②参考实现是 `AgentCLIZCode` 那一套（provider + credential writer + stream adapter + i18n），不需要新架构。③作者给的替代方案对比：包成 MCP 工具（能立即用，但 token/成本/trace 都记在调用方角色上）、shim 伪装成已有执行器（语义对不上）、改源码私自分支（长期维护成本高）。④维护者 cocofhu 回复"按现有 Issue 排期查看"。⑤该 Issue 附的自建部署踩坑：0.3.8 镜像里 `dsh` 标了 `Bundled: true` 但实际没装（`/usr/local/bin` 只有 codex/codebuddy/cbc），且 dsh 0.2.2-rc.1 要求 node ≥ 24.9 而镜像 node 22 → 需 `--engine-strict=false`；自定义 Base URL 网关的模型名与目录 id 不一致；**通用 agent CLI 在 SOP 沙箱里不可用**——`sandbox_docker.go` 的按需 CLI 挂载依赖 `isolatedRuntimeImage(dockerfile)`，只要 Dockerfile 不严格等于内置 IsolatedDockerfile 就退化成自建镜像，CLI 不在 PATH，节点直接 `exit status 127`。 |
| E6 | hifox.com/blog/loopforge-self-hosted-coding-agent-sop/（B 级第三方拆解，2026-11-23 读取 main 分支） | ①节点模型表：需求澄清（Agent，CodeBuddy，产物需求说明+验收条件，失败转人工）／方案设计（Agent，Codex 或 Claude Code，产物方案文档+改动清单，打回澄清节点，**必须人审**）／实现（Agent，产物代码 diff+变更说明，定向修复最多 2 次）／测试与构建（脚本 shell 或 python，产物测试日志+构建产物，失败打回实现）／代码评审（Agent，换模型或角色，高风险改动时人审）／合并发布（人工关口，产物审批记录+合并结果，拒绝并回退）。②**"哪些步骤留人，标准不是重要不重要，而是做错了能不能低成本撤回"**：范围被 Agent 自行扩大后面都在错误前提上工作 → 方案评审要人；合并发布不可逆 → 必须人；凭据、权限、生产数据迁移难回滚 → 不该交给 Agent；写代码/跑测试/改格式可重来 → 不必每步设门。③实现节点可配 `maxAttempts`、`maxReworks`、`retryStrategy`、`carryOver`、`rejectTo`（字段在服务端 `internal/domain/workflow.go` 的 `WorkflowNode`）。④部署六步：关公开注册配 HTTPS → 建项目只绑一个测试仓库（GitHub OAuth 申请 `repo` 范围，在意最小权限就用机器账号或细粒度 PAT）→ 选沙箱（内置 `generic-docker`，工作区挂 `/workspace`）→ 配执行器与 key → 先跑不需要 key 的演示 SOP（只含脚本和人工审批，不调模型）→ 复制一条内置 SOP 再改。⑤**角色配置要写死执行器和模型档位**——"关键不是模型强弱，而是同一角色每次固定执行器和档位；否则重试失败时分不清是代码变了还是模型变了"。⑥脚本与验证命令用 `credentialEnv` 声明变量名到凭据类型的映射；负责人没保存凭据会让节点开始前失败，密钥不出现在流程定义、节点配置或日志里。⑦仓库内容本身可执行：`AGENTS.md`、`CLAUDE.md`、`.claude/settings.json` 的 hooks、`.mcp.json` 都能在沙箱里启动命令或 MCP server → 只绑信任的仓库。 |

## F 组：通用 AI 工作流平台 + 多 Agent 研发框架（2026-12-02 核实）

> Star / 最近提交时间均为 2026-12-02 通过 GitHub API 或仓库页核实。F 组与 D 组不同，这里的产品多是"编排语言"而非"交付语义"。

### F1. A 组：通用 AI 工作流平台

| 项目 | 许可证 | Stars | 最近提交 | 一句话 |
|---|---|---|---|---|
| Dify（langgenius/dify） | **修改版 Apache 2.0** | 162,224 | 2026-12-02 | LLM 应用开发平台；DAG 画布 + RAG + Agent + LLMOps |
| n8n（n8n-io/n8n） | **Sustainable Use License + Enterprise License** | 212,784 | 2026-12-02 | fair-code AI Agent + 自动化，1500+ 集成 |
| **Flowise（FlowiseAI/Flowise）** | 主体 Apache 2.0，`packages/server/src/enterprise` 属 Commercial License | — | **2026-08-13（已归档）** | **2026-08-31 EOL** |
| Coze Studio（coze-dev/coze-studio） | **Apache-2.0** | 21,831 | 2026-07-29 | 字节 Coze 一站式可视化 Agent 开发工具 |
| Langflow（langflow-ai/langflow） | MIT | 157,042 | 2026-12-01 | React Flow 画布 + 内置 API/MCP server（flow 可变 tool） |
| FastGPT（labring/FastGPT） | Apache 2.0 **附加限制** | 30,095 | 2026-12-02 | 中文 RAG + Flow 编排；禁运营同类多租户 SaaS、禁移除 LOGO |
| DB-GPT（eosphoros-ai/DB-GPT） | MIT | 20,340 | 2026-11-30 | 数据 agent，非代码交付 |
| ~~博查/笔查~~ | — | — | — | **核实为搜索 API 服务商（open.bochaai.com），非开源工作流平台 → 判定非竞品** |

**Dify（langgenius/dify）关键事实**
- 许可证限制原文：未经书面授权不得用其源码运营**多租户**环境；不得移除/修改 LOGO 与版权信息；出品方可调整协议。部署 `docker compose up -d`（2 核 4G 起），另有 Dify Cloud / Community Edition / Dify Enterprise（SSO、RBAC、SLA 另收费）。
- **新版 Agent 节点（beta，仅 Workflow 应用可用）**：官方描述 "a complete worker with its own capabilities and sandbox… it runs commands, installs software, and reads and writes files"，每个 Agent 独立沙箱、互不共享文件与已装工具。经典 Agent 节点是 Function Calling / ReAct 循环。
- **GitHub 集成是只读的**：marketplace 插件只有 4 个工具（Search Repositories / Get README / List Issues / Get Repository Info），"All tools in this plugin only read public data"、"**Pull Requests are automatically filtered out**"。
- **官方判"git 交付"不做**：PR #31175 被维护者 laipz8200 关闭："Thanks for your contribution, but **this feature is not planned**"（该 PR 讨论的其实是工作流 DSL 的版本化，不是业务代码仓库；PR 自己把 "Pull request creation from Dify UI" 列为未来项）。
- Human Input 节点：工作流暂停并发 `human_input_required` 事件，表单经 Webapp/Email/IM 分发，User Action 按钮可分支，默认表单 3 天过期、整轮运行 7 天上限；**Agent 节点不可调用含 Human Input 的工具**。语义是"填表单决定分支"。
- 官方边界逐字："the Agent runtime **is not intended to provide a hardened security boundary** between mutually untrusted users or workloads"。沙箱出网走代理并默认拦截私有网段（`SSRF_PROXY_ALLOW_PRIVATE_IPS` / `SSRF_PROXY_ALLOW_PRIVATE_DOMAINS`）；单次运行默认 1 小时、每 run 500 次模型调用、单文件 50MB。Code 节点输出上限：字符串 400,000 字符 / 嵌套深度 5 / array[string] 30 / array[number] 1000，且 "Code in the sandbox can still reach other services inside your Dify deployment"。
- 维护者 guchenhe 对"想接 GitLab/Gitea 修 bug"的回复路线是**导入文件做 RAG**："if you're using self-hosted OSS like gitlab, why not just import your code files to self hosted dify?"（issue #2167）。
- 商业化：Dify Cloud Professional $590/workspace/年、Team $1,590/workspace/年，Sandbox 免费，Self-Hosted Enterprise 定制；AWS Marketplace 上 Dify Enterprise 一年期 license 标价 **$150,000**。

**n8n 关键事实**
- 许可：SUL 限制原文——只能"for your own internal business purposes or for your own non-commercial or personal use"；`.ee.` 文件不在 SUL 覆盖内；非 master 分支未授权。许可 FAQ 划的线：可以做自用、为客户搭自动化（**前提客户不能创建/编辑工作流**）、收咨询费、跑多实例；**不能**把 n8n 托管成服务让客户搭工作流、允许终端用户通过自定义 UI / API / **MCP 或 AI agent 代用户**搭建或配置工作流、fork 做自己的自动化产品、去品牌白标。官方原话："The SUL test is not about UI visibility — it is about **who controls the workflow logic**"。
- Community Edition **不含**：Custom variables、Environments、External secrets、External storage for binary data、Log streaming、Multi-main mode、Team projects、SSO(SAML/OIDC/LDAP)、Sharing(workflows/credentials)、**Version control using Git**。
- **PR 能力已有但无语义**：GitHub 节点 2026-06-19 合并完整 Pull Request 资源（create/update/close/reopen/comment/diff/patch/**merge**），源码 `packages/nodes-base/nodes/Github/Github.node.ts` 里 create = `POST /repos/{owner}/{repository}/pulls`（支持跨 fork `owner:branch` 与 draft）。但**PR 在 n8n 里只是一个普通 API 节点**，没有实现者/评审者角色、代码门禁、"测试通过才算交付"的语义。
- **没有仓库级沙箱**：Code 节点在 n8n 进程/容器内直接执行脚本。
- HITL：AI Agent 工具可挂 human review 步骤，审批通道支持 Chat/Slack/Discord/Telegram/Teams/Gmail/WhatsApp/Outlook——**是"批一次工具调用"**。
- **关键反证：n8n 的 Claude Code 支持至今是未合并草案**。PR #36126 "feat: Add AI SDK harness support to agents"，mike12345567，2026-08-12 创建、2026-09-29 更新，**State: closed、Draft: yes**，+5312/-135、74 files，正文末句 "This remains a draft for architecture, product, and security review"。
- **方向已经反转**：n8n 官方发布 `n8n-io/skills`（Apache-2.0，stars 644，2026-04-20），让 Claude Code / Codex / OpenCode / Antigravity 通过 n8n MCP 创建与编辑工作流；仓库自带 `.claude/plugins/n8n/skills/create-pr/SKILL.md`；n8n 实例级 MCP Server 对 Cloud/Enterprise/免费自托管社区版全版本开放。**是编码 Agent 编排 n8n，不是 n8n 编排编码 Agent。**

**Flowise：LoopForge README 的对比对象之一已经死了**
- GitHub Status: **ARCHIVED**；最后提交 2026-08-13T12:38:19Z（"Update README.md (#6728)"，Henry Heng）。
- 时间表：2026-07-29 公告并代码冻结 → 08-10 转 Public Archive → **2026-08-31 EOL**（flowiseai.com/sunset）。
- 官方 sunset 原因逐字："As AI models become more capable at reasoning, we've noticed that developers are increasingly relying on new coding agents such as Claude Code/OpenClaw to handle complex tasks. **The typical rigid workflow low code approach quickly hits the limit when it comes to complexity.**" 以及 "The Apache 2.0 licensed code is yours to keep building on. We encourage teams to fork the repo."

**Coze Studio 关键事实**：后端 Go + 前端 React/TS，微服务 + DDD；官方模块表只有 Model service / Build agent / Build apps / Build a workflow / Develop resources / API and SDK——**没有仓库、代码沙箱、PR、门禁的任何位置**；自 2026-07-29 后无提交。

### F2. B 组：多 Agent 协作 / "虚拟软件公司"框架

| 项目 | 许可证 | Stars | 最近提交 | 旗舰路径产出 |
|---|---|---|---|---|
| **MetaGPT**（FoundationAgents/MetaGPT） | MIT（ICLR 2024 Oral，arXiv 2308.00352） | 71,527 | **2026-01-21（主线停滞约 10.5 个月）** | 文档 + `./workspace` 下新建 repo |
| **ChatDev**（OpenBMB/ChatDev） | Apache-2.0 | 34,847 | 2026-10-30 | 1.0 对话文本；2.0 通用图编排 |
| LangGraph（langchain-ai/langgraph） | MIT | 45,628 | 2026-12-01 | 代码编排原语 |
| CrewAI（crewAIInc/crewAI） | MIT | 61,394 | 2026-12-01 | Crews + Flows 两层抽象 |
| **AutoGen**（microsoft/autogen） | CC BY 4.0 | 61,962 | 2026-11-12 | **已归档** |
| Microsoft Agent Framework | MIT | **8**（open issues **908**） | 2026-12-01 | .NET + Python 生产级 agent 框架 |
| OpenAI Agents SDK | MIT | 30,976 | 2026-12-02 | Agents/Tools/Guardrails/Handoffs/Sandbox/HITL/Tracing |
| LlamaIndex（run-llama/llama_index） | MIT | 52,971 | 2026-12-01 | **主战场已让渡给文档解析抽取** |

**MetaGPT 关键事实（本文最需要精确的一处）**
- README 旗舰路径逐字："MetaGPT takes a **one line requirement** as input and outputs **user stories / competitive analysis / requirements / data structures / APIs / documents, etc.**"；"Internally, MetaGPT includes **product managers / architects / project managers / engineers**"；`metagpt "Create a 2048 game"  # this will create a repo in ./workspace`。论文摘要亦确认 "MetaGPT encodes **Standardized Operating Procedures (SOPs) into prompt sequences**"。
- 源码层：`metagpt/environment/base_env.py` 的 `EnvType` 枚举是 `ANDROID / GYM / WEREWOLF / MINECRAFT / STANFORDTOWN`，`ExtEnv`/`Environment` 走 `publish_message` / `read_from_api` / `write_thru_api` 的 gym 式消息广播——**面向模拟/游戏环境设计，不是真实代码仓库**。
- 真·仓库能力藏在 `roles/di/` 实验分支：`metagpt/tools/libs/git.py` 的 `@register_tool(tags=["software development", "git", "create a git pull request or merge request"]) async def git_create_pull(...)`（调 PyGithub 建 PR，失败回退 compare URL，凭据从 `~/.git-credentials` 解析）；`metagpt/utils/git_repository.py` 的 `clone_from()`（clone 到 `workspace/downloads/{uuid}`）、`checkout(commit_id)`、`push(new_branch, ...)`、`create_pull(...)`、`create_issue(...)`、`create_gitlab_merge_request_url(...)`；`metagpt/roles/di/swe_agent.py` 的 `class SWEAgent(RoleZero)`（goal "Resolve GitHub issue or bug in any existing codebase"，tools `["Bash", "Browser:goto,scroll", "RoleZero", "git_create_pull"]`，`max_react_loop = 40`）；`metagpt/roles/di/engineer2.py` 的 `class Engineer2(RoleZero)`。
- 官方自述边界：FAQ-EN "Can existing code be loaded? 1. We are doing this, but **it is very difficult, especially when the project is large, it is very difficult to achieve a high success rate**"；论文 Appendix D.1 "our system **cannot fully cater to specific scenarios, such as UI and front-end**"、"**remains challenging to fulfill real-world applications' diverse and complex requirements**"、"A key challenge for users is to **interrupt the running process of each agent, or set the starting running point (checkpoint)** for each agent"。
- **46.67% SWE-Bench Lite 出自闭源 MetaGPT X 技术报告**（角色 Reproducer/Coder/Verifier/Selector，工具 symbol navigation / code structure visualization / runtime debugging），**不在 MIT 开源仓库**。商业产品 MGX（2025-02-19 发布）→ 2026-01 改名 Atoms（mgx.dev 302 到 atoms.dev；官方时间线 "2022–2023 MetaGPT → 2024–2025 MetaGPT X (MGX) → Now Atoms"）；Atoms 定价来自第三方（ai-deck.app，2026-08 口径）：Free $0 / Pro $20 起 / Max $100 起。

**ChatDev 关键事实**
- 1.0 定位逐字："a **virtual software company** that operates through various intelligent agents holding different roles, including Chief Executive Officer, Chief Product Officer, Chief Technology Officer, Programmer, Reviewer, Tester, Art designer. These agents… **collaborate by participating in specialized functional seminars**"。论文 arXiv 2307.07924 用 "chat chain" 决定**说什么**、"communicative dehallucination" 决定**怎么沟通**，角色 "actively contribute through **unified language-based communication**"。
- 1.0 配置一手核实（`CompanyConfig/Default/ChatChainConfig.json`，分支 `chatdev1.0`）：阶段固定 DesignAnalysis → LanguageChoose → Coding(CodeComplete) → CodeReview(CodeReviewComment + CodeReviewModification) → Test(TestErrorSummary + TestModification) → EnvironmentDocs → Manual；recurrent 角色 = Chief Executive Officer / Counsellor / Chief Human。CEO prompt 原文：*"…To complete the task, you must communicate to the organization"*。
- 1.0 的"人工"是 `python3 run.py --config "Human"`，让用户**扮演 reviewer 给 programmer 提建议**——是 chat chain 的一环，不是审批门禁。1.0 的"Git mode"只是 `ChatChainConfig.json` 里 `"git_management": "True"` 的开关，README 全文未提 PR/MR；增量开发靠 `--path "[source_code_directory_path]"` 指向**本地目录**。
- **2.0 / DevAll（2026-01-07）自我泛化**："ChatDev has evolved from a specialized software development multi-agent system into a comprehensive multi-agent orchestration platform"。节点类型 Agent / Python / Human / Subgraph / Passthrough / Literal / Loop Counter；DAG + 环（Tarjan 环检测）；WebSocket 推送 node states / stdout / stderr / artifact events，另有 `logs/` JSON 与 `WareHouse/` 资产（含 `token_usage_<id>.json`、`workflow_summary.yaml`）。2.0 论文（EMNLP 2026 demos）"pairs a declarative executable graph abstraction with a cycle-aware execution engine"、"including human-in-the-loop steps, entirely without writing code"。
- **官方 `.env.example` 一手原文**：`# Disabled by default. Enable only for trusted workflows; this is not a sandbox.` + `MAC_ALLOW_UNSAFE_CODE_EXECUTION=0`，需在服务端环境变量开启、workflow 变量与工具 env override 无法打开。**默认关、官方自认不是沙箱**，与 LoopForge"默认开但明示风险"恰好相反。

**LangGraph / LangSmith / LlamaIndex / CrewAI / AutoGen → Agent Framework / OpenAI Agents SDK**
- LangGraph（MIT，stars 45,628）：DAG 图 + checkpointer + interrupt（"Interrupts allow you to pause graph execution at specific points and wait for external input"，节点从 interrupt 处重启）；checkpointer 支持 HITL / memory / time travel / fault-tolerance。**LangSmith 自托管沙箱/Agent Server 是 Enterprise 附加项**，LangSmith Developer $0 / **Plus $39 座/月**（含 1 个小型 serverless Agent Server）/ Enterprise 定制（self-hosted、SSO/ABAC/RBAC、SLA）。
- LlamaIndex（MIT，stars 52,971）：官方 README 声明 "the current focus of LlamaIndex is to build the best AI-powered engine for **document parsing and extraction**… our primary focus has shifted towards LlamaParse" → **Workflows 组件不再是公司主推方向**。
- CrewAI（MIT，stars 61,394）：Basic 免费含 Studio 可视化编辑器与 GitHub integration、**50 workflow executions/月**；Enterprise 定制（SSO/RBAC/workload identity/PII redaction/policies、部署到 CrewAI 云或你的 VPC、45 天 onboarding）；**Agent Control Plane 官方写明 "Enterprise Plan or Ultra Plan is required to create or edit PII Redaction Policies"**，ACP 有 13 条运行时策略（含成本上限、允许模型与工具、执行窗口频率），per-automation/per-provider/per-model 成本监控属付费层。
- **AutoGen 已归档**：官方声明逐字 "Microsoft is not providing bug fixes, security fixes, new features, or support… **New users should start with Microsoft Agent Framework.** Existing users are encouraged to migrate"，并警告未维护意味着 "vulnerabilities… may remain unaddressed"。继任者 **Microsoft Agent Framework**（MIT，**仅 8 stars、open issues 908**）集成 Microsoft Foundry / Azure OpenAI / OpenAI / **GitHub Copilot SDK**——微软路线是拿 Copilot SDK 当执行器，与 LoopForge"编排第三方 CLI"同构。
- OpenAI Agents SDK（MIT，stars 30,976）：官方沙箱指南把边界讲得最清楚——"The key split is the boundary between the **harness** and **compute**. The harness is the control plane around the model: it owns the agent loop, model calls, tool routing, handoffs, approvals, tracing, recovery, and run state. Compute is the sandbox execution plane…"；沙箱客户端 `UnixLocalSandboxClient`（**Linux 上 "adds no OS-level confinement"**，macOS 用 sandbox-exec 仅限文件系统）、**`DockerSandboxClient`**（`pip install openai-agents[docker]`）、hosted sandbox client；**官方示例直接把 git 仓库作为沙箱工作区** `Manifest(entries={"repo": GitRepo(repo="openai/openai-agents-python", ref="main")})`。

**2025–2026 更活跃的"AI 研发团队"项目**
- **OpenHands（All-Hands-AI/OpenHands）**——与 LoopForge 路线最接近：MIT，stars **94,643**，创建 2024-03-13，最近提交 2026-12-02；README 已改版为 "**Agent Canvas** — The self-hosted developer control center for coding agents and automations"，"Run OpenHands, Claude Code, Codex, Gemini, Pi, OpenCode, **or any ACP-compatible agent** across local, remote, and cloud backends"；Automations 接 Slack/GitHub/Linear 按 cron 或 webhook 触发；多后端 local/Docker/VM/公司基础设施；**沙箱安装明确警告 "This runs the agent-server directly on the machine you're installing on — the agent will have full access to your filesystem!"**
- **Vibe Kanban（BloopAI/vibe-kanban）**——曾经最像 LoopForge 的开源项目，**已 sunset**：Apache-2.0，stars 28,860，最后提交 2026-12-01（社区维护中）；曾具备 kanban 规划 + 每 workspace 给 agent 一条 branch/terminal/dev server + diff 内联评论 + "Create pull requests and merge" + 切换 10+ 编码 agent（Claude Code/Codex/Gemini CLI/Copilot/Amp/Cursor/OpenCode/Droid/CCR/Qwen Code）；官方停运公告（2026-04-10，Louis Knight-Webb）"Today we're shutting down bloop… **The Vibe Kanban project will live on, open source and community maintained**"，原因是 "the vast majority are free users and **we couldn't find a business model**"，远程服务 30 天后下线。
- Codebuff → CodebuffAI/freebuff（Apache-2.0，stars 14,398，最近提交 2026-12-02）：Desktop（并行 agent）/ CLI / Web / Cloud（"Run agents on any GitHub repository"）/ Chat；底层 "the open multi-agent framework"（`@codebuff/sdk`）。
- Pydantic AI（MIT，stars 21,485）："How Python does AI"；**Pydantic AI Harness** 提供 memory/guardrails/sub-agents/planning/context management/persistence，含 "a complete coding agent"；**Pydantic Evals 可评最终输出与 tool-call 轨迹**。

### F3. F 组的关键结论（写作可直接引用）

**结论一：开源版 MetaGPT / ChatDev 基本是"模型层模拟软件公司"，真实仓库交付是它们的能力盲区或实验分支。**
- MetaGPT 旗舰路径的 README 输出物是 "user stories / competitive analysis / requirements / data structures / APIs / documents"，环境抽象是 gym 式消息广播；真·仓库代码在 `roles/di/` 实验路径，且官方 FAQ 自陈在既有大型代码库上"very difficult to achieve a high success rate"；46.67% SWE-Bench Lite 在闭源 MetaGPT X 里。
- ChatDev 1.0 阶段配置里根本没有"提交代码/提 PR"这一步，产出是对话中的方案文本；2.0 直接改成通用图编排平台，并默认关闭代码执行。
- **与 LoopForge 的本质差异**：LoopForge 的"角色"不是 prompt 里描述的身份，而是**一个被声明了执行器（10 个真实编码 CLI 之一）、沙箱、输入输出契约、依赖关系和失败重做边的工作流节点**；MetaGPT 的 Engineer 是 prompt + 若干 LLM 工具，LoopForge 的 Implementer 是**一个进程**跑在 checkout 好的仓库上，stdout/工具调用被记为产物，失败时节点回到上游重做。

**结论二：Dify / n8n / Flowise 技术上各有零散原语，但都没有把"软件交付"做成一等语义，也没有一家公开把它当主场景。**
| 短板 | 证据 |
|---|---|
| Dify 官方明确"不计划"做 git 交付 | PR #31175 被关闭："this feature is **not planned**" |
| Dify 的 GitHub 集成只读 | 插件 4 个工具 "only read public data"，"Pull Requests are automatically filtered out" |
| Dify 官方路线是 RAG | issue #2167："why not just import your code files to self hosted dify?" |
| Dify 的沙箱不是安全边界 | 官方："not intended to provide a hardened security boundary" |
| Dify 的审批不是交付验收 | Human Input 是"填表单选分支"；Agent 节点不能调用含 HITL 的工具 |
| n8n 没有编码 Agent 一等节点 | PR #36126（Claude Code/Codex harness）至今 closed + draft |
| n8n 没有仓库级沙箱 | Code 节点在 n8n 进程内执行 |
| n8n 的 PR 只是普通 API 节点 | PR #32261 已合并，但 create/merge 是通用 HTTP 调用，无角色、无门禁、无交付台账 |
| n8n 的许可劝退托管型交付平台 | SUL 禁止"允许终端用户通过 MCP 或 AI agent 代用户搭建工作流"、禁止托管成服务、禁止白标；社区版无 Git 版本控制 |
| Flowise 已死 | 2026-08-13 归档、08-31 EOL |
| Coze Studio 无相关概念 | 官方模块表无仓库/沙箱/PR/门禁 |
**必须给通用平台一个公道评价**：Dify 新 Agent 节点的沙箱确实能"跑命令、装软件、读写文件"；n8n 的 HITL 确实支持多渠道审批；OpenAI Agents SDK 的 `DockerSandboxClient` + `GitRepo` manifest 官方就支持在真实 git 仓库上工作。**准确说法是：它们的沙箱与审批不以"代码仓库交付"为语义，因此缺少"需求 → 分支 → 实现 → 独立评审 → 测试 → 人工验收 → PR → 合入"这条闭环与对应的证据链。**

**结论三：LoopForge README FAQ 的定位差异方向吻合，但有 4 处需要精确化。**
1. **"Flowise" 已经不是活着的竞品**（2026-08-13 归档、08-31 EOL），README 仍把它列为在役对比对象。
2. **"通用平台没有沙箱 / 没有审批"不准确**——Dify 有沙箱 Agent 节点与 Human Input 节点，n8n 有 HITL 与已合并的 PR 节点；准确表述是"沙箱与审批不以代码交付为语义"。
3. **README 对比面偏窄**——已核实的 README/docs 中**未见提及 MetaGPT、ChatDev、CrewAI、LangGraph**，而这些恰是"SOP 多角色"与"编排原语"两条路线的直接参照物。
4. **真正的近邻不是 Dify/n8n/Flowise**，而是 OpenHands Agent Canvas、OpenAI Agents SDK 的 Sandbox、（曾经的）Vibe Kanban——都在"编排真实编码 CLI + 容器 + 真实仓库"这一格。LoopForge 真正的差异化在于 **PR 作为一等交付物 + 需求端到端追踪 + 人工验收门 + 逐节点产物/日志/成本证据链 + 对交付后代码未被篡改的可验证断言**（`e2e/api/45-delivery-model.test.mjs` 用 `sha256sum -c code.sha256` 校验人工批准后代码未被改动，并要求每个 Agent 节点 `usage.totalTokens > 0`）。

**结论四：行业叙事正在换挡。**
- "模拟一家软件公司"正在被"编排真实编码 Agent"取代：ChatDev 官方自述已泛化为通用多 Agent 编排平台；Flowise 官方 sunset 理由正是"典型的刚性低代码工作流在复杂任务上很快撞墙"；MetaGPT 主线停更 10.5 个月、商业产品改名 Atoms。
- n8n 方向反转：官方发布 `n8n-io/skills` 让 Claude Code/Codex/OpenCode/Antigravity 通过 n8n MCP 创建与编辑工作流——**是编码 Agent 编排 n8n，不是 n8n 编排编码 Agent**。
- Vibe Kanban 停运证明两件事：这条路有真实需求；**纯开源无变现路径难以持续**——而 LoopForge 同样选了 MIT + 开源这一侧，它的可持续性同样悬着（README 标注 Local 已弃用、内部主干与公开仓库分叉）。

### F4. F 组未核实清单（引用时须标注）
- ChatDev 1.0 的 `ChatDev/chat_env.py`、`ChatDev/roles/__init__.py` 多次抓取失败（CRAWL_NOT_FOUND），1.0 机制判断基于 README + 论文 + 配置 JSON，**未经源码直读**。
- MetaGPT OSS 在真实仓库上的成功率：46.67% SWE-Bench Lite 来自闭源 MetaGPT X 技术报告，非 OSS 仓库实测；OSS 侧只核实到代码路径存在。
- Atoms / MGX 的定价与功能清单来自第三方（ai-deck.app、githits.com），非官方页面直读。
- "Dify / n8n / Flowise 真的被用于软件交付"的公开案例**未检索到直接证据**，相关判断基于官方文档、官方 issue/PR、许可证条款与 sunset 公告等间接证据。
- n8n PR #36126 的 merged 布尔值未取回（页面显示 closed + draft，作者正文自述 "remains a draft"）。
- LangGraph / CrewAI / OpenAI Agents SDK / Pydantic AI / OpenHands / Langflow / FastGPT / Coze Studio 的完整机制细节均核实到 README/官方文档一级，未逐模块深读。
- Flowise 的"禁止再分发"表述来自第三方博客，未在 LICENSE.md 原文逐字找到（原文只确认 `packages/server/src/enterprise` 属商业许可）。

## G 组：自托管开源 AI 编程 Agent / 软件交付平台（2026-12-02 用 api.github.com 核实）

> Star / pushed_at / license.spdx_id 全部取自 `api.github.com/repos/{owner}/{repo}`（2026-12-02）。标"正文核实"的是抓 LICENSE base64 解码直读的结果。标"搜索快照"的条目未逐一核对 API。

### G1. 这一类项目的共性画像

1. **绝大多数是"单会话 / 单人"形态**，不是团队级交付流水线：OpenCode、Cline、Aider、goose、Agent Zero、Codebuff 的主交互单位是一个终端/编辑器会话里的一个 agent。团队能力（成员管理、共享看板、审批收件箱、成本归集）几乎全被切到商业版（OpenCode Console、Cline Enterprise、OpenHands Cloud/Enterprise）。
2. **"多 agent"是三种退化形态**：父子委派（OpenHands `TaskToolSet`、Cline Sub-Agents、Agent Zero `call_subordinate`）、并行多会话（Vibe Kanban、operator、paseo、nimbalyst 各开一个 worktree 各自跑）、重试投票（SWE-agent `RetryAgentConfig` 的 meta-agent）。**"画布/DAG 编排 + 人工关口 + 团队共享"三点同时满足的只有 2026 下半年新出现的少数项目**（kandev、dagents、fabro、superplane、operator、approving/grasp），且大多只有几百到几千 star。
3. **沙箱与隔离口径极不统一**：OpenHands 开源版 Local Backend 没有隔离沙箱、官方 Helm 页明写 "unauthenticated, single-tenant, no RBAC, no tenant isolation"；Codebuff 官方文档自述 agent 代码 "未被沙箱化，这是一条信任底线而非隔离"；operator 的 Docker 镜像自称 single-user 且端口只绑 loopback；真正把 Docker 沙箱做进产品主路径的，反而是 LoopForge、kandev、approving。
4. **人工审批在多数项目里不是一等公民**：Cline / Agent Zero / Aider / OpenCode 是"每次工具调用弹确认"（micro-approval），不是"流程节点上的门"；把人审建成流程节点并带审批收件箱的只有 LoopForge、kandev、fabro、superplane、azhi-flow、dagents。
5. **成本统计与留痕普遍偏弱**：OpenHands 开源版有 `accumulated_cost` 但官方写明 "usage meter 只 reports but does not enforce"；goose 有 session 导出但无预算面板；Cline 的成本只出现在 schedule 执行历史里；Cezar、LoopForge 有真正的项目级 token/成本面板。**定时任务**只有 OpenHands Automation Server、goose schedule、Agent Zero Task Scheduler、Cline schedule、Cezar Automations 少数几个真正提供（Cline 的 VSCode 版明确不支持）。
6. **2026 年的特殊现象：这一赛道大面积换壳、停更或被收购**——Roo Code 已 archived（2026-05-15 关停扩展）；Continue 已被 Cursor 收购且 README 声明不再维护；Aider 自 2026-05-22 起停更；SWE-agent 转 maintenance-only；OpenHands 的 GitHub Action 仓库 archived（★0）；Codebuff 更名 Freebuff；goose 从 Block 迁到 AAIF（Linux Foundation）；OpenCode 从 sst 迁到 anomalyco。**LoopForge 虽只有 ★6,024，但 pushed 2026-12-02、created 2026-07-28，是同期少数仍在高频提交的项目。**

### G2. 第一梯队：十个指定对象

| 项目 | 许可证 | ★ | pushed | 定位与关键机制 | 官方自述的边界 |
|---|---|---|---|---|---|
| **OpenHands**（Agent Canvas） | MIT | 94,711 | 2026-12-02 | 自托管"软件开发 agent"平台 = Agent Server + Automation Server + Agent Canvas + Software Agent SDK；`TaskToolSet` 父子委派（子会话落盘可 resume、父 agent 设 `tool_concurrency_limit`）；`WorkflowToolSet` 让父 agent 自己写 Python 工作流脚本（`wf.map_agents(..., max_concurrency=2)` 扇出、`wf.reduce_agent` 汇总）；**文件式 sub-agent**（单个 .md + YAML frontmatter，目录优先级 `{project}/.agents/agents/*.md` > `{project}/.openhands/agents/*.md` > `~/.agents/agents/*.md` > `~/.openhands/agents/*.md`）；`ConfirmationPolicy` 三种（`AlwaysConfirm`/`NeverConfirm`/`ConfirmRisky(threshold=HIGH, confirm_unknown=True)`）+ `SecurityAnalyzer`（LLM / Pattern / PolicyRail / Ensemble）；Automation Server 支持 cron + webhook（HMAC-SHA256 签名 + JMESPath 过滤），内置 GitHub/Jira DC/Bitbucket DC/Azure DevOps；`max_budget_per_run`（USD）；MCP 支持 | Helm 页原文 "**Agent Canvas is an unauthenticated, single-tenant application.** … with **no built-in authentication, user-level role-based access control, or tenant isolation**"；Enterprise-vs-OSS 对比表里 Local Backend 的隔离沙箱/认证/RBAC/多用户组织/SAML/自定义运行时镜像/LLM gateway/可观测**全为"—"**，只在 Cloud/Enterprise；`conversation.execute_tool()` **绕过** analyzer 与 confirmation policy；"UNKNOWN means 'I don't know,' not 'safe'"；成本是 LiteLLM 定价表**估算**、"The meter reports usage but does not enforce a spending limit"；GitHub Action 仓库已 archived（★0）且 `base-url` **默认指向 Cloud** `https://app.all-hands.dev` |
| **SWE-agent** | MIT | 20,906 | 2026-11-23 | "takes a GitHub issue and tries to automatically fix it"；默认 Docker sandbox；官方 agent config 只有三种：`DefaultAgentConfig`、`RetryAgentConfig`（meta-agent 多次尝试再选最优，是它唯一的"多 agent"形态）、`ShellAgentConfig`（`sweagent sh`，experimental，"quick & interactive (human-in-the-loop) workflows"）；`sweagent run-batch` 可并行跑上百个 issue | README 顶部 "Most of our current development effort is on mini-swe-agent, which has superseded SWE-agent"；官网 "**SWE-agent is now in maintenance-only mode**"；无画布、无多用户、无团队共享层；继任 `SWE-agent/mini-swe-agent` ★10,236，README 自述 "the 100 line AI agent" |
| **Cline** | Apache-2.0（LICENSE 正文核实，无附加限制） | 72,032 | 2026-12-01 | VS Code 扩展 / CLI（apps/cli）/ Desktop（Tauri + Bun sidecar + Next.js）/ SDK；**Multi-Agent Teams**（`enableSpawnAgent`/`enableAgentTeams`/`teamName`）：coordinator 拥有 `team_spawn_teammate`、`team_task`（create/list/claim/complete/block）、`team_run_task`、`team_await_runs`、`team_send_message`、`team_broadcast`、`team_read_mailbox`、`team_mission_log`、`team_create_outcome`/`team_finalize_outcome`；teammate 除不能再 spawn/shutdown 外同权；**团队状态持久化在 `~/.cline/data/db/teams.db`，session 恢复后团队回来**；`cline schedule`（cron，跨进程重启持久化，执行历史含状态、时长、tokens 与 cost）；MCP + ACP（`cline --acp` 可被 Zed 驱动）；**无内置沙箱** | README 明确 "JetBrains Plugin … Currently we are not open-sourcing JetBrains plugins"；Teams 与 scheduling 均 "not applicable on VSCode and JetBrains Extension for now"；teams 不与 `--yolo` 同用；**SSO/RBAC 三级角色、模型与工具管控、远程配置、OpenTelemetry 导出、成本拆解、审计日志全在 Cline Enterprise 商业版** |
| **Roo Code** | Apache 2.0 | 24,235 | **2026-05-15（archived）** | 曾是 VS Code 里多 agent 扩展 | README Disclaimer "**The Roo Code Extension was shut down on May 15th.**"；仓库 archived 只读，末版 3.54.0，Marketplace 已下架；官方指向社区 fork **Zoo Code** 与 Cline；Roo Code, Inc. 现主推 Roomote 云 agent |
| **OpenCode**（anomalyco/opencode，原 sst/opencode） | MIT | **230,503** | 2026-12-02 | CLI（curl/npm/bun/pnpm/mise 或独立二进制）/ Desktop / Web（`opencode pair` 一次性配对链接，5 分钟过期）/ **Docker 镜像 `ghcr.io/anomalyco/opencode:2.0.0`**；`opencode serve --hostname 0.0.0.0 --port 4096` 独立 server，客户端 `--server` 连接，**默认只监听 localhost**；内置 `build`（primary）/ `plan`（primary 只读）/ `general`/`explore`（subagent），subagent 在**独立子会话、干净上下文、后台运行**，父 agent 收 idle 报告；插件可含 server/TUI/GUI/RPC，server 部分可加 tools/hooks/integrations/commands/agents；无内置沙箱，权限用 permissions（ask/allow/deny）逐工具控制；`/docs/enterprise/` 提供**托管策略文件**（禁免费模型、限 provider、限 MCP/工具，被拦截报 "Blocked by configuration policy"） | **团队能力全部在 Console 托管商业服务里**（Workspaces/成员、Inference、Providers 网关、usage tracking 与 budgets、团队策略、Harnesses；Go $10 / Go Plus $40 / Go Teams $20 每成员每月）——即"团队级"部分不提供自托管；策略约 1 分钟生效；开源 CLI 侧未见定时任务 |
| **Aider** | Apache-2.0 | 50,340 | **2026-05-22（事实停更）** | 终端结对编程 CLI，git 集成 + repo map + `/architect` `/code` 双模型；MCP、subagents、skills、ACP **属于社区继任项目 cecli 的能力，不是 Aider 官方能力** | 最后 feature release v0.86.0 = 2025-08-09；PyPI 最后包 aider-chat 0.86.2 = 2026-02-12；**2026-05-22 后零提交**，约 531 个 open PR、~1.4k open issue 无人处理；维护者 paul-gauthier 在 issue #4648 回复 "I am currently busy with other projects"；**README 无 archive 提示、无官方弃用声明**（属事实停更 dormant）；README 首屏仍推荐 "Claude 3.7 Sonnet, DeepSeek R1 & Chat V3, o1, o3-mini & GPT-4o"（推荐过时）；社区继任 `dwash96/cecli`（Apache-2.0，★~415–420 搜索快照） |
| **Block Goose**（现 aaif-goose/goose） | Apache-2.0 | 57,216 | 2026-12-02 | Linux Foundation 旗下 AAIF；桌面端 + CLI；`goose serve` 起 HTTP/WS 的 ACP server，`goose acp` 以 stdio 起 ACP agent server；**Recipes = 可复用 YAML 工作流**（instructions/extensions/parameters/subrecipes），官方描述 "Share proven workflows with your team and reproduce successful results consistently"，可 `goose recipe deeplink` 生成分享链接、可拿 GitHub 仓库当 recipe 来源、**subrecipes 支持并行**；`goose schedule add --schedule-id <NAME> --cron "<expr>" --recipe-source <path>`，`goose acp --enable-scheduler` 让 ACP server 执行定时 recipe（默认关闭）；session 存 SQLite（`sessions.db`，1.10.0 起），支持 `--resume`/`--fork`/`--history`/`--edit`/export；MCP + MCP Apps；安全含 prompt injection 检测、tool permission、sandbox mode、adversary reviewer；`--container` 让扩展跑在 Docker 内 | **无预算/成本面板**（Usage Data 指南只讲日志与用量数据）、**无人在回路审批门**；oi-kit（Rust agent runtime）处于 **alpha**；goose ACP 在无人值守环境会因系统 keyring 弹窗阻塞（官方要求 `GOOSE_DISABLE_KEYRING=1`）；**单用户本地 agent，无团队/多租户层** |
| **Agent Zero** | API 报 `other`，**LICENSE 正文为 MIT**（正文核实，无商业限制） | 20,036 | 2026-12-01 | "Give your agent a full Linux computer"；A0 Launcher / A0 Install（`curl -fsSL https://bash.agent-zero.ai | bash`）/ `docker run -d -p 127.0.0.1:5080:80 -v a0_usr:/a0/usr agent0ai/agent-zero`；`call_subordinate` 工具（message/profile/reset/context_id）做 **A0→A1→A2 层级委派**，子 agent 上下文隔离但共享父 AgentContext；`a0_superordinates` 插件提供持久/并发/可见的 superordinate；`_orchestrator` 插件经 `TerminalAgentAdapter` 适配 Codex CLI / Claude Code / Cursor CLI / Gemini CLI / OpenCode；**Task Scheduler** 三种类型 Scheduled(Cron)/Planned/Ad-hoc，字段含 Task Name/Type/Project/State/Schedule/System Prompt/User Prompt/Attachments，详情页有 Last Run/Last Result，可 Run Task/Reset State/Disable，**容器关闭期间错过的周期任务启动后只补跑一次**；MCP/A2A 配置（Settings → MCP/A2A，Apply now 后发现工具），Agent Profile 的 MCP policy 再按工具 On/Off 收口 | **它是"agent 在沙箱里"，不是"流程编排平台"**——没有工作流画布/DAG、没有流程节点上的人工审批门、**没有项目级成本核算**；模型 API key 需自备 |
| **Continue** | Apache-2.0 | 36,602 | 2026-11-29 | 曾想做 IDE + CLI + JetBrains 统一 coding agent | README 首句 "_Note: The `continuedev/continue` repository is no longer actively maintained and is read-only for all users._"；最终 2.0.0 release；continue.dev 首页现为告别页 "**Continue has joined Cursor**"；归档 issue #12629 中维护者 sestinj 回复 "We are no longer going to be actively maintaining Continue going forward"；第三方核查（kunavo 2026-09-21、safeguard.sh 2026-10-21）：截至 2026-09-19 archive flag 仍为 false、JetBrains 插件停在 1.0.67、hub.continue.dev NXDOMAIN、api.continue.dev 不应答 |
| **Vibe Kanban**（BloopAI/vibe-kanban） | Apache-2.0 | 28,882 | 2026-12-01 | Kanban 驱动多 coding agent 并行（每 workspace 一条分支 + 终端 + dev server）、diff 行内评论可回传给 agent、内置浏览器预览、支持 10+ agent、开 PR 与合并；v0.1.47 起**移除 hosted cloud 功能、转 fully local** | **Bloop 于 2026-04-10 发布关停公告**（vibekanban.com/blog/shutdown）；近期修复两个高危漏洞——**DNS rebinding（GHSA-6x2m-grfc-8m6f）** 与 **unsigned relayed requests（GHSA-rrhv-24wq-6q5j）**，说明 relay 通道曾是攻击面；**无多用户/RBAC/审批门/成本面板** |

### G3. 第二梯队：真正"团队级 / 自托管编排"的项目（2026 年活跃）

| 项目 | 许可证 | ★ | pushed | 机制 | 边界 |
|---|---|---|---|---|---|
| **Kandev**（kdlbs/kandev，fork 自 iamcobolt/kandev） | **AGPL-3.0** | 1,213 | 2026-12-02 | "AI Kanban & Development Environment. Orchestrate multiple agents, review changes, open PRs. Multi-provider, self-hostable, no telemetry."；**Kanban + Pipeline 双视图**；"opinionated workflows"、**"Define workflows once, share them across the team"**；多 agent 并行（Claude Code/Codex/Copilot/Gemini CLI/Amp/OpenCode/Cursor/Qwen/Factory Droid/iFlow/Kilocode/Pi/Kimi/AWS Kiro）；内置 file editor + 终端 + browser preview + git changes；**Vision 段明写 "Humans stay in control. Define tasks, build agentic workflows with gates, review every change, decide what ships."**；单 Go 二进制自托管，可经 Tailscale 远程 | AGPL-3.0 对企业闭源集成有传染性要求；★ 量级远小于 LoopForge；无成本面板与 MCP 服务端 |
| **Cezar**（open-mercato/cezar） | MIT | 1,192 | 2026-12-01 | "Open-source orchestrator and ADE for running Claude Code, Codex, OpenCode, Pi and other AI coding agents in parallel — locally or 24/7 on your own server"；VPS 24/7 常驻，**无数据库**，状态存 `.ai/cezar/`；用自有 claude/codex/copilot/cursor/gemini/junie/kimi/omp/opencode/pi 登录，**免 API key**；**每任务独立 git worktree**；**实时 token 与成本**、**Usage & cost 按项目统计**；同任务跑 ×2/×3 **并排对比 diff 取优**；Skills = Markdown；**workflows = 短 YAML 文件**；**直接对 GitHub issue 驱动**；**Automations 定时任务 + 从 GitHub 与 tracker 事件启动**；agents 可派生 child tasks；Jira/Linear 集成；**"Nothing merges on its own"** | ★ 量级小；无多用户/RBAC/审批收件箱式团队门控；YAML workflow 是线性步骤列表而非画布 DAG |
| **dagents**（dagents/dagents） | Apache-2.0 | **4** | — | "Orchestrate local CLI coding agents (claude, codex, qwen) into parallel teams — visual DAG canvas, workflow-first, local-first, self-hosted"；**React Flow 画布**；**14 类节点的 DAG 引擎**（parallel waves / condition routing / loops / **human-in-the-loop**）；chat copilot 一句话把需求编译成多 agent 流程；节点 badge 实时状态 + run panel 流式输出 + 每次运行可回看链接 | **体量极小（个位数 star），属早期原型**；无沙箱隔离说明、无成本统计 |
| **operator**（iishyfishyy/operator-oss） | Apache-2.0 | 211 | 2026-11-26 | "Run many Claude Code (or Codex) sessions in parallel … from one screen"；Local / **Self-hosted** / Hosted；Web control room；**每 task 一个持久 agent session + 独立 git worktree + branch + transcript**；**cross-project inbox** 汇总"等你输入"的会话；**任务可依赖前置任务，work 可分叉成并行路径再 join**、"Start when unblocked" 前置完成后自动启动；list 与 kanban 视图；agent 可建议后续任务（**需用户批准**）；**transparent token and usage insights** | 官方 SELF_HOSTING.md：Docker 镜像为 **single-user image**，容器端口**只绑 loopback**，远程必须用带认证的隧道——"this app hands out a full shell and a `bypassPermissions` agent, so never expose the port raw"；sessions 默认 `permissionMode: "bypassPermissions"`（可改 `"acceptEdits"`），**Full access 是显式 opt-in**；并行任务数 N ≈ N 倍 token 速率 |
| **SuperPlane**（superplanehq/superplane） | API 报 `other`，**LICENSE 正文为 Apache 2.0 + 被替换的 "Definition 9"** → **source-available，非纯 Apache-2.0** | 10,255 | 2026-12-02 | "Open source factory for one-shot engineering"；**坐标 agent**（source control / CI / review / approvals / feedback）；"**Ambiguous work and decisions that need human judgment stay with your team**"；plan 结构化 issue → 同一 workflow 层级应用 guardrails → 检查结果失败**回传给 agent 带 actionable context**；贡献式工作流（backend/api/frontend/issue-copilot）；**Pull Request Verification Framework**；**MCP server**；工作流版本历史；Go + React | 许可证被改写为 source-available；无自助成本面板 |
| **Paseo**（getpaseo/paseo） | API 报 `other`，**LICENSE 正文为 Apache 2.0 全文 + 被替换的 "Definition 9"** → **source-available** | 26,612 | 2026-12-02 | "Orchestrate multiple coding agents from desktop and mobile"；桌面/移动/Web/CLI；**多 agent 并行，各自独立 worktree**；"**Built-in orchestration: Agents in Paseo can create worktrees, launch other agents, and talk to them**"；支持 Claude Code/Codex/Copilot/OpenCode/Pi/Antigravity/Muse Code；隐私优先、无遥测；远程走可选 E2EE relay | **无工作流 DAG 画布**（编排是 agent 自主行为，非用户定义的流程）；无成本统计面板；无团队级审批收件箱 |
| **Fabro**（fabro-sh/fabro） | MIT | 1,924 | 2026-11-23 | "The open source dark software factory for expert engineers"；**Deterministic workflow graphs**——用 **Graphviz** 定义 pipeline（diffable / reviewable / version-controllable）；**Human-in-the-loop**：审批门会暂停运行等人决策、可中途 steer agent、interview 步骤收集结构化输入 | Graphviz 图 = 代码化工作流，非网页画布；社区小；未见沙箱隔离与成本统计 |
| **Approving**（lukesky0919/approving） | MIT | **0** | — | "Approving turns coding agents into steps in a real workflow. You compose agents on a finite-state machine — nodes are states, edges are transitions — with success, failure, and rollback paths. When a step needs a human, the run pauses at a gate until someone approves."；**FSM 编排 + success/failure/rollback 三类边 + 审批门暂停**；agents 在 **Docker sandbox**（vendored sandbox-gateway）中执行；run-scoped **artifact MCP** 回传产物；留 paper trail；支持 Cursor/Claude Code/CodeBuddy/Trae | 零 star、未被使用验证；**fork 自 cocofhu/grasp，同一 LoopForge 作者** |
| **Grasp**（cocofhu/grasp） | MIT | 354 | 2026-12-02 | "Grasp helps you manage multiple projects and parallel coding agents in one visual workflow"；多项目 + 并行 agent 的可视化工作流 | **LoopForge 作者的姊妹项目**；体量小 |
| **Codebuff / Freebuff**（CodebuffAI/freebuff） | Apache-2.0 | 14,411 | 2026-12-02 | "The free coding agent"——"No subscription, credits, or API key required"，靠文本广告补贴内置模型；Desktop（macOS/Windows/Linux）/ CLI（`npm i -g freebuff`）/ Web / Cloud（对任意 GitHub 仓库跑 agent）/ Chat + 移动端；内置 `base`/`orchestrator`/`editor`/`reviewer`/`thinker`/`researcher`/`file-picker`/`basher`/`code-searcher`；programmatic agent 用 TypeScript generator `handleSteps` 混合代码与 LLM；orchestrator 模式（只给 spawn 工具）实现上下文隔离；SDK `@codebuff/sdk` | 官方 docs 自述 **generator 函数未被沙箱化**，runtime 直接 eval `handleSteps` 源码字符串且无隔离；公开 agent registry 模板带 handleSteps 时是"可执行代码"，任何账号都能建 publisher 且 latest 未固定 pin，SDK 对未信任 publisher 抛 `UntrustedAgentPublisherError`；文档原话 "**This is a trust floor, not isolation**"；无工作流画布、无审批门、无成本统计 |

**G3b. 其余 2026 年活跃的"自托管编排/多 agent"项目（简表）**

| 项目 | ★ | 许可证 | pushed | 定位与边界 |
|---|---|---|---|---|
| nimbalyst/nimbalyst | 2,135 | MIT | 2026-11-29 | "The open-source visual workspace for Claude Code, Codex, and OpenCode"；桌面 + 移动伴侣；桌面个人工具，无服务端团队层与审批门 |
| agent-of-empires/agent-of-empires | 5,279 | MIT | 2026-12-02 | TUI + Web + CLI + **HTTP API**；跨分支并行 agent、持久 session、可选 worktree 与容器隔离；单机多 agent，无工作流画布与成本面板 |
| iOfficeAI/AionUi | 34,618 | Apache-2.0 | 2026-11-05 | "Open-source 24/7 Cowork app for OpenClaw, Hermes, Claude Code, Codex, OpenCode and 20+ more CLI Agent"；桌面 UI 壳，非流程编排引擎 |
| siteboon/claudecodeui (CloudCLI) | 14,875 | AGPL-3.0 | 2026-12-01 | 移动端远程 UI；AGPL；无流程编排 |
| winfunc/opcode | 22,479 | AGPL-3.0 | 2026-11-06 | Tauri 2 + Rust 桌面 GUI；AGPL；无 DAG 编排 |
| dohooo/helmor | 1,330 | Apache-2.0 | **2026-08-22（停滞三个月）** | "Open-source local workbench for multi-agent software development"；每 agent 独立 worktree；一键 PR/合并/修 CI/stacked PR；**helmor CLI + MCP server（可被别的 agent 驱动）**；无审批门与成本统计 |
| synthetic-lab/octofriend | 1,024 | MIT | 2026-11-25 | 单机 CLI，zero telemetry，会话中途切模型；无编排、无沙箱 |
| charmbracelet/crush | 29,260 | **FSL-1.1** | 2026-12-02 | 多 agent 集群；**FSL-1.1 明文禁止竞争对手使用、两年后自动转 Apache-2.0 → source-available，非 OSI 开源** |
| jchristn/Armada | 27 | MIT | 2026-12-01 | "a multi-agent orchestration system to allow humans to scale when working with multiple AI agents"；每 agent 独立 worktree；阶段化 plan/implement/test/review；落地可选 merge/PR/merge queue；"**records every log, diff, and decision in a database you can query later**"；极小体量（C#） |
| cfal/garcon | 108 | Other | 未核实 | "Self-hosted browser workspace to run coding agents in parallel"；**agents 直接跑在宿主账号下（用你配置的 agent 登录与模型端点），非容器隔离**；无审批门 |
| rusnino/ai-software-factory | 未核实 | 未核实 | 未核实 | 自托管开源免费；**执行前与合并前双人工审批**；自定义 Controller 持审批/状态机/策略/审计；Plane CE 仅作人机 UI 投影；异构 agent（OpenCode/Claude Code/Codex CLI/Aider） |
| surr-jc/azhi-flow | 未核实 | Apache-2.0 | 未核实 | 基于 **Temporal** 的持久化工作流；code/agent/MCP/知识检索/**人工审批同为一类节点**；带 audit ledger、cost tracking、taint rule |
| mergecrew/mergecrew | 未核实 | 未核实 | 未核实 | 多租户设计：每 org 一个 workspace、Postgres RLS 隔离、per-org budgets；**"human gating ships as an invariant that cannot be configured away"** |
| abj360/agentflow | 未核实 | 未核实 | 未核实 | 协调器把写入/发送/删除/花费动作标 `needs_approval`，调度器挂起该任务及下游，画布显示 `!` 等待人工决定 |
| ~~EgoAI~~ | — | — | — | **未核实 / 名不符实**：Exa 搜索 + GitHub `in:name` 未找到任何"团队级编排"同名项目；同名物为 egoai.com（新加坡创业公司 ego 招聘页）、`nbumsa/EgoAI`（★2，Go）、PyPI `egoai` v0.2.3（README 自述 "There is no graph DSL and no pipeline class"）。**建议文章不列 EgoAI，或明确标为"未找到对应项目"** |

### G4. G 组的关键结论

1. **"流程"是多数项目的缺席物**。LoopForge 把 Agent / Script / Human gate / Sub-LOOP / Preview build 定义成节点类型；对照：OpenHands 的多 agent 是 SDK 层的 `TaskToolSet`/`WorkflowToolSet`（写在 Python 代码里，不在可拖拽的图上），Cline Agent Teams 是共享 task board + mailbox（不是可编排状态机），goose Recipes 是线性 YAML 步骤列表，kandev/dagents/fabro/superplane/approving 才真正做图或 FSM——而这批里三个是 AGPL 或 0~1.2k star 的新项目。
2. **"人工关口"在多数项目里被降格成工具级弹窗**。Cline/Aider/OpenCode/goose/Agent Zero 是每次工具调用的确认框（micro-approval）；真正把审批做成**可挂起、可路由、有独立收件箱**（LoopForge 的 "Needs review" + Human gate 节点 + Role 上的 gates）的只有 kandev、fabro、superplane、azhi-flow、agentflow、approving——其中多数为个人项目。
3. **沙箱：LoopForge 与多数竞品同样弱**。OpenHands 开源版 Local Backend 没有隔离沙箱、Helm 页自述 "unauthenticated, single-tenant, no RBAC, no tenant isolation"；Codebuff 自述 agent 代码 "未被沙箱化……这是一条信任底线而非隔离"；operator 的镜像是 single-user 且端口只绑 loopback；garcon 的 agent 直接跑在宿主账号下。真正把 Docker 沙箱写进主路径的只有 LoopForge、kandev、approving（以及 Agent Zero 的反向形态：agent 本身就是沙箱里的 Linux）。
4. **LoopForge 自己的边界也写在文档里**：Docker socket 访问等于控制宿主 daemon，"for trusted teams, not untrusted multi-tenant isolation"；"signed-in users can read project data across the instance"；LoopForge Local 已 Deprecated。→ **"开源版等于多租户安全"在这条赛道普遍不成立，LoopForge 并不例外。**
5. **成本统计：LoopForge 的 "Insights & cost" 是少数真正开箱可用的项目级 token/成本面板**。OpenHands 有 `accumulated_cost` 与 `max_budget_per_run`，但官方写明 "The meter reports usage but does not enforce a spending limit"，且成本是 LiteLLM 定价表估算、**组织级 budget/dashboard 在 Enterprise**；goose 无预算面板；Agent Zero 无成本统计；Cline 成本只在 schedule 执行历史里；OpenCode 的 usage tracking 与 budgets **只在托管的 Console**；Cezar 有 per-project usage & cost；operator 有 token/usage insights；azhi-flow 有 cost tracking。
6. **定时任务**：OpenHands Automation Server、goose schedule、Agent Zero Task Scheduler、Cline schedule（仅 SDK/CLI/Kanban）、Cezar Automations 是少数提供方；OpenCode、Cline VS Code 版、Aider、Roo Code、Continue、Vibe Kanban 均无内置定时任务。LoopForge 把 "AI scheduled tasks" 放在主路径上。
7. **"团队共享"在多数竞品里被切到商业版**：OpenHands 的认证/RBAC/多用户组织/LLM gateway/observability 只在 Cloud 与 Enterprise；OpenCode 的 Workspaces/成员/budgets 只在 Console（$10/$40/$20 每成员每月）；Cline 的 SSO/RBAC/远程配置/OpenTelemetry/成本拆解/审计日志只在 Cline Enterprise。开源仓里真正提供"团队共享工作流"的只有 kandev（"Define workflows once, share them across the team"）、goose Recipes（可分享、可 GitHub 化）、superplane（贡献式工作流 + 版本历史）与 LoopForge。
8. **许可证生态比"开源/闭源"二分更碎**：LoopForge 与 OpenHands/SWE-agent/OpenCode/Aider/goose/Codebuff/Cezar/fabro/nimbalyst 同为宽松许可；**kandev、opcode、CloudCLI 是 AGPL-3.0**；**Paseo 与 SuperPlane 的 LICENSE 是被改写过的 Apache 2.0（替换 Definition 9，属 source-available）**；**Crush 是 FSL-1.1，禁止竞争对手使用、两年后转 Apache-2.0**；Agent Zero 与 LoopForge 一样被 GitHub 标成 `other`，但正文实为 MIT。
9. **多 agent 的"角色分工"深度差异明显**：Cline Agent Teams 有最完整的一套**协作协议**（task board / mailbox / mission log / outcome 片段与 finalize / 跨 session 持久化 teams.db）；OpenHands 有父子委派 + 文件式 sub-agent + 动态 workflow 脚本；agent-of-empires / operator / nimbalyst / paseo 基本是"**并排开多个会话**"而不是"让 agent 互相协作"；SWE-agent 的多 agent 是**重试投票**，不是分工。
10. **赛道处于高流失状态**：Roo Code 2026-05-15 关停扩展并 archived；Continue 被 Cursor 收购且仓库只读；Aider 2026-05-22 后零提交（无官方弃用声明）；SWE-agent 转 maintenance-only；OpenHands 的 GitHub Action 仓库 archived 且默认指向 Cloud；Codebuff 更名 Freebuff；goose 从 Block 迁到 AAIF；OpenCode 从 sst 迁到 anomalyco；Bloop 关停 Vibe Kanban 并剥离云功能转本地社区维护。→ **LoopForge 虽只有 ★6,024，但 pushed 2026-12-02、created 2026-07-28，是同期少数仍在高频提交的项目。**
11. **LoopForge 的路线差异：它编排别人的 agent，而不是自己做一个 agent**。README 定位 "Orchestrate CodeBuddy, Codex and Claude Code"，把 10 种既有 CLI 当 executor；OpenHands / Agent Zero / Codebuff / goose 自己实现 agent loop。这个取舍直接决定"能不能把团队既有的 CLI Agent 编排进交付流程"。
12. **LoopForge 的 API 面是"平台对平台"**：同时暴露 **HTTP API 与 MCP API**（LoopForge 本身可被别的 agent 编排），多数竞品只提供"人或 IDE 驱动 agent"的接口；Cline/goose/OpenHands 都能作为 ACP agent 被客户端驱动（方向相反）。

### G5. G 组未核实清单
- 标"搜索快照 / 未核实"的条目（rusnino/ai-software-factory、azhi-flow、mergecrew、abj360/agentflow、cecli 的 star、EgoAI）未逐一核对 API。
- 本机 bash 工具在当前沙箱不可用，无法做本地交叉验证。
- Continue 的 archive flag 状态以第三方核查（2026-09-19 观察）为准，未复核当前值。


