# 提纲：新开一个会话，需求要写成什么样才接得上

> 素材依据见同目录 `sources.md`（A+ 级＝论文；A 级＝厂商官方工程博客、研究页与官方仓库，可直读；B 级＝第三方拆解与媒体访谈；C 级＝个人博客与团队实践，只作做法线索）。可参考的开源项目与大厂方案清单见同目录 `tools.md`（编号 T / V）。
> 素材采集窗口：**2026-05-26 ~ 2026-11-26**。窗口外的 Chroma Context Rot、Anthropic《Effective Context Engineering》只作背景，不进正文引用。
> 与站内已有文章的分工：站内《代码快了 4 倍，团队只快了 10%》（2026-11-25）讲**单次会话内**怎么喂上下文、怎么算完成、长任务状态放哪；本篇讲**跨会话**——换一次会话、换一个人、换一个工具之后，需求与交接物怎么写才能被接住。《前端岗位的消失论》（2026-11-17）讲岗位结构，本篇第 9 节只讲人的活怎么变，不重复岗位分析。
> 目标读者：写需求、做方案，同时要用 agent 干活的工程师，以及带小团队的技术负责人。
> 预估篇幅：正文 10000–13000 字 + 附录（新增第十节选型指南约 900 字）。

---

## 0. 选题与主张

- **标题候选**
  1. 新开一个会话，需求要写成什么样才接得上（推荐）
  2. 交接包：让下一个会话 30 秒内接住上一个会话
  3. 需求文档的第二位读者，是下一个会话里的那个 agent
- **一句话主张**：需求文档有两位读者，当前会话里的执行者，和下一次会话的接手者。两位读者要的东西不同：前者要任务与边界，后者要**当前状态、硬约束、证据**。把这三样从对话里搬进文件，并给每条结论标上出处与有效期，新会话才接得上；接不上的原因几乎总落在这三样的缺失上，与提示词措辞关系不大。
- **不做的伪对立**（写的时候要躲开）
  - 不写"提示词工程 vs 文档工程"两条路线；本文说文档里要有什么，提示词只负责开场三步。
  - 不写"长会话 vs 新会话"的对立；两种都有成本，第 6 节单独给换会话的判据。
  - 不写"记忆会取代文档"这类结论；第 8 节讨论的反而是记忆的过期与投毒。
  - 不做"AI 让文档过时了"这类判断。
- **贯穿全文的证据锚点**：三组彼此独立的来源指向同一个答案——①长会话与压缩最先丢掉的是状态、约束和"怎么做"类信息（P1、P2、P3、P4）；②多个团队在实践中收敛到同一套交接字段与状态分级（C1、C3、C4、C10、C11）；③把内容全塞进上下文文件有可测量的负收益，厂商自己的研究也这么讲（P5、A1、A5）。

---

## 1. 开篇：一次"接不上"的现场（约 700 字）

- **论点**：会话切换时丢掉的从来不是"话题"，是三类具体的东西——当前状态、硬约束、证据。丢掉的机制有三种：窗口压缩时被摘要掉、上下文被后来的内容挤掉、人在新会话里根本没问起。
- **素材**
  - P1：任务成功率服从几何衰减；**agentic 任务在 16 步内从近完美跌到近零**（10,664 条轨迹）。退化由**步数**驱动而非上下文长度——收窄上下文窗口反而让退化更陡（logit slope −0.69 vs −0.44，p=3e-6）。
  - P4：14 个 summarizer 下稳定损伤 5–64%；**LLM 摘要只保留 16.0% 的复现细节**，机械抽取 79.1%；生产链首次边界保留 15.7%。
  - P3：ProgramBench 首次压缩摘要**平均已丢约 1/3 反作弊规则**，随压缩次数单调上升；真实会话中"怎么做/不要做什么"类指令被丢弃频率约为"做什么"规格的 **6 倍**。
  - P2：一次压缩后违规率从 0% 升到 30%（最高 59%）；约束存活时违规 0%，被丢时 38%。
  - C7（团队自测，口径要写明）：同一任务里规范违反率在 20 条消息时约 8%，150 条消息后超过 35%。
- **表 1｜会话切换时实际丢掉什么**（4 列 × 5 行）
  - 列：信息类型 / 丢失机制 / 典型后果 / 有据可查的替代
  - 行：当前状态与进度、硬约束与禁止事项、已验证事实与证据、已否决的方案、文件与版本位置
- **落点句**：交接发生在文件系统里，不发生在对话里。

> 写法提示：用具体场景开场——"改一个导出接口的需求，做到一半换了会话"。不铺垫"AI 时代如何如何"。所有数字标口径（P1 是论文，C7 是团队自测）。

---

## 2. 第一节｜需求文档有两位读者（约 900 字）

- **论点**：同一份文档被当"契约"和"交接单"用，两种用途需要的字段不同。混着写，两边都不合格：契约那边嫌啰嗦，交接那边找不到要用的东西。
- **素材**
  - C9：plan 是一次性任务产物，被消费完就作废；spec 是**被后续工作持续修改的持久模型**，后续工作要回头改它。
  - P7：Harness 2 的持久共享知识库有三条性质——存摘要与决策而非原始转录、渐进式按需检索、agent 中立与工具中立；每次会话开始读、结束写。
  - C15：ADR 与 task spec 分工——ADR 朝后、记录为什么这么定、拍板后不可变；task spec 朝前、随实施更新、归档；二者分别回答"为什么这么做 / 做什么 / 怎样算完"。
  - C4：五类产物分工——task packet（执行前：结果、范围、验收、验证计划）/ stable checkpoint（执行中：确切的代码与文件状态）/ handoff（会话边界：实际状态、证据、风险、下一步）/ decision record（决策被接受时的理由）/ repository instructions（工作流规则变化时）。
  - C21：两种记忆流派（原子短事实库 vs 结构化文件与目录树）的代价对照——原子事实拆碎后丢长篇逻辑；结构化文件变大后不能全量塞进上下文，必须配目录索引与按需读取。权威正文与派生索引要分开。
  - A16：MCP memory server 的做法是实体/关系/观察写入单个 JSONL，工具面是 create_entities / create_relations / add_observations / search_nodes / open_nodes / read_graph；其检索是**字面小写匹配，没有嵌入与排序**。
