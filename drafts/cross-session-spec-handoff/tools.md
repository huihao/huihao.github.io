# 工具与方案清单：可参考的开源项目、大厂方案

> 用途：为正文《新开一个会话，需求要写成什么样才接得上》提供可落地的选型参考。`outline.md` 第 11 节引用本文件的编号（T 表示开源项目，V 表示厂商方案）。
> 取数时间：**2026-11-26**。star 数取自 GitHub 仓库页当日快照；"最后提交"取自仓库的 commits 源第一条记录（`https://github.com/<repo>/commits.atom`）。GitHub 的 API 在本次采集环境下不可达，HTML 里的 star 计数器也取不到值，所以这两项分别由仓库页与 commits 源交叉取。
> 入选门槛两条同时成立：**star 数进入主流区间**（本清单把 1,000 设为记忆类下限、5,000 设为规格类与 agent 本体下限），且**近 60 天内有提交**。不满足第二条的一律移到文末"看着热闹但已停更"。

---

## 一、开源项目：记忆与上下文层（T1–T20）

这一层解决的是"上一棒留下的东西放在哪、下一棒怎么找到"。选型时先看它把事实存在哪：纯 Markdown、结构化数据库，还是图。

| # | 项目 | star | 最后提交 | 许可证 | 能借鉴的具体做法 | 落点章节 |
|---|---|---|---|---|---|---|
| T1 | thedotmack/claude-mem | 119,874 | 2026-11-26 | Apache-2.0 | 捕获 agent 会话里做的一切（工具调用、shell、文件编辑），交给模型压缩后，把相关上下文注入未来会话；带 claude-code-plugin、sqlite / chromadb 存储 | 第 6 节（开工三步）、附录 D |
| T2 | mem0ai/mem0 | 69,495 | 2026-11-25 | Apache-2.0 | ADD-only 抽取（只增不覆盖）、agent 确认过的事实与用户事实同等权重、实体链接、语义 + BM25 + 实体三路检索融合、时间感知检索。README 自注分数来自托管平台 | 第 8 节（过期与污染） |
| T3 | vectorize-io/hindsight | 63,575 | 2026-11-26 | MIT | Go + Python + TS + Rust 四端同一套核心；定位是"会学习的记忆"，把"召回错了"和"巩固没做到"分成两件事 | 第 4 节（硬约束） |
| T4 | MemPalace/mempalace | 60,644 | 2026-11-26 | MIT | 同样四语言栈，带 chromadb 与 mcp 主题；自建记忆服务对外暴露 | 第 8 节 |
| T5 | volcengine/OpenViking | 42,772 | 2026-11-26 | AGPL-3.0 | Self-evolving Context Database：把记忆、知识 RAG、技能统一成 `viking://` 虚拟文件系统，**每个目录自带生成摘要**，agent 先扫摘要再决定读哪个文件；带 codex、claude-code、dsh 三种插件 | 第 2 节（两位读者）、第 5 节（上下文文件） |
| T6 | HKUDS/LightRAG | 40,873 | 2026-11-26 | MIT | EMNLP 2025 论文的图谱增强 RAG：检索走实体关系而非段落相似度 | 第 2 节 |
| T7 | supermemoryai/supermemory | 31,703 | 2026-11-24 | MIT | README 声称 LongMemEval / LoCoMo / ConvoMem 三个基准第一、Recall@15 95%、上下文压缩 99.4%、用户画像约 50ms——全是自报数 | 第 9 节（验收） |
| T8 | rohitg00/agentmemory | 30,600 | 2026-11-18 | Apache-2.0 | 面向编码 agent 的持久记忆，明确列出支持的宿主：Claude Code、Copilot CLI、Cursor、Gemini CLI、Codex、Hermes、OpenClaw、pi、OpenCode、DeepSeek Harness，以及任何 MCP client | 附录 D |
| T9 | TencentCloud/TencentDB-Agent-Memory | 31,190 | 2026-11-24 | 见仓库 | 把对话、文档、代码沉淀成四类可复用资产：Chat Memory、Skill、LLM-Wiki、Code-Graph；Memory Proxy 编排出 Context Pack，按 L0→L3 分级，配 TTL 与热度 | 第 2 节、第 8 节 |
| T10 | topoteretes/cognee | 33,622 | 2026-11-20 | Apache-2.0 | 全本地跑，CPU 小模型即可，不需要 API key；把文档、代码、对话蒸馏成知识图谱；README 直接列出 Company Brain、给 agent 跨 run 的记忆、领域本体三种用法 | 第 8 节 |
| T11 | getzep/graphiti | 33,100 | 2026-11-26 | Apache-2.0 | 时序上下文图：实体带演化摘要，事实边带有效期窗口，episodes 保留原始出处，可挂自定义本体；检索＝语义 + 关键词 + 图遍历 | 第 8 节（有效期） |
| T12 | akitaonrails/ai-memory | 16,422 | 2026-11-25 | MIT | Rust 实现；目标写得很直白：退出 Claude Code 中途、在 Codex 的同一目录接着做，**不重述架构、失败尝试和开放问题** | 第 6 节、第 7 节 |
| T13 | NevaMind-AI/memU | 14,633 | 2026-11-26 | 见仓库 | 记忆核心只有 500 行，够读完；产物形态是 Wiki，跨会话、跨 agent、跨设备；可从 agent 历史里自动蒸馏可复用技能 | 第 5 节（上下文文件） |
| T14 | MemTensor/MemOS | 12,517 | 2026-11-09 | Apache-2.0 | 超持久记忆 + 混合检索 + 跨任务技能复用，README 自述省 35.24% token；提供 DeepSeek Harness 插件，接自动召回、后台捕获、混合检索与本地 Memory Viewer | 附录 D |
| T15 | basicmachines-co/basic-memory | 4,713 | 2026-11-26 | AGPL-3.0 | Markdown 本地优先 + MCP；知识以链接和双链组织，检索回到原始文件 | 第 5 节 |
| T16 | zilliztech/memsearch | 2,924 | 2026-11-25 | MIT | Markdown 存内容、Milvus 做混合检索；明确支持 Claude Code、Codex、DSH | 附录 D |
| T17 | MemTensor/memmy-agent | 2,227 | 2026-11-23 | MIT | DSH、Claude Code、Codex、OpenClaw、Hermes 共用同一份本地记忆 | 附录 D |
| T18 | langchain-ai/langmem | 1,792 | 2026-11-16 | MIT | LangGraph 的长期记忆 store，配后台记忆管理器；把"什么时候记、什么时候用"交给独立的记忆进程 | 第 10 节（验收） |
| T19 | Tencent-Hunyuan/Hy-Memory | 2,093 | 2026-11-18 | 见仓库 | 2026-10-15 开源；专门做记忆抽取的 Hy-Memory-30B-A3B 模型（30B 总参 / 3B 激活）+ 三场景记忆管线 + MemHub 本地客户端 | 第 8 节 |
| T20 | letta-ai/letta-code | 3,914 | 2026-11-26 | Apache-2.0 | 有状态的 agent harness，README 自述 agent 会重写自己的 memory、skills、prompts、harness；CLI + chat.letta.com + Telegram + Slack + Discord 多入口。旧的 `letta-ai/letta` 仓库（25,540 star）里的 V1 API 已进 archive 分支 | 第 8 节 |

