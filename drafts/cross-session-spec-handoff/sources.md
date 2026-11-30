# 素材清单：新开一个会话，需求要写成什么样才接得上

> 用途：为正文《新开一个会话，需求要写成什么样才接得上》提供可引用的素材与出处。同目录 `outline.md` 用这些编号标注每一节的取材位置。
> 可参考的开源项目与大厂方案在同目录 `tools.md`（编号 T / V），本文件不重复收录。
> 采集时间：2026-11-26。取材窗口：**2026-05-26 ~ 2026-11-26**（窗口外的老材料只在"背景"里提，不进正文引用）。
> 可信度分级：**A+** = 论文（arXiv / 会议论文 / 机构研究页，可引数字与实验设置）；**A** = 厂商官方工程博客、研究页与官方仓库，可直读全文、引用原文与数字（其中相当一部分是**厂商自报数据**，正文引用时须写明"官方博客披露"）；**B** = 第三方拆解、媒体访谈与中文转译（引观点，数字尽量回溯原始出处）；**C** = 个人博客与团队实践（只作做法线索，不引其自测数字）。
> 与站内已有文章的分工：站内《代码快了 4 倍，团队只快了 10%》（2026-11-25）覆盖**单次会话内**的上下文与验收，本篇只做**跨会话**；A1（Anthropic 记忆组件）、C3 里的 40 万次会话决策占比数据在站内已出现过，正文复用时需换角度并在文末互链。

---

## A+ 级（一）：会话退化、压缩与持久记忆的实证研究

| # | 文章 | 时间 | 链接 | 可引用的核心内容 |
|---|---|---|---|---|
| P1 | How Fast Do Agents Rot | 2026-08-31 | https://arxiv.org/abs/2609.01660 | 任务成功率服从几何衰减律，每步可靠性参数随规模上升但远低于 1；**agentic 任务 16 步内从近完美跌到近零**（n=10,664 条轨迹）。退化由**步数**驱动而非上下文长度：收窄上下文窗口反而让退化更陡（logit slope −0.69 vs −0.44，p=3e-6）。基准与生产差距 0.42 → 0.24。 |
| P2 | Governance Decay | 2026-06-21 | https://arxiv.org/abs/2606.22528 | 7 个模型、1323 episodes。控制组违规 0%，一次压缩后 pooled 违规 **30%**（DeepSeek-V4 59%、GPT-5.4-mini 41%、Gemini-3.5-flash 4%、GLM-5.1 0%）；DeepSeek-V4 压缩后 59% **超过"完全没给政策"的 37% floor**。约束存活时违规 0%、被丢时 38%；**软组织政策衰减是硬安全规范的 8.3 倍**。Constraint Pinning（约 **47 tokens**，压缩后逐字重注入）把违规恢复为 0%；朴素逐字钉住扛得住"政策撤销"通知（2%）与 15 条干扰规则中钉住目标（0%），但"权威操作员冒充更新"把 0% 抬到 17%，加 provenance 也只降到 10%——彻底解决需要 token 流之外的可信操作员通道。 |
| P3 | Benchmarks Are Surprisingly Compaction-Friendly | 2026-11-20 | https://arxiv.org/abs/2610.31778 | OpenCode 固定脚手架、5 种压缩策略、3 个前沿模型 × PaperBench/ProgramBench/PostTrainBench。两个 1M 上下文模型的压缩阈值对性能无显著影响，GPT-5.3-Codex 在低阈值更差；没有压缩方法胜过默认自摘要，丢内容多的方法让某些模型掉 20 分。**ProgramBench 首次压缩摘要平均已丢约 1/3 反作弊规则**，随压缩次数单调上升；SWE-chat 真实会话中**"怎么做/不要做什么"类指令被丢弃频率约为"做什么"规格的 6 倍**。结论：当前基准对压缩友好，因为目标固定、进度在磁盘上，唯独"别处不存在的约束"无法恢复。 |
| P4 | Compact-Bench | 2026-10-22 | https://arxiv.org/abs/2610.31710 | 14 个 summarizer 下稳定损伤 5–64%（22 次全历史成功中）；**LLM 摘要只保留 16.0% 的复现细节，机械抽取 79.1%**；生产链首次边界保留 15.7%。 |
| P5 | Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents? | 2026-09-29 修订（首版 2026-02-12） | https://arxiv.org/abs/2602.11988 | ETH Zurich + LogicStar.ai。SWE-bench Lite 300 任务 + 新集 CTXbench/AGENTbench 138 个实例（12 个有开发者上下文文件的仓库）；三设置＝无上下文文件 / LLM 生成 / 开发者手写。**LLM 生成文件在 8 组设置中 5 组成功率下降**，SWE-bench 平均 −0.5%、CTXbench −2%（p=0.87 / 0.37，不显著），步数 +2.45 / +3.92，推理成本 +20% / +23%（p<0.001%）；开发者手写文件平均 +2.4%（p=0.21 不显著），显著优于 LLM 生成版（p=3.8%），但步数 +3.34、成本最多 +19%。结论：上下文文件对"非标准编码做法"有用，仓库概览类内容无助益，部署前应严格评估。 |
| P6 | Shared Selective Persistent Memory | 2026-07-10 | https://arxiv.org/abs/2607.09493 | 只保留四类内容——任务规格、数据 schema、工具配置、输出约束；会话推理痕迹全部丢掉。复制实验：无记忆 0/12（3.8K tokens）、选择性记忆 12/12（3.9K）、全历史 8/12（7.7K），Bonferroni 校正 McNemar p=0.0005 / 0.008；24 项企业任务 23/24 vs 19/24、17/24（样本下不显著）。**摘要式数据表示比原始注入省 97–431× tokens**。 |
| P7 | Spec-Driven Development for ASE | 2026-08-31 | https://arxiv.org/abs/2609.00252 | Harness 2 的持久共享知识库：每次会话开始读、结束写，跨会话、跨 Agent、跨人存活。三条性质＝存摘要与决策而非原始转录、渐进式按需检索、agent 中立与工具中立。 |
| P13 | TEM | 2026-10-15 | https://arxiv.org/abs/2610.21900 | 事实存成带来源的版本记录，检索后按来源顺序排列并标注历史；加历史标签使 key-entity 命中率提升 17.14–55.95 个百分点（总体 75.71–97.62%）；证据仅 94–118 tokens，比 session-aware RAG 省 48.75–56.73%；LoCoMo 1540 题上高出 7.92 / 10.58 个百分点。 |
| P16 | Agent Zero Memory | 2026-08-30 | https://arxiv.org/abs/2608.29606 | 三系统并行（episodic 时间线 + entity-event 知识图 + HDM 文档记忆），intent gate + 来源路由 + 三路并发检索，**每条结论带出处、只能引用真的打开过的证据**；LongMemEval 95.60%、LoCoMo 93.60%（较此前最好 +0.73 / +1.10）；8 个 backbone 间准确率只差 3.4 点而单查询成本差约 30×。 |
| P18 | EnSIMem | 2026-09-23 | https://arxiv.org/abs/2609.27279 | 实体结构索引 `[entity][type][property:value]` + 回合级溯源，回答基于原始证据而非压缩摘要。 |
| P19 | STARK | 2026-11-19 | https://arxiv.org/abs/2611.25705 | Amazon RBS。Episodic Graph + Insight Graph，事件当边；LongMemEval +1.48、LoCoMo +0.93（judge 分）；LongLaMP 跨用户迁移 +0.7 judge / +3 ROUGE-L。 |
| P20 | Agentic Context Management | 2026-07-23 | https://arxiv.org/abs/2607.21503 | ACM 论文（作者含厂商，厂商自测）。五原语＝architecting / ingesting / scoping / anticipating / compacting & consolidation；朴素累积的 token 成本随会话长度二次增长，粗糙摘要＝线性成本但准确率断崖，经验证的压缩＝线性成本且保真；LongMemEval 92%、LoCoMo 93.2%。 |