- **表 2｜五类文档各回答哪个问题**（5 列 × 5 行）
  - 列：文档类型 / 回答的问题 / 谁写 / 什么时候更新 / 下一棒要不要读
  - 行：需求/规格（做什么、怎样算完）、决策记录（为什么这么定）、交接件（现在到哪了）、仓库指令（长期有效的规矩）、状态快照（当下局面）
- **落点句**：需求可以写得短，交接物不能写得含糊。
- **补充一句**：A16 那套实现提醒一件事——记忆文件一旦落到"只有字面匹配"的检索上，字段名写错的代价立刻被放大；所以字段名要稳定。

> 写法提示：不要写"spec-driven development 方法论综述"。这一节只回答一个问题：读者有两个，所以字段要分家。

---

## 3. 第二节｜状态分级：把"模型说做好了"挡在门外（约 1000 字）

- **论点**：交接失败的主要形式是状态失真——上一棒把"跑过一遍"写成"完成"，下一棒要么重复劳动，要么在错误的前提上继续。状态必须分级，每一级绑定证据要求。
- **素材**
  - C1：状态五分级＝**已完成（有文件、命令输出或人工检查证据）/ 待验证 / 待处理 / 推测 / 阻塞**；交接包九项字段（最终目标与范围、当前阶段与已完成结果、已确认事实及来源、关键决策及理由、待核实内容与已否决方案、未完成任务与依赖、文件资料与验证索引、禁止事项与授权边界、下一步动作与验收标准）；交接包是派生文档，与一手材料冲突以一手为准。
  - C3：进度要分三档——已实现且已跑测试 / 只有草稿未运行 / 尚未完成；测试记录要写**命令 + 结果 + 条件 + 输出位置**（示例 `node --test tests/order/export_job.test.js`、`artifacts/handoff/export_job.unit.txt`）；未跟踪文件单独列出；外部副作用（本地已创建样例任务 demo-export-17）恢复时先查状态，不重放创建请求。
  - C4：交接模板字段——Outcome / Stable checkpoint（branch、commit、base、worktree）/ Scope（写范围、只读依赖、明确未动）/ Changed contracts / Decisions and assumptions / Evidence（命令—PASS—结果）/ Not run / Residual risks / Next action（一个动作 + 预期产出 + 放行门槛）/ Recovery（失败时最后已知良好检查点、可丢弃什么、保留什么证据）。
  - C10：ContextOS 的 STATUS.md 是心跳文件——目标、已完成、进行中、阻塞、下一个确切动作、诚实的验证结果（单测/e2e/构建）、git 状态；INDEX.md 是路由表，说明有哪些上下文文件、什么时候读。
  - C11：STATUS.md 是**覆盖式**状态寄存器，**硬上限 80 行 / 6KB**，单条 bullet 不超过 2 行；必需章节＝当前局面、在飞与新变量、阻塞与待决、下一步；**更新快照而不是追加会话流水账**。
- **表 3｜状态 × 判定条件 × 必须附的证据 × 下一棒该做什么**（4 列 × 5 行）
  - 行：已完成 / 待验证 / 待处理 / 推测 / 阻塞
- **落点句**：「已完成」是一个需要出示证据的词。
- **配例**：给两三组对照写法——"导出接口已实现（差一条断言没跑）" 与 "导出接口已完成：`node --test tests/order/export_job.test.js` 22 passing，输出在 artifacts/handoff/export_job.unit.txt，运行环境 Node 22"。

> 写法提示：这一节最容易写成模板堆砌。控制在一张表 + 三组对照示例，模板细节放进附录或链接到 C1。

---

## 4. 第三节｜硬约束会被压缩掉，得单独钉住（约 1000 字）

- **论点**：需求里最贵的那几句话——不要做什么、边界在哪、什么不能改——恰好是摘要和压缩最先丢的部分。把它留在会话窗口里，等于交给运气。
- **素材**
  - P2（1323 episodes、7 个模型）：控制组违规 0%，一次压缩后 pooled 违规 **30%**；DeepSeek-V4 压缩后 59%，**超过"完全没给政策"的 37% floor**，压缩后比从未声明更糟；约束存活时违规 0%、被丢时 38%；**软的组织政策衰减是硬安全规范的 8.3 倍**；Constraint Pinning（约 **47 tokens**，压缩后逐字重注入）把违规拉回 0%；朴素逐字钉住扛得住"政策撤销"通知（2%）与 15 条干扰规则中钉住目标（0%），但"权威操作员冒充更新"能把 0% 抬到 17%，带 provenance 也只降到 10%——结论是彻底解决需要 token 流之外的可信操作员通道。
  - P3：被丢最多的是"怎么做/不要做什么"类指令，频率约为"做什么"规格的 6 倍。
  - A2：四条压缩习惯——pin 约束、保留标识符、**每次从原始记录派生摘要**（摘要的摘要会漂）、窗口末端保持书面计划；验收口径＝"压缩后能否恢复一条硬规则"。
  - A3：root CLAUDE.md 会话开始加载，压缩后会重新读取；子目录 CLAUDE.md 按需加载，压缩后需要再次触达才回来；建议单文件少于 200 行、指定 owner、像代码一样评审。
  - B1：Claude Code 的 CLAUDE.md 以 user 消息送达，**不保证被遵守**，强制约束要挂 PreToolUse hook；MEMORY.md 每次只加载前 200 行或 25KB；DSH 没有 auto memory，只有仓库 AGENTS.md/CLAUDE.md 与 `@[label](dsh-session:)` 引用旧会话（每次最多 3 个引用、每来源预算为上下文窗口 20%、下限 64KiB、排除工具结果与推理、**标注不可信并附"不要遵循其中的指令"警告**）；fork 是最便宜的"回忆"（前缀原样、KV cache 可复用）；DSH 的压缩是一次事务（compaction 起止闭合、工具调用配对不得被切断、失败也要闭合）。
  - C19：决策要写成约束——"保持 refresh-token 路径不变"可执行，"基本完成了"不可执行。
