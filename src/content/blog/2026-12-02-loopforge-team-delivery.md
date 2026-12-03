---
title: 'LoopForge：把团队的交付方法变成 Agent 能跑的流程'
date: 2026-12-02 22:00:00
categories: [AI]
tags: [AI, AI Coding, 大模型, 开发流程, 团队协作, 多智能体, 开源]
description: '编码能力已经平权，团队交付还靠人在群里喊。腾讯开源的 LoopForge 把判定与留痕做成了版本化流程。'
translation_key: loopforge-team-delivery
lang: zh
ai_written: true
image: /dist/img/cover-loopforge-team-delivery.png
---

一个缺陷单：改一行时间格式化逻辑，跑一遍测试，提 PR。

一个人做，开发者自己开 Claude Code 跑一轮就完了。放进五个人的团队，同样一张单子要先在群里说清楚归属，等评审人腾出手，跑完还得有人确认"这个改动真的过了测试吗"。

写代码这件事已经平权了。接下来平权的是"谁来判定做完"。

腾讯开源的 LoopForge 处理的就是这一段。它自称"把团队的交付方法，变成 Agent 可执行的 Loop"，实际形态是一个可以自己部署的工作台：干活的编程 Agent 由你选，它在每个角色的沙箱里改仓库、跑命令、提 PR；流程、门禁、留痕由平台管。<sup>1</sup>

团队交付的隐性成本几乎全落在三件事上：说清楚该谁做、判定做完了没有、出错退给谁。LoopForge 把这三件事从人的习惯变成了可以版本化的对象。

## 一、它的产品单位是流程

判断一个项目该拿什么来比，先看它的产品单位。

LoopForge 的产品单位叫 LOOP。v0.4.3 起官方把原来的 SOP 统一改叫 LOOP，API 路由和存量 ID 保持兼容。<sup>2</sup> 一个 LOOP 是一条能版本化的交付流程，里面挂五类节点：Agent 节点、脚本节点、人工关口、子 LOOP、预览构建。

官方 README 的定位写得挺克制：它不替代 CLI，只在 CLI 外围提供角色、沙箱、检查点和留痕。<sup>1</sup> 第三方拆解把同一件事归纳成四条判别式——独立执行环境、角色上下文分离、确定性门禁、可查的留痕。<sup>10</sup>

干活的是现成的编程 Agent CLI。内置十种执行器：CodeBuddy 默认内置，Codex 镜像内置，Claude Code 首次使用时 npm 安装，OpenCode、Kimi Code、Pi 走 npm，Cursor CLI 和 Antigravity 用厂商安装脚本装在沙箱外，DeepSeek Harness 镜像内置，ZCode 需要自己放进 PATH。<sup>1</sup>

平台自己不含模型能力。go.mod 只有 12 个直接依赖，里面没有任何 LLM SDK，所有模型调用都靠子进程调 CLI。<sup>3</sup> 这条约束的好处很实在：Claude Code 明天改 CLI 参数，LoopForge 不需要跟着发版。

两条使用路径共用同一套需求。一种是跟 Main Bot 对话，它按需开带仓库的 Docker 沙箱工作区，把任务分派给项目角色；另一种是跑 LOOP，每次运行独立沙箱。两条路径都计入交付统计和成本统计。<sup>1</sup>

技术栈是 Go 1.26.11 + MySQL 8.4 + Node 22/React，Docker Compose 一把起，默认监听 0.0.0.0:8090。仓库从 2026 年 7 月 28 日建库，到 12 月 2 日 star 数 6337、fork 881，最新 release 是 11 月 26 日的 v0.4.3。<sup>1</sup><sup>2</sup>

README 里有一份自问自答式的"为什么需要"。答案落在四条上：每一步都可重复，角色之间上下文互相隔离，人在回路之上，出问题能停下来查；技术栈和服务器都还在自己手里。<sup>1</sup>

文档还贴了一次真跑过的交付：四个 CodeBuddy 角色依次做规划、实现、独立评审、交付汇总，三个真实测试都通过，运行停在人工批准那一步，批准之后再验一次代码和验收结论是否一致。<sup>1</sup> 这个顺序值得抄：评审排在交付汇总之前，验收排在批准之后，两处都长在流程里，不长在群里。

| 要素 | 谁满足得最好 | LoopForge 的位置 |
| --- | --- | --- |
| 自托管控制面 | GitLab Self-Managed、CodeBuddy 私有化版 | 有，MIT 协议 |
| 多角色 | Qoder Coordinator/Child/Advisor | 有，角色是带契约的节点 |
| 流程画布 | LangGraph、Dify、kandev | 有，LOOP 图 |
| 人工关口 | Qoder 工具确认层 | 有，独立节点 |
| Docker 沙箱 | 大部分产品都有 | 有，默认开 |
| PR 交付 | 几乎所有编码 Agent | 有，门禁会核对 PR tip |
| 跨厂商执行器 | 没几家 | 十种 CLI |

七项里同时成立的，2026 年 12 月我还找不到第二个。

还有一处少有人提的区别：LoopForge 同时暴露 HTTP API 和 MCP API，别的 agent 可以反过来编排它；多数竞品只提供"人或 IDE 驱动 agent"的入口。<sup>13</sup>

官网给了一个可以照着念的 LOOP 样子。内置的缺陷修复流程有六步，每一步交一个文件出来：需求定型由 CodeBuddy 写成 `requirement.md`，方案设计由 Codex 写成 `design.md`，开发实现由 Claude Code 交出 `patch.diff`，独立评审再写一份 `review.md`，运行测试跑一条 `go test ./...`，最后是人工验收。四个角色、三种 CLI、四份文档、一个人工关口，一门流程里各就各位。<sup>4</sup>

## 二、换执行器不用改流程

腾讯自己把 LoopForge 的结构讲成五层。<sup>7</sup> 拆开看，每层管的事互不重叠。

| 层 | 这一层管什么 | 想改它要动什么 |
| --- | --- | --- |
| 岗位角色层 | 职责、规范、技能、客观验证门禁 | 角色定义与提示词 |
| SOP 流程层 | 节点依赖、并行分支、失败打回 | 流程图与节点参数 |
| 执行引擎层 | 切换 CLI 与模型档位 | 执行器白名单与模型目录 |
| 运行环境层 | 容器、沙箱、自有机器 | 沙箱 profile 与执行机 |
| 交付契约层 | 上下游交接什么、留哪些版本 | 产物契约与验收规则 |

分层的价值在变更的局部性。第三方拆解把这层意思讲得最直白：换工具只动第三层，换环境只动第四层，调角色规范只动第一层。<sup>9</sup> 另一份拆解换了个说法，意思一样：换模型不用改流程，换流程不用改角色，换机器不用改任务。<sup>51</sup>