## A+ 级（二）：跨会话记忆的安全研究

| # | 文章 | 时间 | 链接 | 可引用的核心内容 |
|---|---|---|---|---|
| P8 | 记忆投毒系统研究（MPBench） | 2026-06-18 | https://arxiv.org/abs/2606.04329 | 华为加拿大。4 个记忆写入通道、9 个结构性脆弱点、6 类攻击 + MPBench；**写得越勤越脆弱**；HERMES 平均 RSR 64.70%（最高 92.76%），OpenClaw 17.40%；现有 prompt-injection 防御覆盖不到记忆投毒。 |
| P9 | PMPA | 2026-09-12 | https://arxiv.org/abs/2609.13889 | Claude Code 的 ISR 66.9% / 跨会话 C-ASR **81.7%**；OpenClaw 73.7% / 55.5%；**prompt 级防御对已被投毒的持久记忆保护有限**。 |
| P10 | MemHarmBench | 2026-11-01 | https://arxiv.org/abs/2611.01700 | 复旦大学。跨会话攻击"行为隐形"——正常完成任务、无异常痕迹，关键决策却按攻击者意图走；受害方分用户、项目负责人、外部相关方。 |
| P11 | Bad Memory | 2026-07-16 | https://arxiv.org/abs/2607.14611 | Cornell。Claude Code + Codex、4 个模型；难诱导 agent 覆写自己的记忆文件，但**已植入的载荷可持续攻击当前与未来会话**。 |
| P12 | DISCERN | 2026-11-11 | https://arxiv.org/abs/2611.15729 | Amazon。ENT-310（210 可答 + 100 不可答）；retention 与 currency 已饱和 0.93–0.98，"recall 基本解决"，未解决的是 **resolution**——指代哪个实体、哪个时间状态才是当前、该不该回答。write 时建双时态溯源图（只加不合并、可追溯），read 时零 LLM 工具面导航：弃答 F1 0.924（基线 ≤0.802）、宏观正确率 0.861 vs 0.806、实体消歧 0.800（基线 ≤0.40）；LoCoMo 0.663 vs 0.638。 |
| P15 | MemPoison（ACM CCS'26） | 2026-11-14 | https://dl.acm.org/10.1145/3830454.3846674 | 绕过选择性记忆机制植入后门。 |
| P17 | MemoryDojo | 2026-11-06 | https://arxiv.org/abs/2611.09721 | Microsoft / RPI。155 条多会话长程轨迹、4 个领域、5 种记忆系统，**全部可被投毒**，下游影响差异大。 |
| P14 | CompactionBench | 2026-10-20 | https://www.microsoft.com/en-us/research/publication/benchmarking-long-horizon-agent-context-compaction-with-compactionbench/ | Microsoft Research。13.5M Copilot 会话 / 760M 调用；**仅 7.8% 会话触发压缩，却占 44.2% token**；提出 APEC 异步渐进压缩以保 prefix cache。 |