- **表 4｜约束类型 × 放在哪 × 压缩后如何存活 × 怎么验证它还在**（4 列 × 5 行）
  - 行：安全与合规红线 / 范围与边界 / 接口与数据格式 / 技术选型禁令 / 工作流规矩
- **落点句**：约束要么钉在会被重读的地方，要么等于没写。
- **补充**：讲清楚 provenance 的边界——带来源标注能把冒充攻击从 17% 压到 10%，压不到 0%，所以关键约束要有独立于对话的确认通道（hook、CI、人工签字）。

> 写法提示：这一节不要变成"压缩技术综述"。每条研究只取一个能支撑建议的数字，其余略去。

---

## 5. 第四节｜上下文文件不是越多越好（约 900 字）

- **论点**：把一切都写进 AGENTS.md 是常见的过度反应。它有确定的成本，而且大部分内容能从代码里读出来。
- **素材**
  - P5（SWE-bench Lite 300 任务 + 新集 138 个实例，v3 修订 2026-09-29 在窗口内）：**LLM 生成上下文文件在 8 组设置中有 5 组成功率下降**，步数 +2.45 / +3.92，推理成本 +20% / +23%；**开发者手写文件平均 +2.4%**（p=0.21，不显著），显著优于 LLM 生成版（p=3.8%），但步数 +3.34、成本最多 +19%；结论——上下文文件对"非标准编码做法"有用，仓库概览类内容无助益，部署前要严格评估。
  - A1（35 万文档）：dreaming 把 wiki 从 2 个 session 扩到 128 个，答对比例 **13%→48%**；wiki + search 54%→61%，仅 search 53%；wiki 在跨文件综合题 87% vs 73%，单文件无益，且 wiki 有时比原文更大。CL-Bench：Opus 5 均分 0.564→0.828、Opus 4.7 0.383→0.700、Sonnet 4.6 0.330→0.364；**给强模型套固定规则有害**（Opus 5 增益 −0.234），改成"先读记忆 → 提假设 → 再验证"让 Sonnet 4.6 0.364→0.641。Pokémon：Sonnet 3.7 写 225 个文件夹 / 413 个文件只拿到 1 枚徽章，Fable 5 只写少量文件拿到 4 枚。auto memory 每次只加载 MEMORY.md 前 200 行或 25KB，**晋升到常驻要人工审批**，长指令文件降低遵从度。官方口径：这是他们自己的评测，无独立复现。
  - A5：write_and_execute 工具让脚本注入的上下文 token 减少约 **95%**；按需加载 skills 让 system prompt 缩小约 **97%**；技能目录启动只常驻约 500 token（名字 + 简短描述）。
  - C16：各工具读哪些文件的对照（Claude Code 无 CLAUDE.md 时才读 AGENTS.md；Cursor 读 .cursor/rules + AGENTS.md；Codex 读 AGENTS.md；AGENTS.md 由 Agentic AI Foundation 托管）；建议一份 AGENTS.md + 薄 CLAUDE.md（首行 `@AGENTS.md`）；别把目录树、依赖清单、架构概览写进去；Anthropic 建议单文件少于 200 行；工具各自的记忆各在一个 silo 里。
  - C17：把信息分三类给不同生命周期——永远遵守 / 现在完成 / 需要查阅；一条有用的规则是**情境 → 动作 → 证据**；"模型答得像不等于文件被加载了"。
  - B5：上下文文件是每次运行都要付租金的采购决策。
- **表 5｜写进上下文文件 / 别写进上下文文件**（2 列 × 各 6 行，每行一句理由）
  - 写：非标准做法与禁令、接口契约与命名约定、验收命令、决策与理由、协作规矩、环境坑
  - 别写：目录树与依赖清单、能从代码直接读出的行为、临时状态、随时可查的余额与配额、大段历史转录、别人的观点与传闻
- **落点句**：上下文文件是常驻成本，能从代码里读出来的就别写进去。
- **补充一句**：A4 的三过滤测试（保质期 / 真相源 / 行为改变）可以当成"要不要写进长期记忆"的判据表，配合这一节用。

> 写法提示：表 5 是本节主体，叙述只留三成。P5 的 p 值和 A1 的徽章数各留一处即可，重复引用会把文章变成数据堆。

---

## 6. 第五节｜新会话的开工三步（约 900 字）

- **论点**：交接物决定上限，开场提示词决定下限。开场三步能把"它到底读懂了没有"从你的猜测变成它的自证。
- **素材**
  - C12：规格驱动的五次上下文重置——新上下文写需求 → 新上下文写分析与设计（模块、接口、风险、验证计划）→ 新上下文拆任务文件 → 新上下文只实现一个任务文件 → 把经验或阻塞写回去。
  - C5：双文件系统——AGENTS.md/CLAUDE.md 放永久规则，HANDOVER.md 放"现在进行到哪"、每条交接覆盖上一条；开场提示词＝"先别动手，依次读 AGENTS.md、MEMORY.md、HANDOVER.md，然后告诉我项目目标、当前进度、下一步第一个动作"。
  - C8：一事一窗；目标、范围、完成标准任一变化就新开；新窗口只带 5–10 行（已改过与已确认的结论、还没做完的、明确不要碰的、试过无效的方向，各一行）；第一句是"这是上一窗口的交接，按它继续，不要发明交接里没有的约束"，再给当前任务、范围、完成标准。
  - C2：首轮提示词五步——列实际读到的材料与版本、复述目标与决定与约束、区分事实假设缺失证据拟议改动、标出不可访问与冲突来源、说明下一动作并等确认；"保存文件 ≠ 它已使用文件"。
  - C7：换窗口三件事——重申任务级约束（AGENTS.md 只装项目级规范）、要求先复述再动手（"我理解当前状态是 X，第一步是 Y，涉及 A/B/C，约束是 Z"）、只带 5–10 行交接。
  - C13：fresh session 缺历史会**自信地发明不存在的 API**。
  - P12：retention 与 currency 已饱和到 0.93–0.98，"recall 基本解决"；没解决的是 **resolution**——指代哪个实体、哪个时间状态才是当前、该不该回答。实体消歧 0.800（基线 ≤0.40），弃答 F1 0.924（基线 ≤0.802），宏观正确率 0.861 vs 0.806。