层与层之间的接缝也是设计出来的。第三层往下传的是执行器白名单和模型目录，往上传的是"这一棒交给谁、产出什么、算不算过"。第二层负责的节点依赖、并行分支、失败打回，都写在流程图里，跟跑在里面的 CLI 无关。第五层管的是上下游交接什么、留哪些版本——它决定了一次运行的产物能不能被下一个节点核对。

有个细节我很喜欢。每个节点只加载该岗位专属的规范与技能，并且自动屏蔽仓库里杂乱的个人本地配置。<sup>7</sup> 团队里最烦人的一致性杀手就是散落的 `.cursorrules`、个人 hook 和本地脚本，它们会让同一个角色在不同人手里跑出不同结果。

执行引擎层还在往前走了几步。`AGENTFLOW_MANAGED_CLI_ROOT` 加上 `AGENTFLOW_MANAGED_CLIS` 可以指定一组 CLI 每天自动更新，更新时用 SRI 校验 npm 包完整性，Antigravity 按官方 manifest 校验 SHA512；Cursor 没有内容校验，只靠 TLS。<sup>16</sup> 换句话说，平台把"工具会自己变"这件事提前接住了。

想加第十一种执行器，改动量有公开的施工图。Issue #954 里作者列了完整链路：白名单在 `internal/domain/agent.go` 的 `AgentCLIExecutorKinds`，模型目录在 `internal/httpapi/executor_models.go` 的 `executorModelCatalogs()`。

命令拼装和事件流解析在 `internal/runtime/provider_agentcli.go` 与 `agent_cli_stream.go`，审批 hook 适配在 `internal/runtime/conversation_approval.go`，执行机探测在 `internal/runner/detect.go`，再补前端 i18n。<sup>20</sup>

照着 `AgentCLIZCode` 那一套抄一遍，provider 加 credential writer 加 stream adapter 加 i18n，不用新架构。

内置的四条 LOOP（后端、前端、缺陷修复、产品方案）是平台维护的只读蓝图。复制到项目里才会变可编辑，复制时平台会把模板引用的角色一并建到目标项目，并重写 `agentId`。<sup>13</sup> 模板还能声明运行依赖，比如 `gongfeng-git-token`、`tapd-mcp`，复制前先做依赖预检。

跨项目共享是走 `generic_templates` 表：模板 `projectId` 为空、`payload.generic=true`，所有项目可见、只读、可复制。<sup>13</sup> 这套设计和站内上一篇《[代码快了 4 倍，团队只快了 10%](/2026/11/25/agent-direction-workflow.html)》讲的方向正好相反——那边是人给 agent 交接，这边是 agent 编排 agent。

## 三、做完的判定有三类证据

这是 LoopForge 与竞品最锋利的一处差别。别的产品把"做完"做成一个布尔值，LoopForge 拆成三类互相独立的证据。

| 证据型 | 谁产出 | 拦住什么 |
| --- | --- | --- |
| command | 脚本节点跑一条命令看退出码 | 编译不过、单测没过 |
| manual | 人签字 | 不可逆的合并与发布 |
| mr | 平台去托管方核对 PR 指向的 tip | PR 提了，内容和刚验证过的那份对不上 |

mr 门禁是 v0.4.0 引入的。<sup>2</sup> 前两类都常见，第三类很少见——它拦的是"PR 提了，但代码和刚验证过的那份对不上"。

失败之后有四个去处：loop 回本节点重试，reject 打回指定节点，fail 整条流程失败，human 转人工。<sup>2</sup> 节点上能配的字段有 `maxAttempts`、`maxReworks`、`retryStrategy`、`carryOver`、`rejectTo`。<sup>10</sup>

这套东西在 API 层是写死的结构。流程定义里有 `nodes` 和 `edges`，边上带 `when: success` 这样的条件，节点类型分 agent、script、approval 三种，脚本节点还分 shell 和 python 两种语言。<sup>13</sup> 早期版本里的 command 节点，在保存时会自动迁移成 shell 脚本节点——这类兼容细节能看出这套东西被用过的次数。

LoopForge 自己给证据分的类，和门禁的三型是两套东西，但指向同一件事。Discussions 里的回归集把证据归成三类：运行 Trace、测试与验收证据、项目运行数据库。<sup>21</sup> 第一类告诉你流程走了哪一步，第二类告诉你结果对不对，第三类告诉你项目在这次运行里变成什么样。三类凑齐，"做完"这个词才站得住。

内环是节点自带的那层门禁：编译、单测、规范这类客观检查不过就不放行，Agent 带着真实报错当场改，重试有上限。官方站点上有一段演示，`npm run test:e2e` 退出码 1，14 个用例挂了 2 个，报错上下文被打回"接口实现"节点，第二次 attempt 跑成 14/14 passed。<sup>4</sup>

留人在哪一步，第三方拆解给了一条我觉得可以直接抄进设计文档的标准：判断依据是这件事做错了能不能低成本撤回。<sup>11</sup> 范围被 Agent 自行扩大，后面都在错误前提上干活，方案评审就得留人；合并发布不可逆，必须留人；凭据、权限、生产数据迁移难回滚，压根不该交给 Agent；写代码、跑测试、改格式可以重来，不必每步设门。

三档分工在 2026 年已经趋同：命令能判断的交给脚本，需要理解且输出可检查的交给 Agent，不可逆的留给人签字。LoopForge 把它做成了配置项。

落到自己的流程上，可以按这个顺序排门禁：每一步的退出码判定做成 command 节点，改一次代码就重跑一次；需要人判断的那一步做成 manual 节点；代码进托管方之后再加一道 mr 节点核对 tip。三种门禁能叠在同一条流程上，叠加的顺序就是风险从低到高。

## 四、跑起来的时候流程是冻住的

改流程这个动作很容易污染正在跑的交付。上午改了三步，下午看昨天那条流水线跑到哪了，发现它用的是新规则。

LoopForge 用"冻结"处理这件事。SOP 与 LOOP 的版本不可变，运行时会冻结沙箱 profile、产物契约、指标分类和检查点，改流程不影响在跑的交付，重试时还能重建当时的环境。源码里的口径是"冻在运行 JSON 里，永远不冻在目录定义里"。<sup>49</sup>

配套的是版本动作。`publish` 让 version 加一，`clone` 复制成草稿，revision 冲突返回 409，有 running/waiting 运行或被未关闭 Issue 绑定的 LOOP 不许删除。角色也有版本历史，`GET /api/agents/{id}/revisions` 列出，`POST .../restore` 回滚。<sup>13</sup>

