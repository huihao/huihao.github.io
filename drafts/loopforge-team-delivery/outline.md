# 提纲：LoopForge——把团队的交付方法，变成 Agent 可执行的流程

> 素材依据见同目录 `sources.md`（A+ 级＝腾讯官方仓库文档与源码；A 级＝官方对外文章与会议实录；B 级＝第三方拆解；C 级＝转译，仅作线索；D 级＝商业/云端 AI 编程 Agent；E 级＝开发者可扩展面（API/部署/执行器）；F 级＝通用工作流平台与多 Agent 框架；G 级＝自托管开源 AI 编程 Agent 与软件交付平台）。素材采集窗口 2026-07-28 ~ 2026-12-02，竞品的 star / 许可证 / 更新时间一律以 **2026-12-02** 抓取时点为准，所有数字标注口径。
> 目标读者：带过团队、已经在用 Codex / Claude Code / CodeBuddy 这类 CLI 的技术负责人，以及想判断"这条路线值不值得跟"的架构师。
> 预估篇幅：正文 9000–11000 字 + 附录。

---

## 0. 选题与主张

- **标题候选**
  1. 把团队的交付方法，变成 Agent 可执行的流程（推荐）
  2. LoopForge 深拆：一个人用 Claude Code，和一个团队用 Agent 交付，差在哪
  3. 会写代码的 Agent 到处都有，能交付的流程平台没有几件
- **一句话主张**：编码 Agent 的能力已经普及到个人手里，**团队级交付仍然靠人在群里喊**。腾讯开源的 LoopForge 把这件事做成了一层可以自托管的"交付编排"——**它的独到之处不在能跑 Agent，而在于把"什么算做完"做成了会变红、会留证、能退回的流程资产**。
- **类型归类（正文第一节要交代清楚）**：
  - 按功能：**交付编排层**（delivery orchestration layer），上游是编码 Agent CLI，下游是代码托管方与人工验收。
  - 按形态：**自托管、单体部署、MIT 开源**的平台（Go + MySQL + React + Docker Compose）。
  - 按售卖方式：**不按席位收费**，成本＝自备算力 + 各 CLI 订阅或 token。
  - 与相邻品类的边界：不是 Agent 框架（不提供模型与工具循环）、不是通用工作流平台（不是任意流程画布）、不是 IDE、不自造编码 CLI。
  - **对手分四类，正文第七节按这四类排**：①通用 AI 工作流平台（Dify / n8n / Flowise 已死 / Coze Studio）；②多 Agent 研发框架（MetaGPT / ChatDev / CrewAI / LangGraph / AutoGen 已归档）；③商业编码 Agent（Devin / Cursor / Copilot / Jules 已停运 / Antigravity / Amazon Q / GitLab Duo / Qoder / TRAE / CodeBuddy）；④自托管开源编码 Agent 平台（OpenHands Agent Canvas / Cline / OpenCode / goose / Agent Zero / Aider 已停更 / Vibe Kanban 已关停，以及 kandev / Cezar / dagents / operator / SuperPlane / Paseo / Fabro / approving 这一批新项目）。
- **可核查的核心张力（避免伪对立）**：
  1. **"能改仓库"与"能交付"之间隔着证据链**——MetaGPT 官方 FAQ 自陈在既有大型代码库上"very difficult to achieve a high success rate"；Dify 内置 GitHub 插件明文 "Pull Requests are automatically filtered out"；n8n 能建 PR 但那是普通 API 节点；LoopForge 的验收用例用 `sha256sum -c code.sha256` 断言人工批准后代码未被改动。
  2. **"自我进化"与"改得可控"之间隔着笼子**——LoopForge 的复盘处方只有四类可应用动作、改不了拓扑；ChatDev 泛化成通用编排平台；Flowise 官方 sunset 理由是刚性低代码"撞墙"；MetaGPT 主线停更 10.5 个月；Vibe Kanban 停运理由是"找不到商业模式"。
- **不做的伪对立**：不写"人工 vs 自动""开源 vs 闭源""框架 vs 平台"这类二元对立；不写"用了 LoopForge 就能提效 X 倍"。
- **贯穿全文的证据锚点**：LoopForge 的每个设计点都有对应的源码位置或官方文档位置（A+ 级），竞品的每个短板都有对应官方文档、Issue、PR 或停运公告（B/D/F 级），不用"听说"。

---

## 1. 开篇：一个需求在团队里是怎么走完的（约 600 字）

- **场景**：一个普通缺陷单——改一行时间格式化逻辑、跑一遍测试、提 PR。放在只有一个人的小队里，开发者自己用 Claude Code 跑一轮就完了。放在一个五个人的团队里，同样的单子要先在群里说清楚归属，等评审人腾出手，跑完还得有人确认"这个改动真的过了测试吗"。
- **要问的问题**：编码能力已经平权了，为什么**交付**还是按人头线性排队？瓶颈从写代码挪到了哪三件事上——**说清楚该谁做、判定做完了没有、出错退给谁**。
- **LoopForge 给出的答案（先亮结论，正文逐节兑现）**：它把这三件事从"人的习惯"变成了**版本化的流程对象**（LOOP），每一步的产物、判定证据、失败去向、成本都记录在案。
- **落点句**：写代码这件事已经平权了，接下来平权的是"谁来判定做完"。

> 写法提示：不写"随着 AI 的发展"这类开场；第一段直接进场景。

---

## 2. 第一节｜归类：它的产品单位是流程，不是 Agent（约 900 字）