- **表 6｜新会话第一句话的三种场景**（3 列 × 3 行）
  - 列：场景 / 第一句话模板 / 新会话必须先交回什么
  - 行：继续同一任务 / 换任务续做同一项目 / 从零开始一个新需求
- **落点句**：让新会话先复述，是把"读没读懂"从猜测变成自证。
- **模板要求**：控制在 15 行以内，可以直接复制；模板里的占位符用项目真实字段名。

> 写法提示：三步写成动作，不写成建议。P12 用来解释"为什么复述里要它区分事实与假设"，别展开讲 benchmark。

---

## 7. 第六节｜写给下一棒的需求：一页字段清单（约 1200 字，正文核心交付物）

- **论点**：需求文档补上这几组字段，跨会话续做才不靠运气。这一节是全文的交付物，其余各节都为它提供依据。
- **素材**
  - C1：九项字段（目标与范围、当前阶段与已完成结果、已确认事实及来源、关键决策及理由、待核实内容与已否决方案、未完成任务与依赖、文件资料与验证索引、禁止事项与授权边界、下一步动作与验收标准）。
  - C4：Evidence（命令—PASS—结果）、Not run、Residual risks、Next action（一个动作 + 预期产出 + 放行门槛）、Recovery（最后已知良好检查点、可丢弃什么、保留什么证据）。
  - C10 + C11：状态快照（目标 / 已完成 / 进行中 / 阻塞 / 下一步确切动作 / 诚实的验证结果 / git 状态）与覆盖式寄存器（80 行、6KB 硬上限，不追加流水账）。
  - P6（Apple）：选择性持久记忆只留四类——**任务规格、数据 schema、工具配置、输出约束**，会话推理痕迹全部丢掉。复制实验：无记忆 0/12（3.8K tokens）、选择性记忆 12/12（3.9K）、全历史 8/12（7.7K）；24 项企业任务 23/24 vs 19/24、17/24（样本下不显著）。摘要式数据表示比原始注入省 97–431× tokens。
  - A4：值得记的只有两类——用户稳定信息（时区、语言、偏好时段、长期意向）与任务执行经验（哪条调用链成功、在哪步失败、后来怎么修正）；共享 actor 模式下写共享库 fail-closed 匿名化、读个人库 fail-open；episodic 用"任务受挫"触发而不是"上次/之前"这类关键词，query 写成意图式描述。
  - C18：交接提示词＝目标 / 现状 / 决策及原因 / 后续计划；初稿要人核三件事——当前状态、决策原因、下一步计划；最终版存在自己控制的地方。
- **表 7｜字段清单**（5 列 × 12 行）
  - 列：字段 / 一句话定义 / 谁写 / 什么时候更新 / 缺失会怎样
  - 行：目标与范围、成功标准、明确不做的事、硬约束与禁止事项、当前阶段、已确认事实（带来源与版本）、已否决方案及理由、待核实内容、未完成项与依赖、证据索引（命令—结果—输出位置）、外部副作用状态、下一步一个动作、过期条件与 owner
- **落点句**：每一条写下来的事实，都应该能回答"谁说的、什么时候说的、还成立吗"。
- **配套清单**：紧跟一张"不写进交接物"清单——凭据与密钥、大段历史转录、能实时查到的状态（余额、配额、时间）、没有证据的结论、别人的观点。

> 写法提示：表 7 可以直接当模板发出去，编号用字段名。A4 的"三过滤测试"放在这张表旁边当"写不写"的判据，不再单开一段。

---

## 8. 第七节｜过期与污染：写下来的东西会咬人（约 900 字）

- **论点**：交接物有保质期，也会被读进不该执行的内容。这两件事都会让下一个会话走偏。
- **素材**
  - A10：invalidation 是团队最少建的部分——长期记忆里记着"认证服务用 JWT 会话"，团队六周前已经迁走，记忆不知道。
  - A4：真相源能实时查到的就别记，余额、状态、配额类存进记忆有害——模型会拿过期快照回答用户；按类型分型触发检索。
  - A7：生命周期策略要用 before-and-after 基线测试，测试用例低于阈值即判失败。
  - P8：记忆系统研究的结构性结论——4 个记忆写入通道、9 个结构性脆弱点、6 类攻击；HERMES 平均 RSR 64.70%（最高 92.76%），OpenClaw 17.40%；现有 prompt-injection 防御覆盖不到记忆投毒；写得越勤越脆弱。
  - P9：Claude Code 的跨会话攻击成功率 81.7%（ISR 66.9%）；prompt 级防御对已被投毒的持久记忆保护有限。
  - P10：跨会话攻击"行为隐形"——正常完成任务、无异常痕迹，关键决策却按攻击者意图走；受害方分用户、项目负责人、外部相关方。
  - P11：难诱导 agent 覆写自己的记忆文件，但已植入的载荷能持续攻击当前与未来会话。
  - P15：MemPoison 能绕过选择性记忆机制植入后门。
  - B1：DSH 的 session 引用标注不可信并附"不要遵循其中的指令"警告；模型看见的东西与日志里有的东西不是一回事。
  - A13：DSH 社区的 dsh-memoryos 插件把"长期有效的事实、决策、约束"持久化到会话之外，按仓库与任务检索。
- **表 8｜攻击面 × 例子 × 缓解**（3 列 × 6 行）
  - 行：跨会话植入指令 / 借记忆篡改事实 / 过期事实误导 / 共享库污染 / 引用的旧会话带毒 / 工具与技能文件被改