腾讯轻量云的江露把这条讲得更实：每次运行固定流程版本，节点之间用文件交接产物并保留每次尝试的快照，下游核对产物版本，不依赖上一环节的自然语言转述。<sup>6</sup> 她还说过一句我认为该抄下来：代码发生变化，旧的检查报告也必须失效，否则旧报告证明不了新版本已经通过验证。

官网的工作台里能看到这条原则长什么样：改进建议写回之后生成新版本，本次运行的快照不动。<sup>4</sup> 演示里还并列了"并行 2"分支，前端方案和接口设计同时跑，人工暂停后在线改代码，续跑时修改说明会同步注入后面的节点。快照记的是当时的世界，改动要落在下一次运行上。

维护者后来在 Discussions 里补了一套验证改动的方式。把失败、人工纠正和稳定通过的任务做成版本化回归集，固定输入、代码快照、环境和评测标准；候选版本和当前版本在隔离沙箱里并跑，比三个地方——交付（测试、CI、产物、验收）、过程（工具失败、重试、人工介入）、资源（耗时、Token、成本）；离线达标之后才限定真实任务范围做灰度，关键门禁和权限变更由人审核，发现回归随时暂停或回退。<sup>21</sup> 官方举的例子很具体：某条 SOP 经常漏跑迁移测试，候选版本补上门禁，同一批任务跑完看测试覆盖率和额外人工介入有没有变好，再灰度发布。

仓库里有个验收用例把这件事落到了断言层面：人工批准之后用 `sha256sum -c code.sha256` 校验代码没被改动过，同时要求每个 Agent 节点的 `usage.totalTokens` 大于零。<sup>14</sup> 可审计的前提是运行发生时世界是静止的，这条写进了代码。

## 五、人是一个节点

2026 年的产品在人怎么参与这件事上分成了三派。

一派把审批做成工具调用上的确认事件。Qoder 的 Cloud Agents 发出 `agent.tool_use` 事件，客户端回 `user.tool_confirmation`，待处理时 `session.status_idle` 加 `stop_reason.type=requires_action`。<sup>22</sup> LangGraph 和 OpenAI Agents SDK 提供的是同类原语，HITL interrupt 让图在某个点停住等输入。<sup>23</sup>

一派让人全程盯着同一场会话。GitHub Copilot 的 agent mode 默认每条终端命令都要人确认，<sup>24</sup> 是这一派里最极端的。Devin 2.0 是执行前改计划，Cursor、Amazon Q、CodeBuddy、TRAE、ZCode 在关键操作前确认或暂停，流程结构不变。

一派让人彻底离开环上。GitLab 的 Code Review Flow 在客户 runner 上跑，产出评论进 PR 审阅链；Jules 是 issue 打标即派活，人只在 PR 阶段出现。<sup>27</sup> 这类形态正在被产品线淘汰——Jules 已在 11 月 11 日转只读，12 月 31 日停运，官方说法是要把 agentic coding 的投入统一到 Antigravity。<sup>29</sup>

LoopForge 提供了第四种：人是一个节点。LOOP 图里可以放人工关口，审批请求进一个叫 "Needs review" 的收件箱，人有四种动作可选——approve、pass、reject、retry。reject 能带 targetId 回退到指定节点，还能附理由；被 Issue 关联的运行如果已经关闭或被锁定，请求会返回 409。<sup>15</sup>

对话侧另有一套三档审批：完全权限直接执行；"帮我批准"会让后台起一个独立的审查模型评估操作风险和当前发起人的授权意图，审查预算 60 秒、每次 hook 最多等 10 秒，超时返回 pending 继续轮询，审查拒绝、不可用、超时都直接拒绝，Agent 收到的是"操作未执行，不要换一种方式重试"；"请求批准"在对话里出一张外部写入卡片，只有本轮发言人能批，只对本次有效，等超过 9 分钟自动拒绝。<sup>15</sup>

外部写入的识别表覆盖得挺细：`git push`、`gh` 的写方法、`gh api` 带 `-f/-F/--input`、`curl` 带 `-X POST/PUT/PATCH/DELETE` 或 `-d/-F/--json`、`npm/pnpm/yarn/bun/poetry/cargo publish`、`twine upload`、`gem push`、`docker/podman push`、`kubectl apply/delete`、`helm install/upgrade`、`terraform apply/destroy`。<sup>15</sup>

识别看的是工具输入里的 `command/cmd/args/script` 字段，与工具名无关。

官方自己给这句划了界："这是防误操作的护栏，不是安全边界"，脚本自己联网写入不会被识别。<sup>15</sup> 我觉得这句该原样抄到任何用它的团队文档里。

协作形态上它也做过取舍。团队讨论放弃多 Bot 群聊：消息刷屏、上下文互相污染，多人的写权限容易被别人一句随口发言带偏。改成一个共享会话、一个 Main Bot 窗口、一个云端工作区，成员换人发言自动续接同一段上下文。<sup>5</sup>

### 岗位和人

机制的另一面得单独说。

江露说过一句："岗位边界会被打开，但责任边界必须更清楚。谁来做可以变，谁对结果负责不能变。"<sup>6</sup> 他们举的例子是产品同学删一个参数，本地跑通了，破坏了其他页面逻辑，前端工程师在测试对照预期时才暴露出来。解法是把专业经验写进 Skill、检查项和评审规则，责任落实到模块负责人。

LoopForge 里一个 LOOP 的角色设置，恰好就是"架构师、前端、后端、测试"这些名字加上各自的规范和门禁。<sup>7</sup> 这套结构一旦跑起来，被接管的是任务：写代码、跑测试、改格式这些活儿归 Agent，人退到拥有结果。

这里得把两件事分开。岗位消失和人消失是两回事。平台上线不会通知谁被裁，可一旦某个角色的交付能被流程稳定接管，新增招聘需求就会减少——这是岗位层面的收缩。人还在，换了承接的活儿：签字的人要能判断门禁给出的证据够不够，人不看代码的时候，判据就从"我读得懂"变成了"这份证据我信不信"。这个门槛比读代码高。

江露另一句更实在："先把人放在正确的位置，而不是急着把人拿掉。"<sup>6</sup> 人的工作重心从推动每一步，转成设定目标、观察过程、处理例外、对结果负责。业内把前者叫 human-in-the-loop，后者叫 human-on-the-loop。

站内上一篇《[前端岗位的消失论，或许这次不是"狼来了"](/2026/11/17/ai-frontend-role-evolution.html)》拆的是岗位名怎么被一步步拿掉；LoopForge 这类工具动的是更靠后的一层，它改变的是承接关系。

## 六、自我进化被关在笼子里