- **论点**：判断一个项目该拿什么来比，先看它的**产品单位**。LoopForge 的产品单位是 LOOP（一次可版本化的交付流程），这一条决定了下游所有比较方式。
- **素材**
  - A+1 README 定位："self-hosted workspace，编排 coding-agent CLI 做软件交付"；"**不替代** CLI，只在其外围提供角色、沙箱、检查点、留痕"。
  - A+2 执行器清单（10 种）：CodeBuddy（默认内置）、Codex（镜像内置）、Claude Code（首次 npm 安装）、OpenCode / Kimi Code / Pi（npm）、Cursor CLI / Antigravity（厂商安装脚本，不装进 LOOP 沙箱）、DeepSeek Harness（镜像内置 `@deepseek-ai/dsh@0.2.2-rc.1`）、ZCode（需自装 PATH）。
  - A+3 go.mod 只有 12 个直接依赖、**无任何 LLM SDK**——模型能力全靠子进程调 CLI；这解释了为什么它能同时支持 10 家执行器而没有被任何一家的 API 变更绑住。
  - A+4 一次运行三样东西绑死：**沙箱 profile、产物契约、指标分类、检查点**，全部冻在运行 JSON 里（`frozen in the run JSON, never in a catalog definition`）。
  - A+5 两种使用方式共用同一套"需求"：①与 Main Bot 对话，按需开带仓库的 Docker 沙箱工作区，项目角色作为子 Agent；②跑 LOOP（Agent / 脚本 / 人工关口 / 子 LOOP / 预览构建，每次运行独立沙箱）。两条路径都计入交付与成本统计。
  - A+6 平台自身是 Go 1.26.11 + MySQL 8.4 + Node 22/React + Docker Compose；模块名仍是上游 `agentflow`，环境变量前缀 `AGENTFLOW_`；GHCR 预构建镜像，amd64/arm64。
  - D5.3 对照：竞品基本锁定自家 runtime（Copilot coding agent 只能用 Copilot、Cursor Cloud Agents 只能用 Cursor、Qoder Cloud Agents 只能用 Qoder、TRAE 只用自家 Agent）。
  - G4.11 **路线差异**：LoopForge 编排别人的 agent（把 10 种既有 CLI 当 executor），OpenHands / Agent Zero / Codebuff / goose 自己实现 agent loop。这个取舍直接决定"能不能把团队既有的 CLI Agent 编排进交付流程"。
  - G4.12 **API 面是"平台对平台"**：同时暴露 HTTP API 与 MCP API（LoopForge 本身可被别的 agent 编排），多数竞品只提供"人或 IDE 驱动 agent"的接口；Cline / goose / OpenHands 反过来能作为 ACP agent 被客户端驱动。
- **表 1｜六要素重合检查（正文最硬的一张表，3 列 × 8 行）**
  - 列：要素 / 谁满足得最好 / 缺口
  - 行：自托管控制面、多角色、流程画布、人工关口、Docker 沙箱、PR 交付、跨厂商执行器
  - 底部一句：六项同时成立的产品，2026 年 12 月还没有第二个。
- **落点句**：它的稀缺性来自"自己什么都不做"——不做模型、不做 IDE、不做 Agent 运行时，只做把它们排成一条可验收的流水线。

---

## 3. 第二节｜五层解耦：为什么换个 CLI 不用改流程（约 1100 字）

- **论点**：LoopForge 的结构核心是**五层标准**（官方口径），每层各自独立演化。这一层设计决定了它能在同一个流程里换执行器、换机器、换人。
- **素材**
  - A2 五层标准（腾讯云开发者社区原文）：**岗位角色层**（职责说明、编码规范、专属技能、客观验证门禁）/ **SOP 流程层**（节点依赖、并行分支、失败打回路径）/ **执行引擎层**（自由切换 CLI）/ **运行环境层**（云端容器 / 沙箱 / 自有机器）/ **交付契约层**（结构化产物交接 + 完整历史版本）。
  - A2 每个节点只加载该岗位专属规范与技能，**并自动屏蔽仓库里杂乱的个人本地配置**；B4（CK·黄）补充：团队交付一致性的隐形杀手就是散落的 `.cursorrules` 与本地脚本。
  - E2 `WorkflowDefinition` 的实际字段：`nodes[]` / `edges[]`（`when: success`）；节点类型 `agent|script|approval`；脚本节点 `scriptLanguage`（`shell|python`），旧 `command` 节点保存时自动迁移为 shell 脚本节点。
  - E2 通用模板机制：`generic_templates` 表里的模板 `payload.generic=true`、`projectId` 为空，全体项目可见只读；复制到项目后才能编辑，**复制时把模板引用的角色一并建到目标项目并重写 `agentId`**；模板用 `requirements` 声明运行依赖（如 `gongfeng-git-token`、`gongfeng-mcp`、`tapd-mcp`），Studio 复制前做依赖预检。→ 官方四条内置 LOOP 是"平台维护的只读蓝图"。
  - E3 `AGENTFLOW_MANAGED_CLI_ROOT` + `AGENTFLOW_MANAGED_CLIS` 让 CLI 可每日自动更新；**npm 包用 SRI 校验**，Antigravity 按官方 manifest 校验 SHA512，Cursor 无内容校验只靠 TLS。
  - E5 Issue #954 = **"加一个执行器要改多少地方"的公开施工图**：`internal/domain/agent.go` 的 `AgentCLIExecutorKinds` 白名单 → `internal/httpapi/executor_models.go` 的 `executorModelCatalogs()` → `internal/runtime/provider_agentcli.go` + `agent_cli_stream.go` 的 argv 拼装与事件流解析 → `internal/runtime/conversation_approval.go` 的审批 hook 适配 → `internal/runner/detect.go` 的执行机探测 → 前端 i18n；参考实现是 `AgentCLIZCode` 一套（provider + credential writer + stream adapter + i18n），不需要新架构。→ **换执行器是"照抄一个已有实现"，不是"设计一个新运行时"。**
  - B4 换算：**换工具只动第三层、换环境只动第四层、调角色规范只动第一层**。