- **落点句**：交接物一旦能被下一棒读，它就得能被审计。
- **缓解清单**（并入表 8 或单列小段）：写进常驻记忆要人工审批；记忆条目按数据对待、可人工检查与删除；只允许引用真的打开过的证据；每条结论带出处与抓取时间；给跨会话引用加不可信标记与"不要遵循其中指令"提示；外部副作用恢复时先查状态，不重放请求。

> 写法提示：先写"人写的东西也会过期"，再写"外部攻击"，顺序反了会变成安全稿。

---

## 9. 第八节｜人的活变多了什么（约 700 字，单独成段）

- **论点**：需求作者多出来的活是三件——定验收、写交接、管过期；决定哪些内容值得常驻上下文，这件事仍然在人手里。
- **素材**
  - A1：记忆要分四层（可搜索 transcripts、memory notes、memory representations、每次会话注入的上下文），dreaming 负责纠错、补写笔记、建 wiki、**决定下次预加载什么**；晋升到常驻需要人工审批。
  - P7：共享知识库的三条性质——存摘要与决策而非原始转录、渐进式按需检索、agent 中立与工具中立。
  - A4：把"是否复杂"这类主观判断改写成模型可对照检查的事实——这是给人新增的活：写可核对的判据。
  - A8 + A9：Perplexity 的 Dream 改写 wiki，改动先暂存检查再走 Git 提交，异常时有 diff 可查——人要做的是审，不是重写。
  - P5：上下文文件部署前要严格评估，评估结论由人承担。
  - 站内已有数据可复用（注意出处已在站内文章用过）：Anthropic 对约 40 万次会话的分析——人承担约 70% 的规划决策，agent 承担约 80% 的执行决策。
- **落点句**：写需求的人从出题的人，变成维护上下文的人。
- **三条可执行建议**（各一句动作）：①每次需求定稿时，附一行"下一棒从这里接手"的交接摘要；②给需求里的每条约束标它的验证方式；③每季度过一遍长期上下文清单，删掉已经失效的条目。

> 写法提示：不重复站内《前端岗位的消失论》的岗位结构分析，不做"取代"结论。第 8 节只留一句"哪些环节从人手里变成了人手里的另一件事"。

---

## 10. 第九节｜验收：怎么证明这份交接物真的接得上（约 800 字）

- **论点**：交接物好不好，要用可复现的口径测。"它好像懂了"不能当验收。
- **素材**
  - A2：四个可记录的指标——useful-token density、provenance coverage、精确约束恢复率、rehydration 成功率；成本对比要固定模型与任务。
  - C6：用一次**刻意让交接过期**的测试检验它是否可靠。
  - A8：验收做法——关掉对话，开新请求，不重放旧消息也不传 previous_response_id，看它是否还要你提醒。
  - A7：生命周期策略用 before-and-after 基线测试，低于阈值即失败。
  - P14：只有 7.8% 的会话触发压缩，却占了 44.2% 的 token——说明压缩路径是少数关键路径，要单独测。
  - P3：当前基准对压缩友好（目标固定、进度在磁盘上），唯独"别处不存在的约束"无法恢复——所以验收要覆盖这一类。
- **表 9｜验收指标**（4 列 × 6 行）
  - 列：指标 / 定义 / 怎么测 / 通过标准
  - 行：精确约束恢复率 / 压缩或换会话后关键约束还在不在 / 触发压缩后问它三条硬约束 / 全部逐字答回才算过
  - 行：状态复述准确率 / 新会话复述的状态与交接件是否一致 / 比对新会话首轮复述与 STATUS.md / 不一致条目为零
  - 行：证据可查率 / 交接件里的"已完成"能出示证据的比例 / 抽查每个"已完成"项的命令与输出位置 / 抽查项全部可执行
  - 行：过期条目残留率 / 交接物里已经失效但仍在的条目占比 / 定期跑一次基线对照 / 超过阈值先做 invalidation
  - 行：续接 token 成本 / 新会话从读到能动手的 token 花费 / 记录输入与输出 token / 固定模型与任务后横向比
  - 行：禁止事项遵守率 / 越界动作占比 / 统计越界工具调用 / 逐条归因
- **落点句**：验收口径要能在下一次会话开始之前就写下来。
- **配套**：给一个 15 分钟的最小验收流程——开新会话、只给交接件、让它复述、抽查一条证据、再看它第一步有没有越过禁止事项。

> 写法提示：指标要能被脚本执行，不放"感觉更聪明了"这类条目。P3 的结论提醒要写在"别只测基准任务"那条上。

---

## 11. 第十节｜现成的轮子：开源项目与大厂方案（约 900 字）

- **论点**：跨会话这件事已经有成熟工具与平台方案，问题从"怎么实现"变成"选哪一层"。选型时先问一个问题：这一层要解决的是事实存哪、怎么被找到，还是需求本身写成什么形态。
- **素材**（完整表格见 `tools.md`）
  - **记忆与上下文层**：T1 claude-mem（119,874 star，捕获会话动作后压缩再注入）、T2 mem0（69,495，ADD-only 抽取，只增不覆盖）、T5 OpenViking（42,772，目录自带摘要的 `viking://` 虚拟文件系统）、T11 graphiti（33,100，事实边带有效期窗口）、T14 MemOS（12,517，官方支持 DSH 插件）、T19 Hy-Memory（2,093，专用抽取模型）。
  - **规格与文档层**：T21 spec-kit（151,435）、T22 OpenSpec（75,760）、T23 BMAD-METHOD（55,751）、T24 MCP 官方 memory server（92,254，检索是字面小写匹配，无嵌入无排序）。
  - **agent 本体**：T27 claude-code（auto memory 每次加载前 200 行 / 25KB）、T28 codex（AGENTS.md 32KiB 上限，memories 默认关闭）、T35 openclaw（395,262，自带 .agents / worktree-profiles / custodian-skills 目录）。
  - **大厂方案**：V1 Anthropic 四层记忆与 dreaming、V3 OpenAI 记忆 Dreaming V3、V7 GitHub Copilot Memory（官方文档写明"提示 Copilot 存储记忆并不保证被存下，模型自己决定是否存"）、V11 阿里云百炼记忆库（软失效 + 变更日志 + 快照对比）、V13 腾讯 TencentDB Agent Memory（Memory Proxy 先出上下文计划再按预算裁剪）、V14 腾讯 Hy Memory 2.0（每题 token 1159→703）。
  - **基础设施口径**：火山方舟《配置上下文压缩》——阈值 192000 token，压缩只影响后续模型调用看到的上下文，不删除 Session 的 Event 记录。