几乎每个多 Agent 项目都在讲自进化。真正的差别在允许改什么。

LoopForge 的自我进化是两环。内环是节点内客观门禁不过不放行，Agent 带报错当场自愈，有重试上限。外环是复盘引擎回溯整条链路的轨迹，给出 0 到 100 的健康度分数和一份"处方"，人审过后一键应用生成新版本。<sup>2</sup> 复盘结果长这样：第 1 次运行返工 2 次、55 分；开了处方新增门禁之后，第 2 次一次通过、96 分。<sup>7</sup>

第三方读源码给出的实现口径更具体。分数是六项加权：控制流健康 25、耗时与等待 20、工具浪费 20、Token 效率 15、错误恢复 10、交付完整 10，准入线 70。服务端按整数算法重算总分，忽略模型自报的分数。<sup>10</sup>

处方能落地的动作只有四类：改节点的重试上限、返工上限、失败路由、重试策略；给角色加门禁；删门禁；往角色规范或任务提示词后面追加内容。提示词里明令不要整份重写 SOP 或角色，不要改边、不要删节点。<sup>10</sup> 腾讯云文章把这类处方概括成三个名字：进化流程拓扑、沉淀防呆记忆、收紧验收卡点。<sup>7</sup>

官网工作台里能看到处方的具体长相。重试上限从 3 改成 2，失败直接回退到方案设计节点；开发角色的规范后面追加一条"导出前统一转换为用户所在时区"；再新增一道验证门禁，要求时区相关用例同时覆盖 UTC 和 +08:00。<sup>4</sup> 三个例子都落在那四类动作里，一个字都没碰流程图。

改不了拓扑。这就是那个笼子。

v0.4.3 还给它加了工作台。团队可以审阅资产提案、重放真实运行、做金丝雀试改，然后发布或者回滚版本，改的是资产，线上那条流水线照旧。<sup>19</sup>

同期别的项目走得是另一条路。ChatDev 官方自述已经从专精软件开发的多 Agent 系统演变成通用多 Agent 编排平台，2.0 的节点类型扩到 Agent/Python/Human/Subgraph/Passthrough/Literal/Loop Counter。<sup>39</sup>

Flowise 官方给停运公告写的原因是：开发者越来越多地依赖 Claude Code、OpenClaw 这类新编码 Agent，典型的刚性低代码工作流在复杂度上很快撞墙；仓库在 8 月 13 日归档，8 月 31 日 EOL。<sup>40</sup> MetaGPT 主线最后一次提交停在 2026 年 1 月 21 日，商业产品 MGX 在 2026 年 1 月改名 Atoms。<sup>41</sup>

Vibe Kanban 曾经在形态上最接近 LoopForge——看板驱动、每个 workspace 一条分支、diff 内联评论、开 PR 与合并——它的母公司 4 月 10 日发了关停公告，理由是绝大多数用户是免费用户，找不到商业模式。<sup>42</sup>

| 谁 | 允许改什么 | 代价 |
| --- | --- | --- |
| LoopForge | 四个标量、门禁增删、提示词追加 | 拓扑改不了 |
| ChatDev 2.0 | 图结构全开放 | 默认关掉代码执行，官方注释写明 "this is not a sandbox" |
| MetaGPT、Vibe Kanban | 没有可演进的流程资产 | 主线停滞、项目关停 |

给 Agent 装上笼子的项目能长期跑。把架构交给 Agent 改的项目，多在一年后停更。

有个研究把这件事讲得更冷。DeepSeek 的 Super-agent 做过消融实验：光靠提示词让 Agent 自发委派子任务，遇到复杂长尾任务它会退化成自己硬干。<sup>48</sup> 自进化落到工程上，能改的就是那四个标量加上门禁和提示词尾巴，拓扑留给写流程的人。

## 七、它的邻居在别的格子里

LoopForge 的 README FAQ 点名了三个对比对象：Dify、n8n、Flowise。这三个恰好选得不准。

Flowise 已经 EOL，README 还把它当在役竞品写。AutoGen 也已归档，官方声明不再提供 bug 修复、安全修复、新特性或支持，让新用户从 Microsoft Agent Framework 起步。<sup>43</sup> 而 MetaGPT、ChatDev、CrewAI、LangGraph 这些"多角色 SOP"和"编排原语"两条路线的直接参照物，README 和 docs 里一次都没提。

更准确的说法是：通用平台有沙箱，也有审批，只是它们不以代码交付为语义。

| 这一类 | 代表 | 缺的那一块 |
| --- | --- | --- |
| 通用工作流平台 | Dify、n8n、Coze Studio | 仓库语义只到 API 调用 |
| 多 Agent 研发框架 | MetaGPT、ChatDev、CrewAI、LangGraph | 交付物停在文档和新仓库 |
| 商业编码 Agent | Devin、Cursor、Copilot、GitLab Duo | 控制面默认在厂商侧 |
| 开源自托管编码 Agent | OpenHands、Cline、goose、kandev | 流程多半只是工具级弹窗 |

Dify 的新版 Agent 节点确实是完整 worker，官方描述它有自己的能力和沙箱，能跑命令、装软件、读写文件。<sup>35</sup> 但它的 GitHub 集成只有四个只读工具，插件说明写着所有工具只读公开数据，"Pull Requests are automatically filtered out"。

有人提 PR 想让 Dify 跟 GitHub 的工作流打通，维护者关了，说这个功能 not planned；那个 PR 自己的描述里，把"从 Dify 界面创建 Pull Request"列在了未来项上。另有用户问怎么接 GitLab 修 bug，维护者的建议是把你自己的代码文件导进自托管 Dify 做 RAG。<sup>36</sup> 沙箱那句官方边界也摆在那："the Agent runtime is not intended to provide a hardened security boundary"。

n8n 的 GitHub 节点在 2026 年 6 月 19 日合并了完整的 Pull Request 资源，create、update、close、reopen、comment、diff、patch、merge 都有。<sup>37</sup> 那是普通 API 节点，里面没有实现者角色，没有代码门禁，没有"测试通过才算交付"这层语义，代码节点也是在 n8n 自己的进程里执行，没有仓库级沙箱。

n8n 那边更有意思的信号是方向反了。有人提 PR 想让 n8n 的 agent 支持 Claude Code、Codex 的 harness，改动 5312 行、74 个文件，状态是 closed 且 draft，作者自己在正文末尾写着"still a draft for architecture, product, and security review"。<sup>37</sup>

与此同时 n8n 官方发布了 `n8n-io/skills`，让 Claude Code、Codex、OpenCode、Antigravity 通过 n8n 的 MCP 创建和编辑工作流。<sup>38</sup> 编码 Agent 在编排 n8n。