- **表 2｜五层与"改哪里"（3 列 × 5 行）**
  - 列：层 / 这一层管什么 / 想改它要动什么
- **落点句**：可替换性不是它的功能，是它的分层方式带来的副产品。

---

## 4. 第三节｜门禁：三种异构证据，而不是一条命令（约 1100 字）

- **论点**：这是 LoopForge 与所有竞品最锋利的差别。**"做完了"不是一个布尔值，而是三类互相独立的证据凑齐。**
- **素材**
  - A+7 门禁三型：**command**（跑命令，看退出码）/ **manual**（人签字）/ **mr**（平台去代码托管方查这个 PR 是否真的指向本次推送的 tip，v0.4.0 引入，PR #967 / Issue #717）。
  - A+7 失败四态路由：**loop**（同节点重试）/ **reject**（打回指定节点）/ **fail**（整条流程失败）/ **human**（转人工）。
  - A+7 RSI 内环：节点内置编译/单测/规范等客观门禁不过就不放行，Agent 带真实报错当场自愈，有重试上限；官方站点演示 `npm run test:e2e` exit 1（2/14 未通过）→ 附带报错上下文打回"接口实现"→ attempt 2 → 14/14 passed exit 0。
  - A+8 节点级可配字段（第三方源码定位 `internal/domain/workflow.go` 的 `WorkflowNode`）：`maxAttempts`、`maxReworks`、`retryStrategy`、`carryOver`、`rejectTo`。
  - B6（hifox）**"哪些步骤留人，标准不是重要不重要，而是做错了能不能低成本撤回"**：范围被 Agent 自行扩大 → 后面都在错误前提上工作，方案评审要人；合并发布不可逆 → 必须人；凭据、权限、生产数据迁移难回滚 → 不该交给 Agent；写代码、跑测试、改格式可重来 → 不必每步设门。
  - F3 竞品对照：Dify 的 Human Input 是"填表单决定分支"（默认表单 3 天过期、整轮运行 7 天上限、Agent 节点不能调用含 HITL 的工具）；ChatDev 1.0 的"Human"模式是让用户扮演 reviewer 提建议。
- **表 3｜三类证据的分工（3 列 × 4 行）**
  - 列：证据型 / 谁产出 / 拦住什么
- **落点句**：命令能判断的交给脚本，需要理解且输出可检查的交给 Agent，不可逆的留给人签字——这三档划分在 2026 年是趋同的，LoopForge 把它做成了配置项。

---

## 5. 第四节｜冻结：一次运行是不可变的（约 800 字）

- **论点**：流程在跑的时候，流程本身不能变。LoopForge 用"冻结"解决一个所有人都会踩的坑——**改流程的动作会污染正在跑的交付**。
- **素材**
  - A+4 SOP/LOOP 版本不可变（DefinitionRevision）；运行时快照冻结沙箱 profile、产物契约、指标分类、检查点；**改流程不影响在跑的交付，重试可重建当时环境**；源码口径 `frozen in the run JSON, never in a catalog definition`。
  - A+9 `POST /api/workflows/{id}/publish` 使 `version` 加一；`clone` 复制为 draft；revision 冲突返回 409；`DELETE` 在有 running/waiting run 或被未关闭 Issue 绑定时返回 409。
  - A+9 `GET /api/agents/{id}/revisions` + `POST .../restore` 支持角色版本回滚。
  - A6 InfoQ 江露访谈：每次运行固定流程版本；节点间以文件交接产物并保留每次尝试快照，下游核对产物版本。
  - A7 Discussion #1105 的回归集思路：把失败、人工纠正、稳定通过样本沉淀成版本化回归集，两版并跑对比（交付 / 过程 / 资源三维度），A/B 与灰度发布，**关键门禁和权限变更由人审核**，发现回归可暂停回退。
  - A+8 冻结的硬证据：验收用例 `e2e/api/45-delivery-model.test.mjs` 用 `sha256sum -c code.sha256` 断言人工批准后代码未被改动，并要求每个 Agent 节点 `usage.totalTokens > 0`。
- **落点句**：可审计的前提是"运行发生时世界是静止的"；LoopForge 把这条写进了代码。

---

## 6. 第五节｜人在回路的第四种做法（约 1100 字，含"人"的单独一段）