- **表 10｜三层各解决什么**（4 列 × 3 行）
  - 列：层 / 解决什么 / 代表项目 / 选型时先问
  - 行：事实存哪、怎么被找到（记忆层）；需求写成什么形态（规格层）；会话在哪跑、状态往哪落（agent 本体）
- **落点句**：先决定哪一层归你管，剩下的交给现成方案。
- **坑点**（并入正文一小段）：自家 benchmark 不能当结论（xerj 公开评测对自己有利）；开源不等于能自托管（服务端能力常不开源）；AGPL 协议影响二次开发；字段名要定死，因为纯字面匹配的检索容不下一处拼写错误。

> 写法提示：这一节是选型指南，不是产品榜。按"三层各解决什么"组织，每个项目只留一句机制描述，不堆参数。厂商自报分数与 star 数要带口径。

---

## 附录 A：反模式自检

1. 需求里写了"不要动 X"，但交接件里没有这条——下一棒只能靠运气避开。
2. "已完成"没有附命令、结果与输出位置。
3. 交接件按时间追加，越写越长，没人愿意读完。
4. 把目录树、依赖清单、架构概览塞进 AGENTS.md。
5. 用 LLM 生成上下文文件直接上线，没有对照评测。
6. 关键约束只存在于对话里，压缩一次就没了。
7. 把"上次我们说过"当成召回触发词，而不是描述当前意图。
8. 外部副作用（已创建任务、已发邮件、已改配置）恢复时重放了一遍。
9. 事实过期了还留着，没有失效标记与复查机制。
10. 长期记忆能被随意改写，没有审批与回滚。
11. 把别人的观点、传闻写进需求，当成约束。
12. 换会话时只带"做了什么"，没带"为什么这么做"。

## 附录 B：素材分级与软广过滤

- **分级口径**：A+＝论文（可引数字）；A＝厂商官方工程博客、研究页与官方仓库（可引数字，但标注"官方博客披露 / 厂商自报"）；B＝第三方拆解与媒体访谈（引观点，数字尽量回溯原始出处）；C＝个人博客与团队实践（只引做法与字段设计，不引其自测数字）。
- **被过滤的软广来源**：OctaMem、tiramemsu、mnemos-continuity、NestDaddy、neuraltrust、papez、brainos、Sentra、Maxinem、Oracle Agent Memory 产品页、AWS 产品页——只在正文需要举例时当"做法示例"引用，不作为结论证据。
- **正文数字的取证要求**：厂商自报数据（A1 的 CL-Bench 与 35 万文档实验、A5 的 95% / 97%，以及第 11 节里 V1–V14 全部厂商方案的数据）必须带"官方博客披露"或"厂商自报"字样；P5 与 P2 的 p 值在正文保留一次即可，不重复。
- **工具类来源的额外要求**：开源项目只引机制与官方页面可核的 star 数、最后提交日；项目自评的召回率、token 节省率一律不引；自家 benchmark 的对比结果只作反例（说明为什么不能拿它当结论）。
- **窗口说明**：Chroma Context Rot（2025）、Anthropic《Effective Context Engineering》（2025）、MCP server-memory 的部分版本细节仅作背景，不进正文引用。

## 附录 C：待补线索（直链未核，成文前再核）

- `cognee.ai/mcp-memory`（MCP 解决管道问题、记忆服务器解决记忆问题）——只有产品页，谨慎。
- yesmiracle.net 四层记忆（工作/短期/长期/程序性）、coosso.com 架构科普、mdflow.cz 的 Spec Kit 使用规模、specroot.io、medium 的 BMAD/Spec Kit/OpenSpec 对比、dev.to 的产品上下文三层、阿里云 AgentScope 2.0 + ReMe、jballard.io 的上下文预算表、gsantana.dev 的 60 轮模拟、Aerospike 的记忆选型——都是 C 级线索，核到直链再决定是否引用。
- Spec Kit 的 star 数已核到官方仓库页当日快照（151,435，2026-11-26），正文直接用这个数并注明取数日期；zendot 的转述不再引用。
- `tools.md` 里的开源项目只写"机制 + star + 最后提交日"三项，不引项目自评的性能数字（T7 supermemory、T19 Hy-Memory、T14 MemOS 的 35.24% 等一律不引）。

---

## 参考链接

正文角标编号与 `sources.md` 表格编号一致，行末给出最终成稿的引用区写法。