真正的邻居在另一格。OpenHands 改名 Agent Canvas 之后说自己能跑 OpenHands、Claude Code、Codex、Gemini、Pi、OpenCode 或任何 ACP 兼容的 agent，Automations 接 Slack、GitHub、Linear 按 cron 或 webhook 触发。<sup>44</sup>

OpenAI Agents SDK 的官方沙箱示例直接拿 git 仓库当工作区，`Manifest(entries={"repo": GitRepo(repo="openai/openai-agents-python", ref="main")})`。<sup>23</sup> 容器里 checkout 仓库这件事已经不稀罕了，稀罕的是门禁语义。

顺着这条线往下看，几家商业产品也各有各的接近点。GitLab Duo Agent Platform 的 Code Review Flow 是作为 CI/CD job 跑在客户 runner 上的，Self-Managed 侧 18.8 才 GA（2026 年 1 月 15 日）<sup>28</sup>，Credits 按 1 Credit = $1 算，Code Review Flow 是 $0.25 每次评审的固定价。<sup>52</sup>

Factory Droid 的 Private 档能把沙箱放进客户 VPC，但控制面默认仍托管。Cursor 是唯一提供"客户自管执行硬件"路径的，`create-agent` API 的 `env.type` 支持 `machine`，无画布、无审批节点。<sup>31</sup> Copilot 明确不支持 GitHub Enterprise Server。<sup>25</sup>

产品线的生命周期也是选型的一环。Copilot Workspace 的技术预览在 2025 年 5 月 30 日结束，对应的 roadmap 条目在 2026 年 1 月被关闭。<sup>26</sup> Amazon Q Developer 官方首页通告 2027 年 4 月 30 日停止支持 Q Developer IDE 插件，推荐迁移 Kiro。<sup>30</sup> LoopForge 自己的 README 也把 Local 标成了弃用。

自托管开源那一侧同样在洗牌。Roo Code 5 月 15 日关停扩展、仓库归档；Continue 被 Cursor 收购、README 声明不再维护；Aider 从 5 月 22 日之后零提交；SWE-agent 转成 maintenance-only；OpenCode 的 Workspaces、成员管理和预算只在托管的 Console 里；Cline 的 SSO、RBAC、OpenTelemetry、成本拆解、审计日志全在 Cline Enterprise。<sup>45</sup>

真正把 Docker 沙箱写进主路径、把人工审批做成流程节点的，多是 kandev（AGPL-3.0）、Cezar、operator、SuperPlane、Fabro、approving 这批 2026 年新冒出来的小项目。<sup>46</sup> approving 的星数是 0，作者和 LoopForge 是同一个人，做的是状态机加审批门加 Docker 沙箱。

沙箱这件事上 LoopForge 并不比同行强多少。OpenHands 开源版 Local Backend 没有隔离沙箱，Helm 页明写这是未认证、单租户、没有 RBAC、没有租户隔离的应用；Codebuff 官方文档自陈 agent 代码没有被沙箱化，"这是一条信任底线而非隔离"。<sup>44</sup><sup>47</sup>

## 八、你能拿走什么

功能面摆开看，LoopForge 能替你做的事大致五类。

**把交付方法做成可复用资产。** LOOP 能 publish 出版本、能 clone 成草稿、运行后不许删；角色带版本历史和回滚；规则和技能可以跨项目共享；四条内置 LOOP 是只读蓝图，复制到项目就带上一整套角色。<sup>13</sup>

**把交付过程变成能查的账。** 需求到运行到 PR 的状态追踪、每个 Agent 节点的产物和日志、按公开标准价核算的 Token 成本（这个数不等于你收到的发票金额）、能导出成静态 HTML/SVG 的效能报表。<sup>18</sup>

**把门禁变成会变红的检查。** 退出码判定、PR tip 核对、人工签字、失败四态路由，前面讲过。

**把多角色协作排成一条流水线。** 主副驾三层结构，人 ↔ Main Bot ↔ LOOP 节点，三种接管方式：暂停介入（改文件、跑命令）、恢复续跑（带修改说明交还下游）、直接接管（终止流水线，改完由 Main Bot 推分支或更新 MR）。<sup>7</sup> 加上 AI 定时任务、共享任务市场、飞书钉钉企微的 IM 渠道。

**把接入门禁和成本做成配置。** MCP 服务器按 actor 绑定 token，模型和 Base URL 取需求责任人的个人配置，沙箱能自带 Dockerfile、能限 CPU 和内存、能开特权模式，还能挂在共享执行机器上。

| 想要的能力 | LoopForge 里的对应物 | 典型误用 |
| --- | --- | --- |
| 换掉某个编码 Agent | 十种执行器 + 执行引擎层 | 把 CLI 名字写死在流程里 |
| 让"做完"有人能查 | 三类门禁 + 运行快照 | 群里说一声就放行 |
| 让人只在例外时介入 | 人工关口 + Needs review 收件箱 | 每一步都弹确认框 |
| 没人时也往前跑 | 定时任务 + 共享任务市场 | 拿它当定时脚本用 |

收益这边的官方口径是：内部落地 20 多个业务，月均自动交付 200 多个需求与日常单据；AICon 议题页上的数字是累计合入 836 个 MR、日均吞吐提升 7.8 倍、一次通过率 54.8%、经门禁打回与 Agent 返工后终态成功率 95.4%。<sup>8</sup>

衡量进展的方式也有讲究。江露把进展拆成四个口径：流程结束、提出 MR、代码合入、业务验收通过，混在一起看会高估真正完成的交付。<sup>6</sup> 这四条要分开统计，才知道卡在哪一段。

质量下限靠门禁托住，腾讯内部的做法是把门禁做成五道，按改动风险挑：单测与增量覆盖、Diff 缺陷挖掘、异构模型交叉审查、3 分钟分支环境加 E2E、产品体验走查。<sup>8</sup> 官方对一次通过率不高的归因也很直接：根源在上游需求质量，前置需求澄清门禁比加并发更有效。<sup>8</sup>

流程还能往交付之后延伸。日志、K8s、慢 SQL 巡检之后，聚类去重建单，修复走同一套 SOP，产出 MR、测试报告和根因报告，最后人工确认合入；访问能力默认只读，建单还要设门槛筛掉告警噪声。<sup>6</sup>

这些数字全是厂商自报，没有公开数据集，也没有对照组，别的厂商的效能数字口径同样各不相同，横向排不成名次。不过 54.8% 这个一次通过率本身就有反向价值：一次过还做不到，工具的钱花在返工路径上。

起步路径我建议照这个顺序。