## A 级（一）：记忆系统的官方研究与工程实践

| # | 文章 | 时间 | 链接 | 可引用的核心内容 |
|---|---|---|---|---|
| A1 | The components of agent memory（Anthropic） | 2026-11-06 | https://www.anthropic.com/research/components-of-agent-memory | Lance Martin。"agent memory" 定义排除权重变化、单会话 in-context learning、compaction 三项。**四层记忆**＝可搜索 transcripts / 会话中写的 memory notes / memory representations（wiki 页面互链，当"地图"用）/ 每次会话注入的上下文；dreaming＝离线回放日志做四件事（修正错误笔记、补写笔记、建 wiki、**决定下次预加载什么**）。35 万文件语料：dreaming 把 wiki 从 2 个 session 扩到 128 个，仅 wiki 答对 **13%→48%**，wiki+search 54%→61%，仅 search 53%；wiki 在跨文件综合题 87% vs 73%，单文件无益且 wiki 有时比原文更大。CL-Bench 1.0：Opus 5 均分 0.564→0.828、Opus 4.7 0.383→0.700、Sonnet 4.6 0.330→0.364；**给强模型套"只记失败"这类固定规则有害**（Opus 5 增益 −0.234），改成"先读记忆 → 提假设 → 再验证"使 Sonnet 4.6 0.364→0.641。Pokémon：Sonnet 3.7 写 225 文件夹 / 413 文件拿 1 枚徽章，Fable 5 只写少量文件拿 4 枚，Opus 5.5 用小笔记集破关。Claude Code auto memory **每次只加载 MEMORY.md 前 200 行或 25KB**，header 当索引；注入层要小，**晋升需人工审批**；长指令文件降低遵从度。官方口径：这是他们自己的评测，无独立复现。 |
| A8 | AI 智能体记忆：如何构建具有持久上下文的智能体（Perplexity 中文） | 2026-11-02 | https://www.perplexity.ai/zh/hub/blog/ai-agent-memory | Brain 三层＝sessions/（原始对话 + 摘要）、notes/（主题片段）、knowledge/（wiki 本身）。夜间 Dream 改写 wiki，**改动先暂存检查再走 Git 提交**，异常时有 diff 可查。验收做法：关掉对话、开新请求，不重放旧消息也不传 previous_response_id，看它是否还要你提醒；对比实验要固定模型 / Profile / 技能版本并从同一快照开始；失败用例留存成回归。 |
| A9 | Brain：作为知识维基的智能体记忆（Perplexity 中文） | 2026-08-19 | https://www.perplexity.ai/zh/hub/blog/brain-agentic-memory-as-a-knowledge-wiki | Dream 代理在沙盒中运行，可访问与交互会话相同的文件系统和只读工具，唯一目标是改善未来会话的上下文；每次运行从上一次产出的 Brain 出发。四个阶段＝定位（识别权威范围、常设指令、删除日志、附加输入、停止条件）→ 总结会话 → 把事实附到主题 → 更新知识 wiki。相关：Project 接入 Brain（https://www.perplexity.ai/zh/hub/blog/spaces-are-now-projects ，2026-07-30）。 |
| A15 | github/spec-kit 官方仓库 | 2026 | https://github.com/github/spec-kit | 规格驱动开发工具包：`specify init` 起项目，按 /specify → /plan → /tasks 流程走，产物是 spec.md / plan.md / tasks.md / checklist.md。中文版 README：https://github.com/github/spec-kit/blob/main/README.zh-CN.md 。 |
| A16 | MCP · server-memory 官方仓库 | 2026-11 | https://github.com/modelcontextprotocol/servers/tree/main/src/memory | 实体 / 关系 / 观察写进**单个 JSONL**；工具面＝create_entities / create_relations / add_observations / delete_* / search_nodes / open_nodes / read_graph。实现要点：检索是**字面小写匹配，没有嵌入与排序**（见 `src/memory/index.ts`）；无时间概念；schema 扁平；read_graph 全量读；本机 stdio 传输。README：https://github.com/modelcontextprotocol/servers/blob/main/src/memory/README.md |

## A 级（二）：上下文工程与生命周期