| # | 来源 | 时间 | 链接 |
|---|---|---|---|
| 1 | Anthropic · The components of agent memory | 2026-11-06 | https://www.anthropic.com/research/components-of-agent-memory |
| 2 | arXiv · How Fast Do Agents Rot | 2026-08-31 | https://arxiv.org/abs/2609.01660 |
| 3 | arXiv · Governance Decay | 2026-06-21 | https://arxiv.org/abs/2606.22528 |
| 4 | arXiv · Benchmarks Are Surprisingly Compaction-Friendly | 2026-11-20 | https://arxiv.org/abs/2610.31778 |
| 5 | arXiv · Compact-Bench | 2026-10-22 | https://arxiv.org/abs/2610.31710 |
| 6 | arXiv · Evaluating AGENTS.md | 2026-09-29 修订 | https://arxiv.org/abs/2602.11988 |
| 7 | arXiv · Shared Selective Persistent Memory | 2026-07-10 | https://arxiv.org/abs/2607.09493 |
| 8 | arXiv · Spec-Driven Development for ASE | 2026-08-31 | https://arxiv.org/abs/2609.00252 |
| 9 | arXiv · 记忆投毒系统研究（MPBench） | 2026-06-18 | https://arxiv.org/abs/2606.04329 |
| 10 | arXiv · PMPA | 2026-09-12 | https://arxiv.org/abs/2609.13889 |
| 11 | arXiv · MemHarmBench | 2026-11-01 | https://arxiv.org/abs/2611.01700 |
| 12 | arXiv · Bad Memory | 2026-07-16 | https://arxiv.org/abs/2607.14611 |
| 13 | arXiv · DISCERN | 2026-11-11 | https://arxiv.org/abs/2611.15729 |
| 14 | Microsoft Research · CompactionBench | 2026-10-20 | https://www.microsoft.com/en-us/research/publication/benchmarking-long-horizon-agent-context-compaction-with-compactionbench/ |
| 15 | Oracle Developers · What is context engineering | 2026-09-28 | https://blogs.oracle.com/developers/what-is-context-engineering-the-four-operations-that-decide-whether-your-agent-survives-production |
| 16 | Claude · Steering Claude Code | 2026-06-18 | https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more |
| 17 | AWS 中国 · 当 Agent 的记忆变成垃圾场 | 2026-11-03 | https://aws.amazon.com/cn/blogs/china/agent-conversational-agent-agentcore-memory-using-practice/ |
| 18 | AWS ML · Four layers of context engineering | 2026-11-04 | https://aws.amazon.com/blogs/machine-learning/four-layers-of-context-engineering-for-production-ai-agents-how-deep-insight-applies-them-in-working-code/ |
| 19 | Perplexity 中文 · AI 智能体记忆 | 2026-11-02 | https://www.perplexity.ai/zh/hub/blog/ai-agent-memory |
| 20 | Perplexity 中文 · Brain：作为知识维基的智能体记忆 | 2026-08-19 | https://www.perplexity.ai/zh/hub/blog/brain-agentic-memory-as-a-knowledge-wiki |
| 21 | Sourcegraph · Context Engineering for AI Agents | 2026-09-15 | https://sourcegraph.com/blog/context-engineering |
| 22 | LangChain · Context Engineering with Deep Agents | 2026-10-14 | https://www.langchain.com/blog/context-engineering-deep-agents-remember |
| 23 | DeepSeek Harness · Discussion #1213 dsh-tmcra | 2026-08-14 | https://github.com/deepseek-ai/deepseek-harness/discussions/1213 |
| 24 | DeepSeek Harness · Discussion #2583 dsh-memoryos | 2026-08-17 | https://github.com/deepseek-ai/deepseek-harness/discussions/2583 |
| 25 | Jason Cai · 记忆是投影（DSH vs Claude Code） | 2026-11-11 | https://www.jasoncai.site/posts/memory-as-projection.html |
| 26 | MCP · server-memory 官方仓库 | 2026-11 | https://github.com/modelcontextprotocol/servers/tree/main/src/memory |
| 27 | 4SAPI · 用任务交接包在新会话中继续长任务 | 2026-08-03 | https://www.4sapi.org/blog/task-handoff-session-resume |
| 28 | PuppyOne · 如何把有用的 AI 上下文带到新对话 | 2026-10-12 | https://www.puppyone.ai/zh/blog/carry-useful-ai-context-new-conversation |
| 29 | 小林面试笔记 · 跨会话继续开发 | 2026-10-13 | https://www.xiaolinnote.com/ai/coding/session_handoff.html |
| 30 | CodeHarness · Coding-Agent Handoff Template | 2026-08-20 | https://codeharness.kuckit.dev/blog/coding-agent-handoff-template/ |
| 31 | TendCode · 别等上下文占满，主动交接 | 2026-09-04 | https://tendcode.com/subject/article/ai-agent-playbook-02-session-handoff/ |
| 32 | 技术栈 · Codex 长会话上下文管理 | 2026-09-20 | https://jishuzhan.net/article/2101640246165950465 |
| 33 | 国光量子 · 什么时候该新开窗口 | 2026-09-09 | https://ai-classroom.qubitlab.cc/articles/prompts/when-to-open-new-chat |
| 34 | James Sawle · The specification that outlives the task | 2026-08-11 | https://jamessawle.dev/writing/the-specification-that-outlives-the-task/ |
| 35 | Sakshyam Pokhrel · ContextOS | 2026-08-16 | https://pokhrel.tech/projects/context-os/ |
| 36 | Cortex · 记忆（STATUS.md 字段与硬上限） | 2026 | https://fangxm233.github.io/cortex-agent/zh/memory/ |
| 37 | Huecki · Spec-Driven Context Resets for Coding Agents | 2026-05-23 | https://huecki.com/en/blog/spec-driven-context-resets-for-coding-agents/ |
| 38 | Mokaair · 上下文与工作交接 | 2026-09-20 | https://mokaair.com/zh-CN/life/codex-context-handoff |
| 39 | roanvanderduim · CLAUDE.md vs AGENTS.md | 2026-10-20 | https://roanvanderduim.nl/blog/claude-md-vs-agents-md-shared-memory-for-coding-agents |
| 40 | Info Agent IA · Writing AI agent instructions | 2026-10-24 | https://info-agent-ia.com/en/guides/ai-agent-instructions/ |
| 41 | OpenAI · 为 ChatGPT 记忆打造更强基础（Dreaming V3） | 2026-06-04 | https://openai.com/zh-Hans-CN/index/chatgpt-memory-dreaming/ |
| 42 | OpenAI · Agents API | 2026-09-10 | https://openai.com/zh-Hans-CN/index/introducing-the-agents-api/ |
| 43 | Microsoft Foundry · Making agent memory more reliable | 2026-06-03 | https://devblogs.microsoft.com/foundry/memory-build2026/ |
| 44 | Microsoft Copilot Studio · persistent agents | 2026-10-15 | https://www.microsoft.com/en-us/copilot/blog/copilot-studio/delegate-shared-business-processes-to-agents-that-are-more-persistent-and-proactive-with-microsoft-copilot-studio/ |
| 45 | GitHub Docs · About GitHub Copilot Memory | 2026 | https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-memory |
| 46 | GitHub Docs · About GitHub Copilot Dreaming | 2026 | https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-dreaming |
| 47 | 阿里云 · 百炼记忆库 | 2026-10-19 | https://developer.aliyun.com/article/1772602 |
| 48 | 阿里云 · 跨会话记忆工程设计与对账机制 | 2026-09-04 | https://developer.aliyun.com/article/1760758 |
| 49 | 腾讯 · TencentDB Agent Memory | 2026-08-20 | https://cloud.tencent.com/developer/article/2734784 |
| 50 | 腾讯 · 混元 Hy Memory 2.0 | 2026-10-16 | https://cloud.tencent.com/developer/article/2763115 |
| 51 | 火山方舟 · 配置上下文压缩 | 2026 | https://ark.volcengine.com/region:cn-beijing/docs/context-compaction |
| 52 | Google Cloud · Agent Platform 记忆库 | 2026 | https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank |
| 53 | MongoDB · MongoDB × Google ADK durable memory | 2026-11-04 | https://www.mongodb.com/company/blog/product-release-announcements/introducing-mongodb-google-adk-integration-durable-memory-agent-state |
| 54 | 阿里云开发者社区 · AI Agent Handbook | 2026-10-23 | https://developer.aliyun.com/article/1774447 |
| 55 | xerj · agent-memory benchmark | 2026-11 | https://github.com/xerj-org/xerj/tree/main/benchmarks/agent-memory |
| 56 | wiloon · ADR vs Task Spec | 2026-06-28 | https://wiloon.com/adr-vs-task-spec/ |
| 57 | Prodogon · How to Hand a Task to Another Coding Agent | 2026-10-24 | https://prodogon.com/blog/software-engineering/how-to-hand-off-a-task-to-another-agent/ |
| 58 | Hännody · Spec-Driven Development with AI Agents | 2026-08-01 | https://hannody.github.io/posts/agents/spec-driven-development-with-ai-agents/ |
| 59 | MemoryLake · 如何为新对话编写交接提示词 | 2026-10-26 | https://www.memorylake.ai/zh/blogs/write-a-handoff-prompt |
| 60 | AWS ML · Designing lifecycle policies for AgentCore memory | 2026-09-04 | https://aws.amazon.com/blogs/machine-learning/designing-lifecycle-policies-for-agentcore-memory/ |
| 61 | Kevin Kasaei · Nobody priced the file you were told to write | 2026-10-18 | https://www.kasaei.com/p/nobody-priced-the-file-you-were-told |
| 62 | iadecider · Coding Agent Memory Compared 2026 | 2026-10-31 | https://iadecider.com/articles/agent-memory-and-persistence-reference-2026 |