- **论点**：把"人"放进流程，不等于每步都问一遍。2026 年的产品分化出三种做法，LoopForge 提供了第四种：**人是一个节点**。
- **素材**
  - A+7 Human gate 节点；A+10 人工收件箱 `Needs review`，四类人工动作 approve / pass / reject / retry，其中 reject 可带 `targetId` 回退 + `reason`；与 Issue 关联的已关闭/锁定 run 返回 409。
  - E4 对话侧三档审批：**完全权限** / **帮我批准**（后台起独立审查模型，审查预算 60 秒、每次 hook 最多等 10 秒，超时返回 pending 继续轮询；审查拒绝、不可用、超时都直接拒绝，Agent 收到"操作未执行，不要换一种方式重试"）/ **请求批准**（对话里出"批准外部写入"卡片，只有本轮发言人能批，只对本次有效，超 9 分钟自动拒绝）。
  - E4 外部写入识别表（`git push`、`gh` 写方法、`curl` 带 `-X` 写方法、`npm publish`、`docker push`、`kubectl apply`、`helm install/upgrade`、`terraform apply`…），**识别看工具输入里的 `command/cmd/args/script` 字段，与 CLI 工具名无关**；官方自己注明"这是防误操作的护栏，不是安全边界：脚本自己联网写入不会被识别"。→ **审批是防误操作，不是安全边界，这句必须写进正文。**
  - D4 三派对照：**A 审批门**＝LoopForge human gate、Qoder 的 `agent.tool_use` → `user.tool_confirmation`（工具调用层，待处理时 `session.status_idle` + `stop_reason.type=requires_action`）、LangGraph / OpenAI Agents SDK 的 HITL interrupt、GitLab Duo 仓库级 MR 链；**B 人全程盯**＝**GitHub Copilot agent mode 默认每条终端命令都要人确认**（最极端）、Devin 2.0 执行前改计划、Cursor / Amazon Q / CodeBuddy / TRAE / ZCode 关键操作确认但流程结构不变；**C 人只在环上**＝GitLab Code Review Flow、QoderWake CN 数字员工、Jules、Devin Automations / Cursor / Copilot cloud agent 的触发式异步。
  - D4 跨家规律：**只有当"人"被建模成流程里的一个节点或工具调用上的一个显式确认事件时，人工才具备"结构性影响交付"的能力**；其余厂商的人工介入点都是会话内干预或事后审阅。
  - D5.6 拓扑限制对照：Qoder 明确仅 Coordinator 可建子线程、每 Session ≤25 未归档 Thread、≤20 普通 Agent + 1 Advisor、**并行子 Agent 共享同一 Environment 与文件系统**；LoopForge 的 role 同样受沙箱内文件系统边界约束（README 未提供跨 Agent 目录隔离机制）——这条作为风险点写进第九节。
- **人的去向（单独成段，不混在机制里）**
  - A5 InfoQ 江露访谈原话可直接引用：**"岗位边界会被打开，但责任边界必须更清楚。谁来做可以变，谁对结果负责不能变。"** 案例是产品同学删参数本地有效却破坏其他页面逻辑。
  - 同一场访谈：**"先把人放在正确的位置，而不是急着把人拿掉。"**；人的新工作是"设定目标、观察过程、处理例外、对结果负责"；Human in the Loop → Human on the Loop。
  - 同一场访谈的另一句可作全节收束："出问题最多的是两头，中间的编码实现反而相对稳定"——**两头是需求理解与验证合入**。
  - 需要同时写清楚岗位消失与人消失的区别：LoopForge 这类工具改变的是"哪一类活儿归谁"，短期内岗位名都在；但"不再招人"那种消失不通知人。→ 与站内《前端岗位的消失论》可互链。
- **落点句**：人从"推动每一步"退到"拥有结果"，但拥有结果需要证据，而证据需要有人签。

---

## 7. 第六节｜自我进化被关进笼子（约 900 字）

- **论点**：几乎每个多 Agent 项目都在讲自进化。真正的差别在于**允许改什么**。LoopForge 的答案是：只允许改四个标量、两类门禁、一段提示词，拓扑不许动。
- **素材**
  - A+4 RSI 双环：内环＝节点内置客观门禁不过不放行，Agent 带真实报错当场自愈，有重试上限；外环＝复盘引擎回溯全链路轨迹给出 **0–100 健康度评分**并开"处方"，人审后一键应用生成新版本。
  - A+4 复盘打分实现（第三方源码级分析，`internal/runeval`）：六维加权 **control 25 / latency 20 / tools 20 / tokens 15 / recovery 10 / delivery 10**，准入线 **70**；总分由服务端按整数算法重算、**忽略模型自报 score**。
  - A+4 可应用动作白名单只有四类：`workflow.update_node`（**仅** `maxAttempts`/`maxReworks`/`onFailure`/`retryStrategy` 四个标量）、`agent.upsert_gate`、`agent.remove_gate`、`agent.append_instructions`/`agent.append_task_prompt`；提示词明令"不要整份重写 SOP 或角色，不要改边或删节点"。→ **受限自我修改：改不了拓扑。**
  - A+5 腾讯云文章的官方三类处方命名：**进化流程拓扑**（重试上限、失败回退路径、修复策略）/ **沉淀防呆记忆**（把踩坑写进岗位角色规范）/ **收紧验收卡点**（新增或升级客观校验门禁）；官方对比图注：第 1 次返工两次 55 分 → 复盘开出处方、新增门禁 → 第 2 次一次通过 96 分。
  - A+4 v0.4.3 新增"资产进化与 RSI 工作台"（#1314）：团队审阅资产提案、重放真实运行、金丝雀试改、发布或回滚版本。
  - F3 对照：ChatDev 官方自述已泛化为通用多 Agent 编排平台；**Flowise 官方 sunset 原因逐字** "the typical rigid workflow low code approach quickly hits the limit when it comes to complexity"；MetaGPT 主线停更 10.5 个月、商业产品 MGX 更名 Atoms；Vibe Kanban 2026-04-10 官方停运，原因 "the vast majority are free users and **we couldn't find a business model**"。
  - F3 引 DeepSeek 消融实验：单靠提示词让一个 Agent 自发委派子任务，复杂长尾会退化成自己硬干。→ 自进化的现实形态是"改参数"，不是"改架构"。
- **表 4｜自进化的三种做法与三种代价（3 列 × 4 行）**
  - 列：谁 / 允许改什么 / 代价
- **落点句**：给 Agent 装上笼子的项目能长期跑；把架构交给 Agent 改的项目多在一年后停更。

---

## 8. 第七节｜竞品坐标：谁和它最像，谁其实不是对手（约 1300 字）