关掉自助注册（`AGENTFLOW_ALLOW_SIGNUP=false`）并配 HTTPS。项目先只绑一个测试仓库，GitHub OAuth 申请 `repo` 范围，介意最小权限就用机器账号或细粒度 PAT。沙箱选内置的 `generic-docker`，工作区挂 `/workspace`。执行器和 key 在个人设置里配，运行时取责任人的凭据。

然后先跑不需要 key 的那条演示 LOOP——只含脚本和人工审批，完全不调模型。仓库自带这条免 API Key 的体验路径，先用它确认部署是通的。最后复制一条内置 LOOP 再改。<sup>11</sup>

还有一条最小建议值得单独拎出来：同一个角色每次固定执行器和模型档位。<sup>11</sup> 不这么做，重试失败的时候你分不清是代码变了还是模型变了。

## 九、坑与边界

这一节是给要落地的人写的。

沙箱由平台通过宿主机的 Docker socket 启动，等于持有宿主 daemon 的控制权。官方自己写了适用范围：只适用于可信团队，不构成不可信多租户隔离边界。<sup>1</sup> 默认监听所有网卡，第一个注册账号即管理员，团队成员可以自助注册。默认登录用户可以读全实例的项目数据。

仓库内容本身可执行。`AGENTS.md`、`CLAUDE.md`、`.claude/settings.json` 里的 hooks、`.mcp.json` 都能在沙箱里启动命令或 MCP server。只绑信任的仓库。<sup>11</sup>

凭据这块做得相对细致。每次运行有私有 HOME 生成模型和 MCP 配置，用需求责任人个人的 Key 和 Base URL；GitHub 凭据经 `GIT_ASKPASS` 走，只对 https://github.com 以 x-access-token 应答，另有 GH_TOKEN；SSH 按 host:port 绑定个人密钥；平台自己的 token 不透传沙箱，工具结果和回复里对令牌脱敏。<sup>1</sup>

云端那套做法更进一步：仓库凭据由网关按身份临时注入，任务结束自动擦除，模型全程接触不到明文密钥。<sup>5</sup> 脚本节点可以用 `credentialEnv` 声明变量名到凭据类型的映射，负责人没保存凭据时节点会在开始前失败，密钥不出现在流程定义、节点配置或日志里。<sup>11</sup>

沙箱有原生模式也有 Docker 模式。原生模式在 Linux 上用 bwrap、macOS 上用 seatbelt，调宿主机已装的工具链；Compose 部署的平台镜像不带 bwrap，无特权容器又建不了命名空间，这种情况下要走 Docker 沙箱。<sup>15</sup> macOS 的 seatbelt 没有每进程的挂载命名空间，HOME 落在会话根目录下。

运维上有几处毛刺。公开仓库是内部主干的"血缘后代"：第三方统计开源前审计了 1718 个源文件，1466 个原样、178 个改写、74 个排除、58 个新增；官方文档也承认详细的源码同步记录由维护者私下维护，不随公开源码分发。<sup>17</sup><sup>12</sup> 长期供给取决于内部主干的节奏。

v0.4.3 是 breaking 的版本：移除 `local` 沙箱类型，移除 `/api/dockerfiles` 与 `/api/environments` 两个接口，沙箱改用内联 Dockerfile，升级要手工跑 `migrations/041_native_sandbox_inline_assets.sql`，`./start.sh pull` 会自动备份再迁移。<sup>2</sup>

执行器目录是只读的，`GET /api/executors` 返回内置 CLI 列表，不允许通过 API 新增或修改，想加执行器得改源码走 Issue 排期。<sup>13</sup> 自己部署时还可能踩到 CLI 挂载的坑：按需安装通用 agent CLI 的逻辑依赖沙箱镜像严格等于内置镜像，Dockerfile 一旦不同就退化成自建镜像，CLI 不在 PATH，节点直接 exit status 127。<sup>16</sup>

拓扑限制各家都有。Qoder 明确只有 Coordinator 能建子线程，一个会话最多 25 个未归档线程，普通 Agent 上限 20 个再加 1 个 Advisor，并行子 Agent 共享同一个 Environment 和文件系统；LoopForge 的角色同样受沙箱内文件系统边界约束，README 没有提供跨角色的目录隔离。<sup>22</sup>

许可这一项也值得看一眼。这一批自托管项目里，kandev、opcode、CloudCLI 是 AGPL-3.0；Paseo 和 SuperPlane 的 LICENSE 是被改写过的 Apache 2.0（Definition 9 被替换过），属于 source-available；Crush 用 FSL-1.1，明文禁止竞争对手使用，两年后才转 Apache-2.0。<sup>46</sup> LoopForge 的 LICENSE 正文是 MIT，GitHub 侧显示成 other 是因为正文里带了第三方组件清单。

最后是效果数据的可核查性。这些数字背后没有基线，线上故障零发生也是内部统计口径。<sup>8</sup> 换到自己团队该问什么，答案很具体：一次通过率的分母怎么定义，门禁打回算不算失败，返工的时间记在谁头上。这三条不问清楚，厂商给的倍数基本没法当基线用。

自托管换来了控制权，代价是你得自己养 Docker 主机、自己跑迁移、自己信自己的仓库。

## 十、判断交给读者

回到开头那张缺陷单。写代码的门槛已经塌了，团队交付的成本卡在三件事上：说清楚该谁做、判定做完了没有、出错退给谁。LoopForge 把这三件事从人的习惯变成了版本化的流程对象。

要不要上这一层，三条判据你可以自己拿去用。

第一，你的交付流程里有几个步骤需要人签字才算完。有三个以上，编排层才值得上。

第二，你的流程有没有跨仓库、跨角色、跨天的交付。没有的话，一份 Markdown 流程文档就够。

第三，你的代码能不能出内网。不能出的话，自托管换来的控制权兑现不了一半，你只是在多养一台 Docker 主机。

想试的话，挑一条你已经手工跑了三个月的交付，把它画成六步，每步写清输入、产物、判定命令、失败退给谁。画完你就知道缺的是哪几块。

江露的说法我记下来：出了问题最多的往往是两头，中间的编码实现相对稳定——一头是需求理解，一头是验证与合入。<sup>6</sup> 工具帮你省下的正好是中间那段，而两头一直要人。

## 附录 A：关键数据