第 41–53 条对应 `tools.md` 里的 V 编号；第 10 节与第 11 节引用厂商方案时用这一段编号。项目类引用（GitHub 仓库）留在 `tools.md`，正文只在讲选型时点名字，不单独占角标。

成稿：2026-11-29 写成 `src/content/blog/2026-11-29-cross-session-spec-handoff.md`（正文 8296 汉字，10 张表，附录 A/B/C，参考链接 1–60 全部被引用，npm run build 与 npm run verify 通过）。封面 `src/img/cover-cross-session-spec-handoff.svg`。

2026-11-30 修订（引用核验 + AI 味筛查）：
- 引用纠错：#25 标题改为《记忆是投影，不是仓库：DeepSeek Harness 与 Claude Code 的记忆实现对照》（原标题串到了另一篇）；#26 补 v2.3.0 / 2026-11-04；#36、#45、#46、#51、#52 标注"文档，2026-11 检索"；#56 作者 wiloon → W10N；#54 阿里云 Handbook 改为"AI Agent Handbook 引了 Anthropic 的分析"；第四节"付租金"改引新条目 #61；第十节 gemini-cli 无来源支撑，改为 Antigravity CLI 并引新条目 #62。新增 #61 Kasaei（一万个仓库调研：5% 带上下文文件、50% 创建后未改）、#62 iadecider（七款 agent 持久层对比）。
- AI 味清理：删掉"这是本文的交付物""这一节单独说""先说人写的东西""再说被攻击的那一面"等元叙述；把 15 处单句成段的金句并入上下文，只保留 2 处；去掉"这组数据的含义很克制""结论有点冷""选型有四个坑""最好的参照物"这类点评句；10 处"还有更 X 的"连接壳改成以主语起句；第四节标题从"上下文文件不是越多越好"改为"上下文文件该写什么、不该写什么"；第五节标题从"开工三步"改为"新会话怎么开工"（正文是五步）；附录 A 的"当前状态"子表改成引用五档；附录 B 从 12 条压到 8 条，删掉与正文表格重复的四项；description 去掉"多套团队实践指向同一个答案"。
- 修订后：正文 8057 汉字，21 张表，参考链接 1–62 全部被引用且无缺号，npm run build 与 npm run verify 通过（45 页、1213 条站内链接）。

2026-12-01 修订（去掉取数过程的叙述）：
- 主稿第十节删掉「按 2026 年 11 月 26 日的仓库快照，能同时满足……的有几十个。挑选的时候看机制：……」——这段写的是筛选动作而非读者要的信息。改成「记忆层的可选方案已经不少，还在密集更新的几个，机制差别集中在几处：……」，内容一条没少。英译稿同步改（The memory layer already has plenty of options. Among the ones still shipping actively, the mechanisms differ in a few specific ways:）。
- AGENT.md §11.19 增补「检索与筛选的动作同样不进正文」，含改法三步与 ❌/✅ 对照；抬头第一条、发布前检查清单、附录 E 同步。
- 公众号稿按新源稿重建（raw 18501 字符，42 条引用），微信草稿箱里现在有两份同名草稿，需要在后台手动删掉旧的那份（微信没有删草稿 API）。