## 二、开源项目：规格、文档与上下文文件层（T21–T26）

这一层解决的是"需求本身写成什么形态"。看它的产物是文件还是数据库，看它有没有把决策和状态分开。

| # | 项目 | star | 最后提交 | 许可证 | 能借鉴的具体做法 | 落点章节 |
|---|---|---|---|---|---|---|
| T21 | github/spec-kit | 151,435 | 2026-11-25 | MIT | GitHub 官方的规格驱动工具包：`specify init` 起项目，按 specify → plan → tasks 走，产物 spec.md / plan.md / tasks.md / checklist.md | 第 2 节、第 7 节 |
| T22 | Fission-AI/OpenSpec | 75,760 | 2026-11-24 | MIT | 另一套 SDD 骨架，产物是 proposal / specs / design / tasks 四件套；topics 里直接挂着 context-engineering | 第 2 节 |
| T23 | bmad-code-org/BMAD-METHOD | 55,751 | 2026-11-12 | 见仓库 | Agile + AI 驱动的开发方法论，v6.12 稳定版与 v7 alpha 并行 | 第 2 节 |
| T24 | modelcontextprotocol/servers（memory 参考实现） | 92,254 | 2026-11-18 | 见仓库 | 官方 MCP memory server：实体 / 关系 / 观察写进单个 JSONL，工具面是 create_entities / create_relations / add_observations / delete_* / search_nodes / open_nodes / read_graph。**检索是字面小写匹配，没有嵌入与排序**；无时间概念；read_graph 全量读 | 第 2 节、第 8 节 |
| T25 | upstash/context7 | 65,443 | 2026-11-26 | MIT | 按需拉最新文档的 MCP，替代"把整份手册塞进上下文"的做法 | 第 5 节 |
| T26 | affaan-m/everything-claude-code | 310,875 | 2026-11-20 | MIT | agent harness 优化集合，中文 README 自述带"自动跨会话保存 / 加载上下文"的钩子，以及"从会话自动提炼模式成可复用技能" | 第 9 节 |