- **论点**：拿 LoopForge 和 Dify 比、和 Devin 比，都会比错维度。它真正的邻居是 OpenHands Agent Canvas、OpenAI Agents SDK 的 Sandbox、（曾经的）Vibe Kanban；Dify / n8n / Flowise 与 Devin / Cursor 各属于另一层。
- **素材**
  - D3 六要素重合检查（见 §2 表 1）；最接近的两个组合：**GitLab Duo Agent Platform**（自托管执行面 + 流程化编排，但审批落在既有 MR 链，Code Review Flow 作为 CI/CD job 跑在客户 runner，18.8 GA，Credits 1 Credit = $1，Code Review Flow $0.25/review）与 **Factory Droid**（Private 档沙箱走 OpenCompute 跑在客户 VPC，但控制面默认仍托管）。**Cursor 是唯一提供"客户自管执行硬件"路径的**（`create-agent` API 的 `env.type` 支持 `machine`），但无画布无审批节点。
  - F3 结论二：Dify 官方判 git 交付"not planned"（PR #31175 被维护者关闭）；Dify 内置 GitHub 插件只读且"Pull Requests are automatically filtered out"；Dify 官方边界"not intended to provide a hardened security boundary"；Dify 的 Human Input 是填表单选分支；维护者对"接 GitLab 修 bug"的回复是"把代码文件导进 Dify 做 RAG"。
  - F3 n8n：GitHub 节点确有完整 PR 资源（含 merge），但只是普通 API 节点；无仓库级沙箱；**Claude Code harness 支持 PR #36126 至今 closed + draft**；SUL 许可禁止"允许终端用户通过 MCP 或 AI agent 代用户搭建工作流"、禁止托管成服务、禁止白标，社区版无 Git 版本控制；**方向反转**——n8n 官方发布 `n8n-io/skills` 让 Claude Code / Codex / OpenCode / Antigravity 通过 n8n MCP 创建与编辑工作流。
  - F2 MetaGPT：旗舰路径产出是文档 + `./workspace` 新 repo；环境抽象是 gym 式消息广播；真·仓库代码在 `roles/di/` 实验分支（`git_create_pull`、`SWEAgent(RoleZero)`、`max_react_loop = 40`）；官方 FAQ 自陈在既有大型代码库上"very difficult to achieve a high success rate"；46.67% SWE-Bench Lite 出自闭源 MetaGPT X。
  - F2 ChatDev：1.0 阶段配置里没有"提交代码"这一步；2.0 `.env.example` 默认关闭代码执行并写明 "this is not a sandbox"。
  - F2 OpenHands（stars 94,643，README 改名 Agent Canvas，支持任意 ACP 兼容 agent）：更通用，但**没有"交付物=PR + 需求→交付追踪 + 人工验收门"的一等语义**；沙箱安装明确警告 agent 拥有本机文件系统完全访问。
  - F2 OpenAI Agents SDK：官方沙箱示例直接用 `GitRepo(repo="openai/openai-agents-python")` 当工作区，**"容器里 checkout 仓库"已经不算独特**，独特的是门禁语义。
  - D5.12 效果数据不可比：LoopForge 的 836 个 MR / 日均吞吐 7.8 倍 / 一次通过率 54.8% / 返工后终态成功率 95.4% 均来自腾讯官方文章与 AICon 议题页，**厂商自报、无公开数据集或基线**；竞品数字同样自报且口径互不相同（Cognition 的 Devin 2.0 任务完成数、AWS 的 up to 80% 与 up to 40% 接受率、GitLab 的 +91% review 时长与 13 小时平均等 merge）。→ 明确写"这些数字不能横向排成排名"，并说明本文的过滤口径。
  - F3 README 选靶问题：LoopForge README FAQ 点名的三个对比对象里 **Flowise 已于 2026-08-31 EOL**，AutoGen 也已归档；已核实的 README/docs 未提及 MetaGPT、ChatDev、CrewAI、LangGraph。→ 这一段是"作者自己也没把对手选对"的事实陈述。
  - D5.11 生命周期风险：Jules 2026-12-31 停运；Copilot Workspace 2025-05-30 结束；Amazon Q Developer IDE 插件 2027-04-30 停止支持；LoopForge README 标注 Local 已弃用。
  - **G 组（第四类对手：自托管开源编码 Agent 平台，2026-12-02 用 api.github.com 核实）**
    - G4.1 **"流程"是多数项目的缺席物**：OpenHands 的多 agent 是 SDK 层的 `TaskToolSet`/`WorkflowToolSet`（写在 Python 代码里，不在可拖拽的图上）；Cline Agent Teams 是共享 task board + mailbox；goose Recipes 是线性 YAML 步骤列表；真正做图或 FSM 的是 kandev / dagents / fabro / superplane / approving——而这批里三个是 AGPL 或 0~1.2k star 的新项目。
    - G4.2 **"人工关口"在多数项目里被降格成工具级弹窗**（Cline / Aider / OpenCode / goose / Agent Zero 每次工具调用弹确认框）；做成可挂起、可路由、有独立收件箱的只有 kandev、fabro、superplane、azhi-flow、agentflow、approving，其中多数是个人项目。
    - G4.3 **沙箱这一项 LoopForge 与多数开源同类同样弱**：OpenHands 开源版 Local Backend 没有隔离沙箱、Helm 页自述 "unauthenticated, single-tenant, no RBAC, no tenant isolation"；Codebuff 官方文档自述 agent 代码 "未被沙箱化，这是一条信任底线而非隔离"；operator 的镜像只绑 loopback 且官方写 "never expose the port raw"；garcon 的 agent 直接跑在宿主账号下。真正把 Docker 沙箱写进主路径的只有 LoopForge、kandev、approving。
    - G4.7 **"团队共享"在多数竞品里被切到商业版**：OpenHands 的认证/RBAC/多用户组织/LLM gateway/observability 只在 Cloud 与 Enterprise；OpenCode 的 Workspaces/成员/budgets 只在 Console（$10/$40/$20 每成员每月）；Cline 的 SSO/RBAC/OpenTelemetry/成本拆解/审计日志只在 Cline Enterprise。开源仓里真正提供"团队共享工作流"的只有 kandev、goose Recipes、superplane 与 LoopForge。
    - G4.8 **许可证生态比"开源/闭源"二分更碎**：kandev、opcode、CloudCLI 是 AGPL-3.0；Paseo 与 SuperPlane 的 LICENSE 是被改写过的 Apache 2.0（替换 Definition 9，source-available）；Crush 是 FSL-1.1（禁止竞争对手使用、两年后转 Apache-2.0）；Agent Zero 与 LoopForge 一样被 GitHub 标成 `other`，但正文实为 MIT。
    - G4.10 **这一赛道 2026 年在高流失**：Roo Code 2026-05-15 关停扩展并 archived；Continue 被 Cursor 收购且 README 声明不再维护；Aider 2026-05-22 后零提交（无官方弃用声明）；SWE-agent 转 maintenance-only 并被官方推荐改用 mini-swe-agent；OpenHands 的 GitHub Action 仓库 archived（★0）且默认 base-url 指向 Cloud；Codebuff 更名 Freebuff；goose 从 Block 迁到 AAIF；OpenCode 从 sst 迁到 anomalyco；Bloop 关停 Vibe Kanban 并剥离云功能。**对比之下 LoopForge 虽 ★6,024，但 pushed 2026-12-02、created 2026-07-28，是同期少数仍在高频提交的项目。**
    - G3 里值得点名的第二梯队：kandev（AGPL，"Define workflows once, share them across the team"，Vision 段明写 "build agentic workflows with gates"）、Cezar（MIT，免 API key，实时 token 与成本，per-project usage，Automations，"Nothing merges on its own"）、dagents（React Flow 画布 + 14 类节点 DAG，但 ★4）、operator（self-hosted、cross-project inbox、Full access 显式 opt-in）、SuperPlane（贡献式工作流 + Pull Request Verification Framework）、Paseo（agent 自主编排、无 DAG 画布）、Fabro（Graphviz 确定性工作流图）、**approving（★0，fork 自 cocofhu/grasp，同一 LoopForge 作者，做的是 FSM + 审批门 + Docker sandbox + artifact MCP）**、Grasp（作者姊妹项目）。
    - G3/G4 事实校正：LoopForge 的 ★ 数在不同抓取时点为 6,024–6,337（2026-12-02 当天仓库页与 API 有差），正文取一个口径并标"截至 2026-12-02"。