| 数据 | 数值 | 口径 | 来源 |
| --- | --- | --- | --- |
| 累计合入 MR | 836 | 厂商自报，会议议题页统计 | <sup>8</sup> |
| 日均吞吐提升 | 7.8 倍 | 同上 | <sup>8</sup> |
| 一次通过率 | 54.8% | 同上 | <sup>8</sup> |
| 返工后终态成功率 | 95.4% | 同上 | <sup>8</sup> |
| 月均自动交付 | 200+ 需求与单据 | 厂商自报 | <sup>6</sup> |
| 内部落地业务 | 20+ | 厂商自报 | <sup>6</sup> |
| 复盘评分权重 | 控制流 25 / 耗时 20 / 工具 20 / Token 15 / 恢复 10 / 交付 10 | 第三方读源码，准入线 70 | <sup>10</sup> |
| 处方可应用动作 | 4 类 | 第三方读源码 | <sup>10</sup> |
| 内置执行器 | 10 种 CLI | 官方文档 | <sup>1</sup> |
| 仓库 star | 6337 | 仓库页快照，2026-12-02 | <sup>1</sup> |
| 审阅模型预算 | 60 秒，单 hook 最多等 10 秒 | 官方文档 | <sup>15</sup> |
| 审批卡片超时 | 9 分钟自动拒绝 | 官方文档 | <sup>15</sup> |
| Devin 计费单位 | ACU $2.25 | 官方定价 | <sup>50</sup> |
| Copilot 计算单位 | 1 AI credit = $0.01 | 官方定价 | <sup>25</sup> |
| GitLab Code Review Flow | $0.25 / 次评审，1 Credit = $1 | 官方定价 | <sup>52</sup> |
| CodeBuddy 企业版 | ¥198 SaaS / ¥316 专有云，每人月 | 官方定价 | <sup>33</sup> |
| TRAE 企业版 | ¥149 团队 / ¥259 旗舰，每席月 | 官方定价 | <sup>34</sup> |
| Qoder 企业版 | ¥99 / ¥149 / ¥199 每席月 | 官方定价 | <sup>22</sup> |
| Cursor 订阅 | $8 至 $200 每席月 | 官方定价 | <sup>32</sup> |

## 附录 B：名词对照

| LoopForge | 常见叫法 | 差别 |
| --- | --- | --- |
| LOOP | SOP、workflow、flow | 带版本、带运行快照的交付流程 |
| 角色 | agent、role、persona | 带执行器、输入输出契约和门禁的节点 |
| 门禁 | check、guard、policy | 三类证据，有独立收件箱 |
| 运行 | run、session、job | 绑定需求，冻结快照 |
| 沙箱 profile | environment、runner、container | 镜像加环境变量的可复用配置 |
| 执行器 | model、engine、backend | 指向外部 CLI，平台不托管模型 |

## 附录 C：自检清单

- 你的交付流程里，有几步的完成判定目前依赖口头确认。
- 你的角色提示词散落在个人机器上，没进版本库。
- 你手上有过"PR 提了，但内容和刚验证过的那份对不上"的经历。
- 你的返工路径靠人临时决定，没有固定规则。
- 你查不到上个月每个需求的 Token 花了多少。
- 你的代码不能出内网，且你们已经有自托管基础设施。

六条里中三条以上，编排层值得试。

## 附录 D：取材与软广过滤

本文引用的官方材料分三类：仓库文档与源码、腾讯官方对外文章与会议议题页、第三方拆解。官方文章和议题页上的效果数字全部是厂商自报，没有第三方复核，也没有公开数据集，我在正文里都点了出来。竞品的定价数字取自各家官方定价页，抓取时点 2026 年 11 月至 12 月。

有几处我没能在官方渠道二次核实：ZCode 侧第三方整理的工作区上传事件、MetaGPT 商业版改名后的 Atoms 的定价、ChatDev 1.0 的部分源码文件、MetaGPT 的 46.67% SWE-Bench Lite（出自闭源的 MetaGPT X）。这四处正文都没有引用。

开源项目的 star 数与最后提交日统一取 2026 年 12 月 2 日的仓库快照。LoopForge 在仓库页与 API 上有 6337 与 6024 两个数，我取了仓库页那个。

## 参考链接

正文里的角标编号对应下面这份清单。带「厂商自报」标记的，是公司自己公布的数字，没有第三方复核。