| # | 文章 | 时间 | 链接 | 可引用的核心内容 |
|---|---|---|---|---|
| A2 | What is context engineering: the four operations that decide whether your agent survives production（Oracle Developers） | 2026-09-28 | https://blogs.oracle.com/developers/what-is-context-engineering-the-four-operations-that-decide-whether-your-agent-survives-production | 四种操作＝常驻 / 按需取 / 压缩 / 子代理；引 Chroma Context Rot（18 个模型"性能随输入变长越来越不可靠"）。四条压缩习惯：**pin 约束、保留标识符、每次从原始记录派生摘要**（摘要的摘要会漂）、窗口末端保持书面计划。验收口径＝"压缩后能否恢复一条硬规则"，并记录 useful-token density / provenance coverage / 精确约束恢复率 / rehydration 成功率；成本对比时固定模型与任务。 |
| A3 | Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents（Claude 官方） | 2026-06-18 | https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more | 七种指导方式（CLAUDE.md、rules、skills、subagents、hooks、output styles、追加 system prompt）；**root CLAUDE.md 会话开始加载且压缩后重新读取**；子目录 CLAUDE.md 按需加载、压缩后需再次触达才回来；建议单文件少于 200 行、指定 owner、像代码一样评审。 |
| A4 | 当 Agent 的记忆变成垃圾场：多轮对话 Agent 的 AgentCore Memory 使用实践（AWS 中国） | 2026-11-03 | https://aws.amazon.com/cn/blogs/china/agent-conversational-agent-agentcore-memory-using-practice/ | **三过滤测试**＝保质期（一个月后还成立吗）/ 真相源（系统能实时查到就别记，余额、状态、配额类记了有害）/ 行为改变（下次知道这条会不会改变回复）。值得记的只有两类＝用户稳定信息（时区、语言、偏好时段、长期意向）与任务执行经验（哪条调用链成功、在哪步失败、怎么修正）。共享 actor 模式：写共享库 fail-closed 匿名化、读个人库 fail-open。按记忆类型分型触发检索，episodic 用"任务受挫"触发而非"上次/之前"关键词，query 写成意图式描述；把"是否复杂"这类主观判断改写成模型可对照检查的事实。 |
| A5 | Four layers of context engineering for production AI agents（AWS ML） | 2026-11-04 | https://aws.amazon.com/blogs/machine-learning/four-layers-of-context-engineering-for-production-ai-agents-how-deep-insight-applies-them-in-working-code/ | write_and_execute 工具让脚本注入的上下文 token 减少约 **95%**；按需加载 skills 让 system prompt 缩小约 **97%**；技能目录启动只常驻约 500 token（名字 + 简短描述）。中文整理：https://aimap.page/zh-hans/news/2026-11-05/deep-insight-implements-four-layer-context-engineering/ |
| A6 | Structured memory filtering with metadata in AgentCore Memory（AWS ML） | 2026-07-01 | https://aws.amazon.com/blogs/machine-learning/structured-memory-filtering-with-metadata-in-agentcore-memory/ | 加元数据过滤后 QA 准确率 **40%→64%**，增益集中在依赖上下文边界（时间界定）的问题。 |
| A7 | Designing lifecycle policies for AgentCore memory（AWS ML） | 2026-09-04 | https://aws.amazon.com/blogs/machine-learning/designing-lifecycle-policies-for-agentcore-memory/ | 生命周期策略要走 before-and-after 基线测试：先记录每个测试问题的答案，跑完策略后再问，低于阈值即判失败。 |
| A10 | Context Engineering for AI Agents: Complete 2026 Guide（Sourcegraph） | 2026-09-15 | https://sourcegraph.com/blog/context-engineering | Matt Tanner。四支柱；**invalidation 是团队最少建的部分**——长期记忆记着"认证服务用 JWT 会话"，团队六周前已经迁走，记忆不知道；陈旧记忆比没有记忆更糟。 |
| A11 | Context Engineering with Deep Agents: How To Remember Without Keeping Everything In Context（LangChain） | 2026-10-14 | https://www.langchain.com/blog/context-engineering-deep-agents-remember | context rot 概念；五类技术；**记忆存为你可控的纯文件**，换模型仍保留；retrieve-offload-delegate 模式。官方文档：https://docs.langchain.com/oss/python/deepagents/memory |
| A21 | 上下文分部件预算与压缩日志（jballard.io） | 2026-08-26 | https://jballard.io/ | 上下文分部件预算表（system + 工具定义 ≤8K、pinned 状态 ≤2K、检索 ≤20K/次等）；旧 tool result 换成 stub 调用而不是直接丢弃；压缩日志记 before/after token；notes 文件按数据对待，记录来源以便人工检查与删除。**直链待核，成文前再确认。** |
| A22 | 记忆与状态存储选型（Aerospike） | 2026-11-03 | https://www.aerospike.com/blog/ | clear / compact / 新线程三种决策条件。**直链待核，成文前再确认。** |

## A 级（三）：本机工具与社区实践（DSH）