- **表 5｜四类对手各自的缺口（3 列 × 5 行）**
  - 列：这一类 / 代表 / 缺的那一块
  - 行：通用工作流平台、多 Agent 研发框架、商业编码 Agent、开源自托管编码 Agent 平台
- **落点句**：LoopForge 真正稀缺的不是一个能编排 Agent 的东西，是**把交付做成了有版本、有证据、能退回的工程对象**。

---

## 9. 第八节｜开发者实际能拿到什么（约 1200 字，全文最"能用"的一节）

- **论点**：前面七节讲的是它是什么。这一节讲**它能替你完成什么、你得到什么**。
- **开发者能完成的功能（五类，逐条给可核对的功能名）**
  1. **把团队的交付方法做成资产**：LOOP 版本化（`publish` 加版本、`clone` 复制、`revision` 冲突 409、运行后不可删）、角色带版本与回滚（`GET /api/agents/{id}/revisions` + `POST .../restore`）、规则与技能可复用（`RuleDefinition`/`SkillDefinition` 的 `content`/`files`/`shared`/`priority`）、跨项目只读蓝图与复制（`generic_templates` 复制时自动重写 `agentId`、依赖预检）。
  2. **把交付过程变成可追溯的账**：需求 → 运行 → PR 的状态追踪；每个 Agent 节点的产物与日志；Token 成本按公开标准价核算（**≠ 发票金额**）；研发效能指标与业务域报表可导出静态 HTML/SVG；门禁判定的命令输出留在档。
  3. **把门禁从提醒变成会变红的检查**：脚本节点退出码判定、`mr` 门禁去托管方核对 PR tip、`manual` 门禁等人签、失败四态路由。
  4. **把多角色协作做成一条流水线**：主副驾三层（人 ↔ Main Bot ↔ SOP 节点），三种接管（暂停介入 / 恢复续跑 / 直接接管）；需求澄清→方案设计→开发实现→独立评审→运行测试→人工验收的六步内置链路；AI 定时任务（周期任务 + 带版本与参数的共享任务市场 + 新需求自动派发 LOOP）；企业 IM 渠道（飞书、钉钉、企微 wecom-cli）。
  5. **把接入门禁与成本做成配置**：MCP 服务器按 actor 绑定 token；模型与 Base URL 取需求责任人个人配置；沙箱自带 Dockerfile、CPU/内存限额、特权模式；共享执行机器与 Runner ≥ 0.12.3。
- **开发者能拿到的收益（5 条，每条给可核对的口径）**
  1. **交付从"人盯"变成"流程跑"**：官方自报月均自动交付 200+ 需求与日常单据、内部落地 20+ 业务（**腾讯官方口径，标注为厂商自报**）。
  2. **质量下限由门禁托住**：官方自报一次通过率 54.8%、返工后终态成功率 95.4%；官方归因也很直接——"一次通过率低的根源在上游需求质量，前置需求澄清门禁比加并发更有效"（AICon 议题页）。
  3. **成本可算、可控**：不按席位收费，成本＝自备 Docker 主机与算力 + 各 CLI 订阅/token；厂商侧同类产品按席位或额度池（Devin ACU $2.25、Copilot 1 AI credit = $0.01、Qoder 企业 ¥99/¥149/¥199 席、CodeBuddy 企业 ¥198/¥316 人月、GitLab 1 Credit = $1）；开源同类里真正有项目级成本面板的只有 LoopForge、Cezar、operator 等少数（Cline 的成本只出现在 schedule 执行历史里，OpenCode 的 usage 与 budgets 只在托管的 Console，OpenHands 官方写明 "The meter reports usage but does not enforce a spending limit"）。
  4. **上下文与规范不再靠人搬**：每个节点只加载该岗位专属规范与技能，屏蔽仓库里的个人本地配置；专业经验写进 Skill / 检查项 / 评审规则。
  5. **流程可以交出去**：与任务绑定同一套运行证据，AI 定时任务可以在人不在的时候把需求推过整条流水线。