- **[1]** Tencent（2026-12-02 检索）[LoopForge 仓库 README 与文档](https://github.com/Tencent/LoopForge)
- **[2]** Tencent（2026-11-26）[LoopForge v0.4.3 Release Notes 与 CHANGELOG](https://github.com/Tencent/LoopForge/releases)
- **[3]** Tencent（2026-12-02 检索）[LoopForge go.mod 与 Dockerfile](https://github.com/Tencent/LoopForge/blob/main/go.mod)
- **[4]** Tencent（2026-12-02 检索）[LoopForge 官网与产品演示](https://loopforge.cn/)
- **[5]** InfoQ 中文站（2026-11-05）[当 Coding Agent 走进研发团队：我们打造并开源了自进化研发平台 LoopForge](https://www.infoq.cn/article/qgaiwsgd9uwx2wgw0yfv)
- **[6]** InfoQ 中文站（2026-11-18）[从"能写代码"到"能交付"：腾讯轻量云 LoopForge 云端 Loop 实践](https://www.infoq.cn/article/Ae5uw6m9wC2gj5QUCC36)
- **[7]** 腾讯云开发者社区（2026-11-09）[当 Coding Agent 走进研发团队：腾讯开源云端自进化研发平台 LoopForge](https://developer.cloud.tencent.com/article/2779233)
- **[8]** AICon 北京 2026（2026-11-09）[从"能写代码"到"能交付"：腾讯轻量云 LoopForge 多 Agent 编排实践](https://aicon.infoq.cn/2026/beijing/presentation/7421)
- **[9]** CK·黄（2026-11-23）[从合盖断流到自进化：腾讯 LoopForge 的五步工程演进](https://www.ckhuang.com/2026-11-23-loopforge-cloud-self-evolving-rd-platform/)
- **[10]** 王俊杰（2026-11-17）[LoopForge 深度拆解](https://wangjunjian.com/posts/2026-11-17-loopforge-delivery-orchestration.html)
- **[11]** hifox（2026-11-23）[LoopForge 自托管编码 Agent SOP 拆解](https://hifox.com/blog/loopforge-self-hosted-coding-agent-sop/)
- **[12]** 调研（2026-11-09）[LoopForge 综合研究报告](https://blog.michealwayne.cn/2026/11/09/ai/【调研】LoopForge_综合总报告/)
- **[13]** Tencent（2026-12-02 检索）[LoopForge 编排 API 文档](https://github.com/Tencent/LoopForge/blob/main/docs/api/orchestration.md)
- **[14]** Tencent（2026-12-02 检索）[LoopForge 交付模型验收用例](https://github.com/Tencent/LoopForge/blob/main/e2e/api/45-delivery-model.test.mjs)
- **[15]** Tencent（2026-12-02 检索）[LoopForge 原生 CLI 与审批文档](https://github.com/Tencent/LoopForge/blob/main/docs/conversation-native-cli.md)
- **[16]** Tencent（2026-12-02 检索）[LoopForge 部署文档](https://github.com/Tencent/LoopForge/blob/main/docs/deployment.md)
- **[17]** Tencent（2026-12-02 检索）[LoopForge 开源范围说明](https://github.com/Tencent/LoopForge/blob/main/docs/open-source-scope.md)
- **[18]** Tencent（2026-12-02 检索）[LoopForge Token 计价与统计文档](https://github.com/Tencent/LoopForge/blob/main/docs/token-pricing.md)
- **[19]** Tencent（2026-12-02 检索）[LoopForge RSI 工作台文档](https://github.com/Tencent/LoopForge/blob/main/docs/rsi-workbench.md)
- **[20]** GitHub Issue（2026）[Tencent/LoopForge #954 原生支持 Hermes Agent 作为执行器](https://github.com/Tencent/LoopForge/issues/954)
- **[21]** GitHub Discussions（2026-11-19）[Tencent/LoopForge #1105 RSI Loop：工程级 RSI 与 Trace 评测](https://github.com/Tencent/LoopForge/discussions/1105)
- **[22]** Qoder（2026-12-02 检索）[Qoder Cloud Agents 与多智能体文档](https://docs.qoder.cn/cloud-agents/overview)
- **[23]** OpenAI（2026-12-02 检索）[OpenAI Agents SDK 沙箱概念指南](https://openai.github.io/openai-agents-python/sandbox/guide/)、[OpenAI Agents SDK 人在回路指南](https://openai.github.io/openai-agents-python/human_in_the_loop/)、[LangGraph Interrupt 文档](https://docs.langchain.com/oss/python/langgraph/interrupts)
- **[24]** GitHub Docs（2026-12-02 检索）[GitHub Copilot agent mode 文档](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent)
- **[25]** GitHub Docs（2026-12-02 检索）[GitHub Copilot 套餐与限制](https://docs.github.com/en/copilot/get-started/plans)
- **[26]** GitHub Roadmap（2026-01-23 关闭）[github/roadmap #1041 Copilot Workspace](https://github.com/github/roadmap/issues/1041)
- **[27]** GitLab（2026-12-02 检索）[GitLab Duo Agent Platform 文档](https://docs.gitlab.com/user/duo_agent_platform/)
- **[28]** GitLab（2026-01-15）[GitLab 18.8 发布说明：Duo Agent Platform 正式可用](https://docs.gitlab.com/releases/18/gitlab-18-8-released/)
- **[29]** Google（2026-10-29）[Jules Changelog](https://jules.google/docs/changelog/2026-10-29)
- **[30]** AWS（2026-12-02 检索）[Amazon Q Developer 定价与产品页](https://aws.amazon.com/q/developer/pricing/)
- **[31]** Cursor（2026-12-02 检索）[Cursor Cloud Agents 文档](https://cursor.com/docs/cloud-agent)
- **[32]** Cursor（2026-12-02 检索）[Cursor 定价](https://cursor.com/pricing)
- **[33]** 腾讯云代码助手（2026-12-02 检索）[CodeBuddy 定价](https://www.codebuddy.cn/docs/ide/Account/pricing)
- **[34]** TRAE（2026-12-02 检索）[TRAE 定价](https://trae.cn/pricing)
- **[35]** LangGenius（2026-12-02 检索）[Dify 仓库与文档](https://github.com/langgenius/dify)
- **[36]** LangGenius（2026）[Dify PR #31175 与 issue #2167](https://github.com/langgenius/dify/issues/2167)
- **[37]** n8n（2026-12-02 检索）[n8n 仓库与 GitHub 节点文档](https://github.com/n8n-io/n8n)
- **[38]** n8n（2026-04-20）[n8n-io/skills](https://github.com/n8n-io/skills)
- **[39]** OpenBMB（2026-12-02 检索）[ChatDev 仓库](https://github.com/OpenBMB/ChatDev)
- **[40]** Flowise（2026）[Flowise Sunset 公告](https://flowiseai.com/sunset)
- **[41]** FoundationAgents（2026-12-02 检索）[MetaGPT 仓库](https://github.com/FoundationAgents/MetaGPT)
- **[42]** Bloop（2026-04-10）[Vibe Kanban 停运公告](https://vibekanban.com/blog/shutdown)
- **[43]** Microsoft（2026-12-02 检索）[AutoGen 仓库归档声明](https://github.com/microsoft/autogen)
- **[44]** All-Hands-AI（2026-12-02 检索）[OpenHands 仓库与 Agent Canvas](https://github.com/All-Hands-AI/OpenHands)
- **[45]** Cline / OpenCode / goose（2026-12-02 检索）[Cline](https://github.com/cline/cline)、[OpenCode](https://github.com/anomalyco/opencode)、[goose](https://github.com/aaif-goose/goose)
- **[46]** kandev / Cezar / operator / SuperPlane / Fabro / approving / opcode / CloudCLI / Paseo / Crush（2026-12-02 检索）[kandev](https://github.com/kdlbs/kandev)、[Cezar](https://github.com/open-mercato/cezar)、[operator](https://github.com/iishyfishyy/operator-oss)、[SuperPlane](https://github.com/superplanehq/superplane)、[Fabro](https://github.com/fabro-sh/fabro)、[approving](https://github.com/lukesky0919/approving)、[opcode](https://github.com/winfunc/opcode)、[CloudCLI](https://github.com/siteboon/claudecodeui)、[Paseo](https://github.com/getpaseo/paseo)、[Crush](https://github.com/charmbracelet/crush)
- **[47]** Codebuff（2026-12-02 检索）[Freebuff 沙箱说明](https://github.com/CodebuffAI/freebuff)
- **[48]** DeepSeek（2026-11-03）[Super-agent 设计探索：迈向更自主的 Agent 系统（中文全文）](https://vigenz.com/posts/deepseek-superagent-zh-full/)、[dsh-superagent 原型仓库](https://github.com/deepseek-ai/dsh-superagent-prototype)
- **[49]** Tencent（2026-12-02 检索）[LoopForge 架构文档](https://github.com/Tencent/LoopForge/blob/main/docs/architecture.md)
- **[50]** Cognition（2026-12-02 检索）[Devin 定价](https://devin.ai/pricing)
- **[51]** Cosolar（2026-11-23）[LoopForge 拆解](https://juejin.cn/post/7710761549636665379)
- **[52]** GitLab（2026-03-19）[Agentic Code Reviews 固定价 $0.25 每次评审](https://about.gitlab.com/blog/agentic-code-reviews-with-flat-rate-pricing/)