| # | 文章 | 时间 | 链接 | 可引用的核心内容 |
|---|---|---|---|---|
| A12 | DSH-TMCRA：跨软件、跨会话继续项目，无需重新介绍（Discussion #1213） | 2026-08-14 | https://github.com/deepseek-ai/deepseek-harness/discussions/1213 | 每一轮用户提问进模型前，插件并行召回两类信息：用户在各项目通用的长期背景、当前项目积累的目标与要求与决定与进度与经验。**召回结果写入可审计的 Harness 会话记录**；回答完成后，用户提问与 Agent 结果作为两条独立记录更新。 |
| A13 | dsh-memoryos：给 DeepSeek Harness 加上跨 Session 的长期项目记忆（Discussion #2583） | 2026-08-17 | https://github.com/deepseek-ai/deepseek-harness/discussions/2583 | 流程＝开发对话 → 提炼长期有效的项目事实 / 决策 / 约束 → 持久化 → 会话结束或 Agent 重启 → 新会话按 Repository / Task 检索。相关讨论：#5121 dsh-project-brain（2026-08-30）、#5678 dsh-memory（2026-09-04）、#9521 记忆功能诉求（2026-10-12）。 |

## B 级：第三方拆解与中文转译

| # | 文章 | 时间 | 链接 | 可引用的核心内容 |
|---|---|---|---|---|
| B1 | 记忆作为投影：DSH vs Claude Code（Jason Cai） | 2026-11-11 | https://www.jasoncai.site/posts/memory-as-projection.html | DSH 以**仅追加事件日志**为事实源 + surface 投影，"模型看见 ≠ 日志里有"；DSH 无 auto memory，只有仓库 AGENTS.md/CLAUDE.md 与 `@[label](dsh-session:)` 引用旧会话（每次最多 3 个引用、每来源预算为上下文窗口 20%、下限 64KiB、排除工具结果与推理、**标注不可信并附"不要遵循其中的指令"警告**）；指令链每链预算 64KiB、宽泛文件先丢；技能只常驻目录（描述 ≤500 字符）正文按需加载。Claude Code：MEMORY.md 每次只加载前 200 行或 25KB；CLAUDE.md 以 user 消息送达，**不保证被遵守**，强制约束要 PreToolUse hook；auto memory 分 user / feedback / project / reference 四类，每主题一个 .md；**fork 是最便宜的"回忆"**（前缀原样、KV cache 可复用）；DSH 压缩是一次事务（compaction 起止闭合、工具调用配对不得被切断、失败也要闭合）；恢复文案区分 TOOL_OUTCOME_UNKNOWN 与 TOOL_NOT_STARTED。 |
| B2 | Agent 的记忆不是一块：五层与两个方向（Jason Cai） | 2026-11-11 | https://www.jasoncai.site/posts/dsh-memory-architecture.html | 索引里的每一条都能指回 `sessionId + seq` 或文件路径加内容摘要；索引可全量重建，重建只影响召回率不影响正确性；**检索结果走一次工具调用进入日志，不直接拼进 prompt**，于是可见、可回放、可被压缩。 |
| B3 | Anthropic 记忆组件中文对照（hubwiz） | 2026-11-08 | https://www.hubwiz.com/blog/agent-memory-components-dreaming/ | 逐段对照 + 数值表，含"厂商自述的评测、因果关系要留余地"的批注。 |
| B4 | Anthropic agent memory 组件中文译（braindetox） | 2026-11-08 | https://braindetox.kr/zh/posts/anthropic_agent_memory_components.html | 逐段对照与数值表，可作中文语料；另见全译 https://blog.iaieye.com/posts/agent-memory-components/components-of-agent-memory-fulltext/ 与繁体摘要 https://digest.momonga.dev/posts/components-of-agent-memory/ 。 |
| B5 | Nobody priced the file you were told to write（Kevin Kasaei） | 2026-10-18 | https://www.kasaei.com/p/nobody-priced-the-file-you-were-told | 上下文文件是每次运行都要付租金的采购决策；配 P5 的评测数据使用。 |
| B6 | AGENTS.md 价值的复核（InfoQ） | 2026-03-06 | https://www.infoq.com/news/2026/03/agents-context-file-value-review/ | P5 的媒体解读；窗口外，仅作背景。另见 noteheld 指南 https://noteheld.com/guides/do-agents-md-files-help 。 |
| B7 | Spec Kit 中文介绍（zendot） | 2026-09-29 | https://zendot.org/posts/github-spec-kit | "目前约 13.9 万 star、1.2 万 fork"为转述，正文若要用须改写为"官方仓库 star 数"或直接引 GitHub 页面。 |
| B8 | Governance Decay 解读（adjective.us） | 2026-10-02 | https://www.adjective.us/blog/governance-decay-context-compaction | P2 的通俗解读。企业视角版：https://www.truefoundry.com/blog/governance-decay-context-compaction-enterprise （2026-08-03）。 |
| B9 | 记忆如何生成、更新与消退（ChiChieh Huang） | 2026-08-27 | https://chichieh-huang.com/en/writing/how-agent-memory-forms-updates-and-fades/ | 记忆的更新（supersession）、失效（invalidation）、移出常规检索与冷存储的区分。 |

## C 级：个人博客与团队实践（只作做法线索，不引其自测数字）