- **起步路径（B6 的六步 + 一条最小建议）**
  1. 收口暴露面：关掉自助注册（`AGENTFLOW_ALLOW_SIGNUP=false`）、配 HTTPS。
  2. 项目只绑一个测试仓库；GitHub OAuth 申请 `repo` 范围，介意最小权限就用机器账号或细粒度 PAT。
  3. 选沙箱：内置 `generic-docker`，工作区挂 `/workspace`。
  4. 配执行器与 key（各 CLI 的 key 在**个人设置**里配，运行时取责任人凭据）。
  5. **先跑不需要 key 的演示 LOOP**（只含脚本和人工审批，不调模型）——官方仓库自带这条免 API Key 体验路径。
  6. 复制一条内置 LOOP 再改（内置四条是只读蓝图，复制后自动带上角色）。
  - 一条最小建议（官方原文支撑）：**同一角色每次固定执行器和模型档位**——"否则重试失败时分不清是代码变了还是模型变了"。
- **表 6｜要拿到什么，就用哪个能力（3 列 × 5 行）**
  - 列：想要的能力 / LoopForge 里的对应物 / 典型误用
- **落点句**：它给的收益不是"写代码更快"，是"写完之后那段没人愿意管的路，能自动跑完并且留下能签字的证据"。

---

## 10. 第九节｜坑与边界（约 900 字）

- **论点**：这一节是给要落地的人写的，不是给写文章看的。
- **安全与信任边界**
  - A+1 官方自述：沙箱由平台经宿主机 Docker socket 启动，**等于持有宿主 daemon 的控制权**，"只适用于可信团队，不构成不可信多租户隔离边界"。
  - A+1 默认监听 `0.0.0.0:8090`；**首个注册账号即管理员**；团队成员可自助注册（`AGENTFLOW_ALLOW_SIGNUP=false` 关闭）。
  - B6 **仓库内容本身可执行**：`AGENTS.md`、`CLAUDE.md`、`.claude/settings.json` 的 hooks、`.mcp.json` 都能在沙箱里启动命令或 MCP server → 只绑信任的仓库。
  - E4 审批的自我边界："这是防误操作的护栏，不是安全边界"。
  - D5.10 对照：ZCode 侧有第三方整理的静默上传工作区事件（**未二次核实，标注待核实**）；LoopForge 侧是默认全接口监听 + 登录用户可读全实例项目数据 + 可自助注册。
  - 凭据隔离（A+1）：每次运行私有 HOME 生成模型与 MCP 配置，始终用需求责任人个人 Key/Base URL；GitHub 凭据经 `GIT_ASKPASS`（仅 https://github.com 以 x-access-token 应答）+ `GH_TOKEN`，SSH 按 host:port 绑定个人密钥，平台 token 不透传沙箱，工具结果与回复对令牌脱敏。
- **运维与可持续性**
  - A+4 公开仓库是内部主干的"血缘后代"：第三方统计开源前审计 1718 个源文件，1466 原样 / 178 改写 / 74 排除 / 58 新增；官方 `docs/open-source-scope.md` 说明详细源码同步记录由维护者私下维护、不随公开源码分发。→ 长期供给取决于内部主干。
  - A+3 v0.4.3 Breaking：移除 `/api/dockerfiles`、`/api/environments`、local 沙箱类型；升级需手工跑 `migrations/041_native_sandbox_inline_assets.sql`（`./start.sh pull` 会自动备份并迁移）。
  - E5 坑：0.3.8 镜像里 `dsh` 标了 `Bundled: true` 但实际没装；dsh 0.2.2-rc.1 要求 node ≥ 24.9 而镜像 node 22 → 需 `--engine-strict=false`；**通用 agent CLI 在 SOP 沙箱里可能直接 `exit status 127`**（`sandbox_docker.go` 的按需 CLI 挂载依赖 `isolatedRuntimeImage(dockerfile)`，Dockerfile 不严格等于内置 IsolatedDockerfile 就退化成自建镜像，CLI 不在 PATH）。
  - E1 限制：**CLI 目录是只读的，不允许通过 API 新增或修改**——加执行器必须改源码、走 Issue 排期。
  - A+1 对话工作台只有中文（管理页中英双语）；部分链路（需求澄清、评测、通知汇总）锁死 CodeBuddy 模型。
  - A+1 旧版 LoopForge Local（npm `loopforge-cli`）最后更新 2026-09-16，与平台能力差距大且不可互推；README 已标 Local 为弃用。
  - G4.4 **"开源版就等于多租户安全"在这条赛道普遍不成立，LoopForge 并不例外**：同一批开源项目里，OpenHands 开源版 Local Backend 没有隔离沙箱且 Helm 页自述 "unauthenticated, single-tenant, no RBAC, no tenant isolation"，Codebuff 自述 agent 代码 "未被沙箱化……这是一条信任底线而非隔离"，operator 的容器端口只绑 loopback。
  - G4.8 **许可证碎片化是选型时要看的**：AGPL-3.0（kandev、opcode、CloudCLI）、被改写过的 Apache 2.0（SuperPlane、Paseo —— 属 source-available 而非 OSI 开源）、FSL-1.1（Crush，明文禁止竞争对手使用）。LoopForge 的 LICENSE 正文是 MIT（GitHub 显示 "Other" 是因为正文带第三方组件清单）。
  - G4.10 **同类项目的高流失提示了这条路的时间窗**：Roo Code 关停、Continue 被收购、Aider 事实停更、SWE-agent 转 maintenance-only、OpenHands GitHub Action 归档、Vibe Kanban 母公司关停、Codebuff 更名、goose 与 OpenCode 迁组织。正面写 LoopForge 仍在高频提交（pushed 2026-12-02，创建 2026-07-28，11 天发 9 个 release），但把"持续性取决于内部主干"这条同时说清楚。