## 三、开源项目：编码 agent 本体（T27–T35）

这一层是会话的载体。判断标准只有一条：**它自己往哪里写记忆**。README 里写"支持跨会话记忆"的和真的落盘的，差别很大。

| # | 项目 | star | 最后提交 | 跨会话记忆的落点 |
|---|---|---|---|---|
| T27 | anthropics/claude-code | 157,107 | 2026-11-26 | auto memory 写 `~/.claude/projects/*/memory/` 的纯 Markdown，MEMORY.md 每次只加载前 200 行 / 25KB；JSONL 会话可恢复；/rewind 留约 30 天检查点 |
| T28 | openai/codex | 136,525 | 2026-11-26 | AGENTS.md 上限 32KiB；`codex continue` / `resume` 找回自己的任务；memories 默认关闭，由后台生成，存在 `~/.codex/`，用 /memories 与 config.toml 管 |
| T29 | anomalyco/opencode | 229,169 | 2026-11-26 | AGENTS.md 通路；仓库内有 worktree profile 机制 |
| T30 | google-gemini/gemini-cli | 109,165 | 2026-11-25 | AGENTS.md 与 GEMINI.md 常驻；自身无内建跨会话记忆，靠插件补 |
| T31 | cline/cline | 71,842 | 2026-11-26 | SDK / IDE 扩展 / CLI 三形态；跨会话记忆靠外部 MCP |
| T32 | aaif-goose/goose | 56,991 | 2026-11-26 | 扩展机制为主，记忆交给插件层 |
| T33 | QwenLM/qwen-code | 30,951 | 2026-11-26 | AGENTS.md 通路 |
| T34 | charmbracelet/crush | 29,172 | 2026-11-26 | Go 写的终端 agent；记忆走外部组件 |
| T35 | openclaw/openclaw | 395,262 | 2026-11-26 | 仓库自带 `.agents/`、`.openclaw/worktree-profiles`、`custodian-skills`、`skills` 目录；版本 v2026.11.10（8,309 commits、7,671 PR、349 contributors）。它同时是多篇记忆投毒论文的实验对象 |

## 四、大厂方案（V1–V14）

厂商方案的价值在机制，不在产品名。以下条目都给了可直接引用的机制与数据，引用时须写明"厂商自报"。