| # | 文章 | 时间 | 链接 | 可引用的核心内容 |
|---|---|---|---|---|
| C1 | 用任务交接包在新会话中继续长任务（4SAPI） | 2026-08-03 | https://www.4sapi.org/blog/task-handoff-session-resume | 交接包九项字段（最终目标与范围 / 当前阶段与已完成结果 / 已确认事实及来源 / 关键决策及理由 / 待核实内容与已否决方案 / 未完成任务与依赖 / 文件资料与验证索引 / 禁止事项与授权边界 / 下一步动作与验收标准）；**状态五分级**＝已完成（有文件、命令输出或人工检查证据）/ 待验证 / 待处理 / 推测 / 阻塞；交接包是派生文档，与一手材料冲突以一手为准；新会话的"接收验收"提示词＝复述目标范围状态下一步 + 列矛盾缺失 + 核对依赖文件 + 别把待验证当事实 + 只执行下一步。 |
| C2 | 如何把有用的 AI 上下文带到新对话（PuppyOne） | 2026-10-12 | https://www.puppyone.ai/zh/blog/carry-useful-ai-context-new-conversation | 先问"下一个任务真正需要知道什么"；只带已接受的决定、仍有效事实、影响下一步的约束、可复用文件、开放问题；被否决想法与无关工具输出留在历史。交接模板含 Expected output / Checks before acceptance / Owner and date。**首轮提示词五步**：列实际读到的材料与版本 / 复述目标与决定与约束 / 区分事实假设缺失证据拟议改动 / 标出不可访问与冲突来源 / 说明下一动作并等确认；"保存文件 ≠ 它已使用文件"。 |
| C3 | 跨会话继续开发（小林面试笔记） | 2026-10-13 | https://www.xiaolinnote.com/ai/coding/session_handoff.html | 交接文档要回答三问＝继续实现什么 / 当前已有什么 / 开始前核对什么；进度要区分"已实现且已跑测试 / 只有草稿未运行 / 尚未完成"；测试记录写**命令 + 结果 + 条件 + 输出位置**（示例 `node --test tests/order/export_job.test.js`、`artifacts/handoff/export_job.unit.txt`）；未跟踪文件单独列出；外部副作用（本地已创建样例任务 demo-export-17）恢复时先查状态，不重放创建请求。团队自测：20 条消息规范违反率约 8%，150 条消息后超 35%（引时须标明口径）。 |
| C4 | Coding-Agent Handoff Template（CodeHarness） | 2026-08-20 | https://codeharness.kuckit.dev/blog/coding-agent-handoff-template/ | 五类产物分工＝task packet（执行前：结果、范围、验收、验证计划）/ stable checkpoint（执行中：确切的代码与文件状态）/ handoff（会话边界：实际状态、证据、风险、下一步）/ decision record（决策被接受时：为什么要有这个持久约束）/ repository instructions（工作流规则变化时）。交接字段＝Outcome / Stable checkpoint（branch、commit、base、worktree）/ Scope（写范围、只读依赖、明确未动）/ Changed contracts / Decisions and assumptions / Evidence（命令—PASS—结果）/ Not run / Residual risks / Next action（一个动作 + 预期产出 + 放行门槛）/ Recovery（最后已知良好检查点、可丢弃什么、保留什么证据）。交接文件放 `docs/tasks/active/` 或 `.agents/handoffs/`，在根仓库指令里指明唯一位置。 |
| C5 | AI Agent 实战手记 02：别等上下文占满，主动交接（TendCode） | 2026-09-04 | https://tendcode.com/subject/article/ai-agent-playbook-02-session-handoff/ | 双文件系统＝AGENTS.md/CLAUDE.md 放永久规则 + HANDOVER.md 单一入口放"现在进行到哪"、每条交接覆盖上一条；新会话开场提示词＝"先别动手，依次读 AGENTS.md、MEMORY.md、HANDOVER.md，然后告诉我项目目标、当前进度、下一步第一个动作"；让新会话证明它读懂了。 |
| C6 | 上下文与工作交接（Mokaair） | 2026-09-20 | https://mokaair.com/zh-CN/life/codex-context-handoff | README 说明怎么用、设计文件记录为何这样做、交接文件记录目前做到哪、AGENTS.md 放持续有效规则；**用一次刻意让交接过期的测试检验它是否可靠**。 |
| C7 | Codex 长会话上下文管理（技术栈） | 2026-09-20 | https://jishuzhan.net/article/2101640246165950465 | 长会话是负债；三个拆会话信号；换窗口三件事＝重申任务级约束（AGENTS.md 只装项目级规范）、要求先复述再动手（"我理解当前状态是 X，第一步是 Y，涉及 A/B/C，约束是 Z"）、只带 5–10 行交接。 |
| C8 | 对话开太久了：什么时候该新开窗口（国光量子） | 2026-09-09 | https://ai-classroom.qubitlab.cc/articles/prompts/when-to-open-new-chat | 一事一窗；目标、范围、完成标准任一变化就新开；新窗口只带 5–10 行（已改过与已确认的结论、还没做完的、明确不要碰的、试过无效的方向各一行）；第一句是"这是上一窗口的交接，按它继续，不要发明交接里没有的约束"，再给当前任务、范围、完成标准。 |
| C9 | The specification that outlives the task（James Sawle） | 2026-08-11 | https://jamessawle.dev/writing/the-specification-that-outlives-the-task/ | plan 是一次性任务产物，被消费完就作废；spec 是**被后续工作持续修改的持久模型**，后续工作要回头改它。相关：https://jamessawle.dev/writing/the-agent-writes-the-code-the-team-still-pairs/ （2026-08-27）。 |
| C10 | ContextOS（Sakshyam Pokhrel） | 2026-08-16 | https://pokhrel.tech/projects/context-os/ | `.context/` 目录协议；INDEX.md 是**路由表**（说明有哪些上下文文件、什么时候读），STATUS.md 是**心跳**（目标、已完成、进行中、阻塞、下一个确切动作、诚实的验证结果（单测/e2e/构建）、git 状态）。另见其组织上下文技能：https://github.com/wangjialiang678/org-context/blob/main/SKILL.md （"INDEX.md 是路由表，不是文件清单"、权威性路由表）。 |
| C11 | 记忆（Cortex） | 2026 | https://fangxm233.github.io/cortex-agent/zh/memory/ | STATUS.md 是**覆盖式**状态寄存器，**硬上限 80 行 / 6KB**，单条 bullet 不超过 2 行；必需章节＝当前局面、在飞与新变量、阻塞与待决、下一步；**更新快照而不是追加会话流水账**，不随项目时长增长。 |
| C12 | Spec-Driven Context Resets for Coding Agents（Huecki） | 2026-05-23 | https://huecki.com/en/blog/spec-driven-context-resets-for-coding-agents/ | 五步＝新上下文写需求 → 新上下文写分析与设计（模块、接口、风险、验证计划）→ 新上下文拆任务文件 → 新上下文实现且只实现一个任务文件 → 把经验或阻塞写回。 |
| C13 | Spec-Driven Development with AI Agents: Constitutions, Checkpoints, and Handoffs（Hännody） | 2026-08-01 | https://hannody.github.io/posts/agents/spec-driven-development-with-ai-agents/ | constitution + frozen plan + review-sized checkpoints + handoff docs，让新会话有据可依；"fresh session 缺历史会**自信地发明不存在的 API**"。 |
| C14 | Pattern: Session handoff（PMackay SDLC Wiki） | 2026-10-24 | https://pmackay.github.io/sdlc-wiki/pattern/pattern-session-handoff | 把决策、当前状态、下一步压缩成持久形式供新会话恢复；统计跨会话与跨 agent 边界的上下文损失；引用 Matt Pocock mp-handoff、GSD 的 STATE.md/CONTEXT.md 与 pause-work/resume-work、gstack-context-save。 |
| C15 | ADR vs Task Spec：工程文档怎么分工（wiloon） | 2026-06-28 | https://wiloon.com/adr-vs-task-spec/ | ADR 朝后、记录为什么这么定、拍板后不可变（200–500 字）；task spec 朝前、记录做什么与怎样算完、随实施更新后归档。 |
| C16 | CLAUDE.md vs AGENTS.md: One Memory for Every Coding Agent（roanvanderduim） | 2026-10-20 | https://roanvanderduim.nl/blog/claude-md-vs-agents-md-shared-memory-for-coding-agents | 各工具读哪个文件的对照（Claude Code 无 CLAUDE.md 时才读 AGENTS.md；Cursor 读 .cursor/rules + AGENTS.md；Codex 读 AGENTS.md；AGENTS.md 由 Agentic AI Foundation / Linux Foundation 托管）；建议一份 AGENTS.md + 薄 CLAUDE.md（首行 `@AGENTS.md`）；别把目录树、依赖清单、架构概览写进文件；Anthropic 建议单文件少于 200 行；"指令"与"记忆"分两层，各工具的记忆各在 silo 里。 |
| C17 | Writing AI agent instructions: system prompts, AGENTS.md and CLAUDE.md files（Info Agent IA，François Chollet 编） | 2026-10-24 | https://info-agent-ia.com/en/guides/ai-agent-instructions/ | 区分"永远遵守 / 现在完成 / 需要查阅"三类信息并给不同生命周期；一条有用的规则＝**情境 → 动作 → 证据**；模糊指令改写对照表；例外要写清；"模型答得像不等于文件被加载了"；测试加载与行为的方法。 |
| C18 | 如何为新对话编写交接提示词（MemoryLake） | 2026-10-26 | https://www.memorylake.ai/zh/blogs/write-a-handoff-prompt | 交接提示词＝目标 / 现状 / 决策及原因 / 后续计划；初稿要人核三件事（当前状态、决策原因、下一步计划），最终版存在自己控制的地方；新会话第一条消息只附交接列出的材料，并要求先复述再动手。 |
| C19 | How to Hand a Task to Another Coding Agent（Prodogon） | 2026-10-24 | https://prodogon.com/blog/software-engineering/how-to-hand-off-a-task-to-another-agent/ | 交接＝写入的状态文件（改了什么、定了什么、还开着什么、继续的确切命令）；干净工作树 + 书面决策清单是边界；决策要写成约束——"保持 refresh-token 路径不变"可执行，"基本完成了"不可执行。 |
| C20 | How Teams Persist Claude Code Context Across Sessions（getunblocked） | 2026-11-04 | https://getunblocked.com/answers/persist-claude-code-context-across-sessions/ | 三层＝`claude --continue/--resume` 找回自己的任务、仓库文件（spec / plan / handoff note / CLAUDE.md）、用 MCP 把历史放在代码后面供查询。 |
| C21 | Agent Memory 系统设计：从核心链路到主流开源实现（Wutong Yu） | 2026-11-01 | https://www.wutongyu.site/blogs/agent-memory/ | 写入 / 存储 / 召回 / 注入四链路；原子短事实库 vs 结构化文件与目录树两种流派的代价对照；权威正文与派生索引分离；分层异步提炼与可靠提交；混合检索与渐进式披露；横向对比 Claude Code、Letta Code、Mem0、memsearch、memU、OpenViking、ai-memory、mimocode。 |
| C22 | 当前状态、证据与跨会话交接（MS.Microservice） | 2026 | https://marsonshine.github.io/MS.Microservice/docs/worktree-handoff.html | 唯一事实来源表（问题 → 先看哪个文件）；docs/status.md 只链接最近相关结果，**不追加会话流水账**；Status / Task / Next 字段，空闲时 Status: idle、Task: none。 |
| C23 | AGENTS.md / CLAUDE.md 的日常用法（foxpit） | 2026-10-21 | https://foxpit.dev/guides/agents-md-for-claude-code-and-codex.html | 写规则和决策，不写日记；下一位 agent 开工前先读共享 agent log（日期、agent 名、改动列表）。 |
| C24 | AGENTS.md 与 CLAUDE.md：单一事实源（kitquarry） | 2026-10-16 | https://kitquarry.com/articles/agents-md-vs-claude-md-single-source-of-truth | 决策记录格式示例（含 rejected 方案）。 |
| C25 | CLAUDE.md and AGENTS.md: What Agents Should Remember（speakcode） | 2026-08-10 | https://www.speakcode.ai/blog/claude-md-agents-md | 两种文件的定位差别。 |
| C26 | CLAUDE.md and AGENTS.md: What I Use Across 42 Projects（quantslant） | 2026-11-06 | https://quantslant.com/claude-md-agents-md-project-instructions/ | 42 个文件，最长 402 行（Anthropic 建议的两倍）；共享 agent log 惯例。 |
| C27 | SDD 工作流中的 PRD 结构（opencode-prime） | 2026 | https://opencode-prime.dev/zh/workflows/sdd | PRD 字段：问题背景、用户画像、用户故事（US-xx）、功能需求（FR-xx）、非功能需求（NFR）、排除范围（Out of Scope）、验收标准。 |
| C28 | 活规范与派生工件（spec-kit 中文文档） | 2026 | https://spec-kit.atomgit.com/how-to/persisting-specs.html | spec.md 作为契约持续维护，plan.md 与 tasks.md 视为可丢弃的派生内容；主要风险是派生工件被丢弃而重要信息没留在别处。 |