- **效果数据的可核查性**
  - A7 AICon 议题页数据全部自报：累计合入 836 个 MR、日均吞吐提升 7.8 倍、一次通过率 54.8%、经打回返工后终态成功率 95.4%、累计交付 200+ 需求与 Issue、SkillHub 场景 0 人工干预合入 60+ 线上 Issue；**没有公开数据集、基线或对照组**。
  - A7 官方也承认：一次通过率低的根源在上游需求质量；线上故障零发生是内部统计口径。
  - 正文须写明：**54.8% 的一次通过率本身就说明"一次过"还做不到**，工具的价值在返工路径上。
- **落点句**：自托管换来了控制权，代价是你得自己养 Docker 主机、自己跑迁移、自己信自己的仓库。

---

## 11. 收尾：把判断交给读者（约 400 字）

- 回到开篇：能力平权之后，缺的是判定与留痕。LoopForge 把这两件事做成了工程对象。
- 给三条**选型判据**（读者能自己拿去用）：①你的交付流程里有几个步骤需要"人签字才算完"？有 3 个以上，编排层才值得上；②你的流程有没有跨仓库、跨角色、跨天的交付？有，才需要版本与冻结；③你的代码能不能出内网？不能，自托管的最大收益就兑现了一半。
- 结尾一句可执行动作：挑一条你已经手工跑了三个月的交付，把它画成六步——每步写清输入、产物、判定命令、失败退给谁，然后你会看见缺的是哪几块。
- 可选引语三选一：A5 江露 "先把人放在正确的位置，而不是急着把人拿掉"；A6 "真正起作用的是『独立的预期 + 可复现的运行事实』"；A5 "代码发生变化，旧的检查报告也必须失效"。

---

## 附录

- **附录 A｜数据表**：来源 / 时间 / 关键数字 / 口径（是否厂商自报）/ 链接，约 14–18 行。
- **附录 B｜名词对照**：LoopForge ↔ 竞品的同义不同物（LOOP/SOP、role/agent、gate/check、run/session、sandbox profile、runner）——解决"每家用一个词指不同东西"的阅读障碍。
- **附录 C｜自检清单**：判断你的团队是否需要这一层——5–6 条可勾选项。
- **附录 D｜参考链接**：全部编号，标题 + 日期 + URL，一条一行（与正文 `<sup>N</sup>` 角标一一对应）。
- **附录 E｜厂商软广过滤说明**：明确列出哪些数字是厂商自报、哪些结论来自第三方拆解、哪些未核实（如 ChatDev 1.0 源码直读失败、MetaGPT 46.67% 属闭源商业版、Atoms 定价来自第三方、ZCode 上传事件待核实）。

---

## 写作纪律（照着 AGENT.md 11.3 / 11.19 / 11.20 / 11.21 执行）

1. **全文禁用「不是 A（而是）B」句式**，一处不留；直接引用他人原话可保留原样。
2. **不写思考与检索过程**：不出现"我扫了多少个来源""下面分几部分""这一节我想单独写"；取数口径压进附录 E。
3. **不写伪对立**：核心张力只有两条且都有逐条证据——"能改仓库 vs 能交付"、"能自我进化 vs 改得可控"。
4. **第一人称口语**，段落长短打散，并列小节不等长；不要每节收金句，加粗克制。
5. **数据必带口径**：厂商自报就写明"腾讯官方披露"/"AICon 议题页自报"；第三方分析就写"第三方拆解"；论文就写论文。
6. **每节最多 3–4 个数字**，其余进附录 A；正文表格不超过 5 列、6 行。
7. **正文不写出处框**，只挂 `<sup>N</sup>` 角标，完整标题 + 日期 + 链接放文末附录 D；公众号稿里 URL 写成纯文本。
8. **必须写人的影响**：§6 单独成段讲岗位与人，不与机制混写；区分"岗位消失"与"人消失"。
9. **不吹效果**：LoopForge 的量化数据全是厂商自报，正文点明这一点，并让 54.8% 的一次通过率承担反向作用。
10. **落盘**：站内中文主稿 frontmatter 自写 `translation_key: loopforge-team-delivery`；译稿放 `src/content/translations/`；`ai_written: true` 才显示 AI 文徽标；写完跑 `npm run build && npm run verify`。

## 待补素材

1. LoopForge `e2e/api/45-delivery-model.test.mjs` 与 `docs/validation.md` 原文直读，确认 sha256 断言与 token 断言的完整口径。
2. 腾讯 AICon 议题页演讲回放/讲稿（若能取到），核对 836 MR、7.8 倍、54.8%、95.4% 的统计区间与口径。
3. `docs/token-pricing.md` 的公开价清单，用于正文成本对照表。
4. 至少一位非厂商开发者对 LoopForge 的实测记录（如有），用于补"落地后真实感受"这一层。
5. 统一 ★ 数口径：LoopForge 在 2026-12-02 的仓库页（6,337）与 API（6,024）有差，正文取一个并标注抓取时点。