| # | 厂商与方案 | 时间 | 机制与数据 | 落点章节 |
|---|---|---|---|---|
| V1 | Anthropic · The components of agent memory | 2026-11-06 | 四层记忆（可搜索 transcripts / memory notes / memory representations / 每次会话注入的上下文）；dreaming 做四件事（纠错、补写笔记、建 wiki、决定下次预加载什么）。35 万文件语料：wiki 从 2 个 session 扩到 128 个，答对比例 13%→48%，wiki + search 54%→61%，仅 search 53%；跨文件综合题 wiki 87% vs 73%。CL-Bench：Opus 5 均分 0.564→0.828、Sonnet 4.6 0.330→0.364；给强模型套固定规则有害（Opus 5 增益 −0.234），改成"先读记忆 → 提假设 → 再验证"让 Sonnet 4.6 到 0.641。**官方自报，无第三方复现** | 第 4、5、9 节 |
| V2 | Anthropic · Claude Code 指令层 | 2026-06-18 | root CLAUDE.md 会话开始加载且压缩后重新读取；子目录 CLAUDE.md 按需加载；建议单文件少于 200 行、指定 owner、像代码一样评审 | 第 4 节 |
| V3 | OpenAI · ChatGPT 记忆（Dreaming V3） | 2026-06-04 | 记忆整合系统换代，三个评估目标＝延续上下文、遵循偏好与限制、随时间保持最新；记忆摘要页可查看与改写 | 第 8 节 |
| V4 | OpenAI · Agents API | 2026-09-10 | 公测；Codex 同款执行框架托管云端 agent，靠持久会话与编排层管上下文与恢复 | 附录 D |
| V5 | Microsoft · Foundry Agent Service memory | 2026-06-03 | 新增 procedural memory：从轨迹里审计成功模式与缺失步骤，配 agent optimizer 做自改进；新增 TTL 提升可见性 | 第 8 节 |
| V6 | Microsoft · Copilot Studio persistent agents | 2026-10-15 | agent accounts + business process memory；agent 跨个人岗位与任期持续存在 | 第 2 节 |
| V7 | GitHub · Copilot Memory | 2026 文档 | 两类记忆＝repository-level facts（编码约定、架构决定、构建与测试命令、项目规则，与协作者共享）+ user-level preferences（个人偏好，个人使用）。官方文档明确写：**提示 Copilot 存储记忆并不保证被存下，模型自己决定是否存**；要一致的指令请用 custom instructions 而不是 Copilot Memory | 第 5 节、第 8 节 |
| V8 | GitHub · Copilot Dreaming / GitHub intelligence | 2026-10-28 | public preview：后台分析合资格会话与 PR review 反馈，识别有用信息、修正过时指引、删除重复记忆，可提出更新仓库记忆与指引/技能改动的建议；文档说明不需要保持对话打开 | 第 8 节 |
| V9 | Google · Vertex AI Memory Bank | 2026 文档 | 记忆生成 / 提取 / 整合 / 异步生成 / 事件流式提取 / 自定义主题与少样本；codelabs 里明确区分**会话服务＝短期、记忆库＝长期** | 第 2 节 |
| V10 | MongoDB × Google ADK | 2026-11-04 | durable memory + 可跨重启、横向扩容存活的会话状态；ADK 官方支持 Python / TS / Go / Java / Kotlin | 第 2 节 |
| V11 | 阿里云 · 百炼记忆库 | 2026-10-19 | 事实 / 画像 / 技能三类记忆；自动抽取 + 动态更新；TTL 过期走**软失效**（不物理删除，可回溯）；向量 + KV + 图 + 全文多路召回 + 改写重排；检索 900ms → 约 450ms，日期相关性 +66%；HaluMem(medium) 抽取 Recall 85.56% / 准确率 90.49 / F1 88.85%；记忆问答 85.15%，高于 Mem0 / Zep / Supermemory / Memobase；白盒配置、记忆变更日志与快照对比 | 第 8 节、第 10 节 |
| V12 | 阿里云 · 跨会话记忆工程设计与对账机制 | 2026-09-04 | 写作 / 取回 / 更新三环节；episodic 记忆存 YAML，带 source、observed_at、verification_status、confidence、sensitivity、retention；旧记忆与新事实做对账 | 第 8 节 |
| V13 | 腾讯 · TencentDB Agent Memory | 2026-08-20 | 四类资产统一注册表（Identity / Scope / Trust / Lifecycle / Governance）；Memory Proxy 先出上下文计划，再按预算裁剪，配额顺序＝任务约束与决策 > 代码结构与影响 > 方法与检查项 > 背景与知识补充；裁剪而非截断，清单可解释；捕获三道闸门＝结构化、可溯源、可否决 | 第 2 节、第 4 节 |
| V14 | 腾讯 · Hy Memory 2.0 + 上下文工程 | 2026-10-16 / 2026-11-10 | 混元专用记忆模型 30B 总参 / 3B 激活，宏观均分 55.49（Claude Opus 5 为 54.62），聊天记忆 LoCoMo 72.6%，每题 token 1159→703 降 39.3%；MemHub 覆盖 WorkBuddy、Cursor、Codex、Qwen Code、Hermes、DSH、OpenCode 等 10 种工具；自选股业务多跳召回 50%→90%，整体通过率 64%→81%。长对话侧：四层保鲜期模型、滚动摘要、选择性保留、工具输出外置（工具输出外置可砍 60%+ 上下文），压缩评测看早期约束是否保留 | 第 4 节、第 8 节 |

补充两条基础设施口径，都来自厂商官方文档，可直读：