## 过滤与保留说明

- **按软广处理、只当做法示例的来源**：OctaMem、tiramemsu、mnemos-continuity、NestDaddy、neuraltrust、papez、brainos、Sentra、Maxinem、Oracle Agent Memory 产品页、AWS 产品页。检索阶段命中过，正文不用作结论证据。
- **窗口外的背景材料**（可在行文中一句带过，不列参考链接）：Chroma《Context Rot》（2025-06）、Anthropic《Effective Context Engineering》（2025-09，站内旧文已引）。
- **尚未核到直链、成文前需补的线索**：yesmiracle.net 的记忆四层、coosso.com 记忆架构科普、mdflow.cz 的 Spec Kit 使用规模、specroot.io、medium 的 BMAD/Spec Kit/OpenSpec 对比、dev.to 的产品上下文三层、阿里云 AgentScope 2.0 + ReMe、jballard.io 的上下文预算表（A21）、gsantana.dev 的 60 轮模拟、Aerospike 记忆选型（A22）、cognee.ai/mcp-memory。
- **已核到直链并并入 `tools.md` 的厂商方案**：OpenAI 记忆 Dreaming V3（2026-06-04）、OpenAI Agents API（2026-09-10）、Microsoft Foundry agent memory（2026-06-03）、Microsoft Copilot Studio persistent agents（2026-10-15）、GitHub Copilot Memory 与 Copilot Dreaming 官方文档、MongoDB × Google ADK durable memory（2026-11-04）、阿里云百炼记忆库（2026-10-19）与跨会话记忆对账（2026-09-04）、腾讯 TencentDB Agent Memory（2026-08-20）与 Hy Memory 2.0（2026-10-16）、火山引擎 AgentKit Memory 与火山方舟上下文压缩 / 上下文编辑、Google Vertex AI Memory Bank 文档。
- **GitHub 取数口径**：star 数取仓库页当日快照，最后提交时间取 `https://github.com/<repo>/commits.atom` 首条 `<updated>`；GitHub API 在采集环境不可达。`tools.md` 里每个数字都标了取数日期 2026-11-26。
- **工具类来源的取证红线**：开源项目自评的召回率与 token 节省率一律不引（T2 mem0、T7 supermemory、T14 MemOS、T19 Hy-Memory、V11 阿里云、V14 腾讯）；自家 benchmark（xerj 的 85 条记忆 / 75 个问题集合）只当反例用。