- 火山引擎 AgentKit Memory（<https://docs.volcengine.com/docs/agentkit/Memory_overview>）：统一接口对接 mem0 / Viking 后端；预置策略（会话摘要、用户偏好、语义总结）+ 自定义 Prompt；写入异步，不阻塞主链路；检索支持标量过滤 + 向量混合、重排、时间衰减、冲突消解。
- 火山方舟《配置上下文压缩》（<https://ark.volcengine.com/region:cn-beijing/docs/context-compaction>）：`context_management.compaction` 默认阈值 192000 token；压缩只影响后续模型调用看到的上下文，**不删除 Session 的 Event 记录**。同站《上下文编辑》（<https://ark.volcengine.com/region:cn-beijing/docs/responses-api-context-editing>）提供 clear_thinking、clear_tool_uses 两条 beta 策略。这两条是"压缩、缓存、长期记忆是三件事"最直白的官方表述。

---

## 五、看着热闹但已经停更（只在正文当反例用）

star 数仍然挂在页面上，最后一次提交停在半年前以前的：

| 项目 | star | 最后提交 | 说明 |
|---|---|---|---|
| eyaltoledano/claude-task-master | 28,522 | 2026-04-23 | 需求拆解工具，半年多没有提交 |
| Aider-AI/aider | 50,225 | 2026-05-22 | 会话记录落在 `.aider` 文件里，每次编辑一个 git commit |
| RooCodeInc/Roo-Code | 24,236 | 已归档 | 仓库标记 ARCHIVED，不再维护 |
| mem0ai/openmemory | 108 | 2026-07-29 | 跨 harness 搬运会话的方向很贴题，star 数太低，只作方向参考 |

另外两个在本次采集里取不到数据的仓库：`zepdev/zep`（GitHub 抓取失败、commits 源为空）、`Quark-Medical/rpmem`（4 star，论文配套代码）。

## 六、方向贴题、但 star 数很低的交接类小工具

只当做法示例，不进"高 star"清单：

| 项目 | star | 最后提交 | 能借鉴的地方 |
|---|---|---|---|
| FuRongJun-1999/dsh-memory | 741 | 2026-11-26 | DSH 插件"灵枢 LINGSHU" |
| Jordanwei1/jiaojie-skill | 92 | 2026-08-20 | 交接 Skill 的字段：目标 / 决策 / 废案 / 产物 / 下一步，跨窗口跨模型 |
| 0range-x/triple-layer-memory | 14 | 2026-03-07 | session 交接摘要机制 |
| yuangyong/handoff-memory | 8 | 2026-11-23 | 本地优先交接 CLI：save / resume / check / history / show，JSON 输出，自动采 Git 分支与 HEAD，拦截 key |

## 七、怎么用这份清单

**按团队现状三选一**，成本从低到高：

1. **纯文件起步**：一份 AGENTS.md 放长期规则，一份状态文件放"现在到哪了"，仓库本身用 git 记历史。T13（memU，500 行记忆核心）、T15（basic-memory）、T12（ai-memory）的形态接近这个量级，先把交接物写清楚，再考虑自动记忆。
2. **加一层自动记忆**：T5（OpenViking，目录带摘要的虚拟文件系统）、T2（mem0，只增不覆盖的抽取）、T11（graphiti，带有效期的时序图）各有侧重，选一个接上已有 MCP 或 harness。接入前先用第 10 节的验收口径跑一轮基线。
3. **走平台托管**：V11（阿里云百炼记忆库）、V13（腾讯 TencentDB Agent Memory）、V9（Google Memory Bank）、V6（Copilot Studio persistent agents）都有现成的过期、审计、跨用户隔离能力，代价是记忆存在别人的服务里，团队要过一遍合规。

**四个坑**：

- **自家 benchmark 别当结论**。xerj 的公开评测里 XERJ semantic recall top-5 命中率 94.7%、ReMe hybrid 93.3%、Mem0 88.0%，数据来自 xerj 自己维护的 85 条记忆 / 75 个问题的集合，对自家产品有利。同理 T7（supermemory）、T19（Hy-Memory）、V11 的分数都要读成厂商自报。
- **开源不等于能自托管**。T3、T4 这类四语言栈项目背后有商业团队，服务端能力往往不开源；README 上的分数还可能来自托管平台（T2 的 README 自己写了这一点）。
- **协议要看清**。T5、T15 是 AGPL-3.0，做二次开发并对外提供服务时要重新评估；其余多为 Apache-2.0 / MIT。
- **工具会换，字段别换**。T24（MCP 官方 memory server）的检索是字面小写匹配，没有嵌入与排序；字段名拼错，召回立刻失效。交接物的字段名要定死并写进仓库指令。
