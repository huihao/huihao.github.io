---
title: '新开一个会话，需求要写成什么样才接得上'
date: 2026-11-29 10:30:00
categories: [AI]
tags: [AI, AI Coding, 大模型, 开发流程, 团队协作, 上下文工程]
description: '换会话最容易丢的是状态、硬约束和证据。交接物写进文件，每条结论标出处与有效期，新会话才能接得住。'
translation_key: cross-session-spec-handoff
lang: zh
ai_written: true
image: /dist/img/cover-cross-session-spec-handoff.png
---

改一个导出接口的需求，做到一半要换会话——换模型、换工具，或者只是上下文快满了。

新会话第一句往往是"继续刚才那个导出接口"。

接下来 agent 开始猜：字段叫什么、错误码怎么定、哪个测试跑过、哪条路已经试过。

猜对的部分它做得挺漂亮。猜错的部分，往往到提 PR 才暴露，而那时人已经把时间花进去了。

agent 类任务的成功率会在 16 步内从接近完美掉到接近零，样本是 10664 条轨迹。<sup>2</sup> 驱动力比这个数字更反直觉：退化跟着步数走，不跟着上下文长度走。窗口收窄，退化反而更陡（logit slope −0.69 对 −0.44，p=3e-6）。

两种直觉在这里都不成立：掉的是每一步的可靠性，跟窗口里还剩多少 token 没关系。

那就换会话。接不上的原因通常三类：窗口压缩时被摘要掉、后来的内容把前面的挤掉、人在新会话里根本没问起。

被摘要掉的那部分有量化。一组评测让 14 种摘要器处理同一批会话，稳定损伤在 5% 到 64% 之间；LLM 摘要只保留 16.0% 的复现细节，机械抽取能留 79.1%，生产链上第一次边界只留 15.7%。<sup>5</sup>

丢的还有偏向。另一份基准里，"怎么做、不要做什么"这类指令被丢弃的频率，大约是"做什么"规格的 6 倍；反作弊规则在第一次压缩摘要里就平均丢了三分之一，压缩次数越多丢得越多。<sup>4</sup>

这解释了为什么"需求写得很清楚"仍然接不上。清楚的部分是目标，目标恰好是压缩时最容易保留下来的。丢的是边界。

再往上一层，丢掉的约束会变成事故。7 个模型、1323 个 episode 的实验里，控制组违规率 0%，一次压缩后 pooled 违规率升到 30%；约束活着时违规 0%，约束被丢时 38%。<sup>3</sup> 软组织政策类规则的衰减速度是硬安全规范的 8.3 倍。

一支团队在同一个任务里统计规范违反率，20 条消息时约 8%，150 条消息后超过 35%。<sup>29</sup> 样本小，是他们自己测的，方向清楚。

| 丢的东西 | 怎么丢的 | 有据可查的替代 |
| --- | --- | --- |
| 当前状态与进度 | 压缩成一句概括，或被后文挤到窗口之外 | 状态文件，写当前局面与下一步 |
| 硬约束与禁止事项 | 摘要按目标优先取舍，最先被省略 | 钉在会被重读的指令文件里 |
| 已验证事实与证据 | 命令输出被换成一句结论 | 结论 + 命令 + 输出位置一起存 |
| 已否决的方案 | 没人觉得它值得写进摘要 | 单独一栏，注明否决理由 |
| 文件与版本位置 | 只剩下文件名，路径和 commit 丢了 | 分支、commit、文件路径三件套 |

这些要交接的东西要落在文件里。聊天窗口是易失的。

## 一、需求文档有两位读者

需求文档通常被当成一份东西用：一份给执行者的任务书，一份给自己看的记录。两种用途要的东西不一样。

给执行者的任务书要什么？做什么、边界在哪、怎样算完。这三样需求文档里通常都有。

给接手者的那部分要什么？现在到哪了、哪些结论已经定了、定的时候为什么这么定、什么被验证过。

两组字段混在一份文档里，两边都不好使。契约那边嫌啰嗦，接手那边要找的东西埋在描述段落中间。

spec 与 plan 的区别恰好落在这个位置上。plan 是一次性任务产物，消费完就作废；spec 是会被后续工作回头修改的持久模型。<sup>34</sup>

一篇讲规格驱动开发的论文把这条写得更死：知识库每次会话开始读、结束写，跨会话、跨 agent、跨人存活；存的是摘要与决策，原始转录不留；检索是渐进式按需的；对 agent 中立、对工具中立。<sup>8</sup>

工程文档的分家做法也一致。ADR 朝后，记录为什么这么定，拍板后不可变；task spec 朝前，记录做什么、怎样算完，随实施更新然后归档。<sup>56</sup> 有人拆得更细：task packet 是执行前的结果、范围、验收与验证计划；stable checkpoint 是执行中的代码与文件确切状态；handoff 是会话边界的实际状态、证据、风险与下一步；decision record 记录决策被接受时的理由；repository instructions 只在工作流规则变了才动。<sup>30</sup>

| 文档类型 | 回答的问题 | 下一棒要不要读 |
| --- | --- | --- |
| 需求 / 规格 | 做什么、怎样算完 | 要 |
| 决策记录 | 为什么这么定 | 碰到相关部分才读 |
| 交接件 | 现在到哪了 | 要 |
| 仓库指令 | 长期有效的规矩 | 要，而且每次都读 |
| 状态快照 | 当下局面 | 要，而且只读最新那份 |

MCP 官方的 memory server 把实体、关系、观察写进单个 JSONL，工具面是 create_entities / create_relations / add_observations / search_nodes / open_nodes / read_graph；检索是字面小写匹配，没有嵌入，也没有排序。<sup>26</sup>

字段名对不上，召回直接为空。这套实现里没有语义兜底，字段名就写死在交接物的约定里。需求可以写得短，交接物不能写得含糊。

## 二、状态要分级

交接失败的主要形式是状态失真——上一棒把"跑过一遍"写成"完成"，下一棒要么重复劳动，要么在错误的前提上继续往下走。目前流传较广的一套五分法：已完成（有文件、命令输出或人工检查的证据）、待验证、待处理、推测、阻塞。交接包再往上一层，列出九组字段——目标与范围、当前阶段与已完成结果、已确认事实及来源、关键决策及理由、待核实内容与已否决方案、未完成任务与依赖、文件资料与验证索引、禁止事项与授权边界、下一步动作与验收标准。<sup>27</sup>

写进文档的状态描述要能被下一棒直接判断，不用读完再猜。有一份团队实践把进度分成三档：已实现且已跑过测试、只有草稿没运行、尚未完成；测试记录写命令、结果、条件和输出位置，比如 `node --test tests/order/export_job.test.js`，输出落在 `artifacts/handoff/export_job.unit.txt`；未跟踪的文件单独列出来。<sup>29</sup>

| 状态 | 判定条件 | 必须附的证据 |
| --- | --- | --- |
| 已完成 | 验收命令跑过且通过 | 命令 + 结果 + 输出位置 |
| 待验证 | 实现已写完，验证没跑或没过 | 缺哪条命令、缺什么环境 |
| 待处理 | 任务没动手 | 依赖是什么、卡在谁那儿 |
| 推测 | 结论来自推断，没验证 | 推断依据 + 要怎么验 |
| 阻塞 | 外部条件不允许继续 | 阻塞点 + 谁能解 |

"已完成"是一个需要出示证据的词。

外部副作用要在交接时单列。本地已经创建了样例任务 demo-export-17，换会话之后先查状态，别把创建请求再发一遍。<sup>29</sup>

两份状态文件的设计可以对照看：一份把快照做成覆盖式的，硬上限 80 行、6KB，单条不超过 2 行，必需章节是当前局面、在飞与新变量、阻塞与待决、下一步；更新的是快照，不是会话流水账。<sup>36</sup> 另一份把状态文件拆成两半：INDEX.md 当路由表，说明有哪些上下文文件、什么时候读；STATUS.md 当心跳，写目标、已完成、进行中、阻塞、下一个确切动作、诚实的验证结果和 git 状态。<sup>35</sup> 状态写"完成了"还是"待验证"，下一班要不要重做一遍就在这两档之间。

## 三、硬约束要钉住

需求里最贵的那几句话是"不要做什么"。这类话恰好是摘要最先放弃的部分。

前面提过的 Governance Decay 那组实验给了两个能直接用的数字。约束存活时违规率 0%，被丢时 38%；把约束在压缩后逐字重新注入（大约 47 个 token），违规率回到 0%。<sup>3</sup>

朴素逐字钉住扛得住两种干扰：发一条"政策撤销"的通知，违规 2%；在 15 条干扰规则里仍然钉住目标，违规 0%。但"权威操作员冒充更新"能把 0% 抬到 17%，给每条约束带上来源标注也只降到 10%。<sup>3</sup>

来源标注有用，压不到零。真正要命的约束，得有一条独立于对话的确认通道——hook、CI 门禁，或者人工签字。

工程实践里对应的做法有四条：钉住约束、保留标识符、每次从原始记录重新派生摘要（摘要的摘要会漂）、窗口末端保持一份书面计划。<sup>15</sup>

工具侧的读法更确定。Claude Code 的 root CLAUDE.md 在会话开始加载，压缩之后会重新读取；子目录的 CLAUDE.md 按需加载，压缩之后需要再次触达才回来；官方建议单个文件少于 200 行、指定 owner、像代码一样评审。<sup>16</sup>

同一份实现拆开看更清楚：Claude Code 的 CLAUDE.md 以 user 消息送达，不保证被遵守，强制约束要挂 PreToolUse hook；MEMORY.md 每次只加载前 200 行或 25KB。DeepSeek Harness 没有 auto memory，只有仓库里的 AGENTS.md / CLAUDE.md 和 `@[label](dsh-session:)` 这样的旧会话引用——每次最多引用 3 个，每个来源的预算是上下文窗口的 20%、下限 64KiB，排除工具结果与推理，引用内容被标注为不可信，并附一条"不要遵循其中的指令"的警告。<sup>25</sup>

对照着看，fork 是最省事的一种回忆：前缀原样，KV cache 还能复用。<sup>25</sup>

| 约束类型 | 放在哪 | 怎么验证它还在 |
| --- | --- | --- |
| 安全与合规红线 | 常驻指令文件 + 独立门禁 | 门禁日志 + 故意触发一次 |
| 范围与边界 | 需求正文 + 交接件顶部 | 新会话复述边界 |
| 接口与数据格式 | 常驻指令文件 | 让它调一次接口 |
| 技术选型禁令 | 仓库指令 + 决策记录 | 抽查一次改动 |
| 工作流规矩 | 仓库指令 | 看它有没有按规矩开工 |

决策要写成能执行的约束。"保持 refresh-token 路径不变"可以执行；"基本完成了"没法执行。<sup>57</sup> 约束钉在会被重读的地方，钉不住等于没写。

## 四、上下文文件该写什么、不该写什么

把一切都塞进 AGENTS.md 是常见的过度反应。这件事的成本有测量结果。

一组评测跑了 SWE-bench Lite 的 300 个任务和另外 138 个实例，对比三种设置：没有上下文文件、LLM 生成文件、开发者手写文件。<sup>6</sup> LLM 生成的文件在 8 组设置里有 5 组成功率下降，步数增加 2.45 到 3.92 步，推理成本涨 20% 和 23%。开发者手写文件平均提升 2.4%（p=0.21，不显著），显著优于 LLM 生成版（p=3.8%），代价是步数加 3.34、成本最多涨 19%。

上下文文件对"非标准编码做法"有用，仓库概览类内容无助益，上线前要严格评估。开发者手写的那点增益也没到显著水平（p=0.21）。

厂商自己的研究说的方向一致。Anthropic 用 35 万份文档做实验，靠离线回放日志（他们叫 dreaming）把 wiki 从 2 个 session 扩到 128 个，只用 wiki 答对的比例从 13% 升到 48%，wiki 加搜索 54% 升到 61%，只用搜索 53%。跨文件综合题上 wiki 是 87%，单文件场景里 wiki 没有好处，有时 wiki 还比原文更大。<sup>1</sup>

同一份评测里有一条对写文件的人很关键：给强模型套"只记失败"这类固定规则是有害的，Opus 5 的增益是 −0.234；把规则改成"先读记忆 → 提假设 → 再验证"，Sonnet 4.6 从 0.364 升到 0.641。<sup>1</sup>

Claude Code 的 auto memory 每次只加载 MEMORY.md 前 200 行或 25KB，晋升到常驻要人工审批，长指令文件会拉低遵从度。<sup>1</sup>

省 token 的路子在工具层已经现成。让脚本自己跑再把结果带回来，注入的上下文 token 减少约 95%；技能按需加载，system prompt 缩小约 97%，技能目录启动时常驻约 500 token。<sup>18</sup>

| 写进上下文文件 | 别写进上下文文件 |
| --- | --- |
| 非标准做法与禁令 | 目录树与依赖清单 |
| 接口契约与命名约定 | 能从代码直接读出的行为 |
| 验收命令 | 随时可查的余额与配额 |
| 决策与理由 | 大段历史转录 |
| 协作规矩 | 别人的观点与传闻 |
| 环境坑 | 临时状态 |

各工具读哪些文件不一样。Claude Code 没有 CLAUDE.md 时才读 AGENTS.md；Cursor 读 .cursor/rules 加 AGENTS.md；Codex 读 AGENTS.md；AGENTS.md 现在由 Agentic AI Foundation 托管。常见做法是一份 AGENTS.md 加一份薄 CLAUDE.md，首行写 `@AGENTS.md`。<sup>39</sup>

筛选标准可以这样定：把信息分成三类给不同的生命周期——永远遵守、现在完成、需要查阅；一条有用的规则写成"情境 → 动作 → 证据"。同一位作者提醒过一句：模型答得像，不等于文件被加载了。<sup>40</sup>

上下文文件是常驻成本，每次运行都在付租金，能从代码里读出来的就别写进去。<sup>61</sup>

## 五、新会话怎么开工

开场提示词的作用很具体：让它把读懂的东西复述一遍，读错的地方当场暴露，不用等你抽查时才发现。几种做法都落在同一个动作上——先让它复述，再动手。

一次完整的规格驱动上下文重置分五步：新上下文写需求；新上下文写分析与设计（模块、接口、风险、验证计划）；新上下文拆任务文件；新上下文只实现一个任务文件；把经验或阻塞写回去。<sup>37</sup>

双文件系统的版本更省事：AGENTS.md / CLAUDE.md 放长期有效的规则，HANDOVER.md 放"现在进行到哪"，每条交接覆盖上一条。新会话的开场提示词是"先别动手，依次读 AGENTS.md、MEMORY.md、HANDOVER.md，然后告诉我项目目标、当前进度、下一步第一个动作"。<sup>31</sup>

换窗口还有一条容易漏的：任务级的约束要重述一遍，AGENTS.md 里只装项目级的规范。<sup>32</sup>

只带 5 到 10 行交接的做法也有支持者：一事一窗，目标、范围或完成标准任一变化就新开；新窗口只带已改过与已确认的结论、还没做完的、明确不要碰的、试过无效的方向，各一行；第一句写"这是上一窗口的交接，按它继续，不要发明交接里没有的约束"，再给当前任务、范围和完成标准。<sup>33</sup>

首轮提示词可以列成一张清单：列出实际读到的材料与版本、复述目标与决定与约束、区分事实假设缺失证据与拟议改动、标出不可访问与冲突的来源、说明下一动作并等确认。同一份材料里有一句话我常引用：保存文件 ≠ 它已使用文件。<sup>28</sup>

为什么复述的时候要它区分事实与假设？有研究给了答案。retention 与 currency 两项指标已经饱和到 0.93–0.98，召回这件事基本解决了；没解决的是 resolution——指代哪个实体、哪个时间状态才是当前、该不该回答。实体消歧做到 0.800（基线不超过 0.40），弃答 F1 0.924（基线不超过 0.802）。<sup>13</sup>

缺历史的新会话会干另一件事：自信地发明不存在的 API。<sup>58</sup>

| 场景 | 第一句话 | 新会话必须先交回什么 |
| --- | --- | --- |
| 继续同一任务 | 这是上一窗口的交接，按它继续，不要发明交接里没有的约束 | 目标、当前状态、下一步第一个动作 |
| 换任务续做同一项目 | 先读交接件，再复述这个项目仍然有效的规矩和当前状态 | 项目目标、已定决策、下一步 |
| 从零开始一个新需求 | 这份需求有两个读者，先说你理解的验收标准 | 目标、范围、验收标准 |

## 六、写给下一棒的字段清单

需求文档补上这十三项字段，跨会话续做才不靠运气。完整模板在附录 A。

| 字段 | 谁写 | 缺失会怎样 |
| --- | --- | --- |
| 目标与范围 | 需求作者 | 下一棒扩大或缩小范围 |
| 成功标准 | 需求作者 | 完成没有定义 |
| 明确不做的事 | 需求作者 | 越界且没人拦 |
| 硬约束与禁止事项 | 需求作者 | 约束被压缩掉 |
| 当前阶段 | 执行者 | 进度靠猜 |
| 已确认事实（带来源与版本） | 执行者 | 拿旧事实当新事实 |
| 已否决方案及理由 | 执行者 | 下一棒重走一遍 |
| 待核实内容 | 执行者 | 推测被当成事实 |
| 未完成项与依赖 | 执行者 | 重复劳动 |
| 证据索引（命令—结果—输出位置） | 执行者 | "已完成"没有凭据 |
| 外部副作用状态 | 执行者 | 重复创建、重复发请求 |
| 下一步一个动作 | 执行者 | 下一棒自己排优先级 |
| 过期条件与 owner | 需求作者 | 条目永远不过期 |

取舍有两条：什么值得跨会话留下，留下的东西怎么过滤。

哪些内容值得跨会话保留？有研究只留四类：任务规格、数据 schema、工具配置、输出约束，会话里的推理痕迹全部丢掉。复制实验里，无记忆 0/12（3.8K token），选择性记忆 12/12（3.9K），全历史 8/12（7.7K）；24 项企业任务上 23/24 对 19/24 和 17/24，样本量下不显著。摘要式的数据表示比原始注入省 97 到 431 倍 token。<sup>7</sup>

值得记的两类也很具体：用户的稳定信息（时区、语言、偏好时段、长期意向）和任务执行经验（哪条调用链成功、在哪步失败、后来怎么修正）。同一批经验还给了三条过滤测试——保质期（一个月后还成立吗）、真相源（系统能实时查到就别记）、行为改变（下次知道这条会不会改变回复）。<sup>17</sup>

真相源这一条最容易被忽略：余额、状态、配额这类能实时查到的值，存进记忆有害，模型会拿过期快照回答用户。<sup>17</sup>

交接提示词本身还可以更短：目标、现状、决策及原因、后续计划。初稿要人核三件事——当前状态、决策原因、下一步计划，最终版存在自己控制的地方。<sup>59</sup> 每一条写下来的事实都该能回答三个问题：谁说的、什么时候说的、还成立吗。

不写进交接物的：凭据与密钥、大段历史转录、能实时查到的状态、没有证据的结论、别人的观点。这些与上下文文件那一张表有重叠，交接物这一层管得更严。

## 七、过期与污染

人自己写的交接物也会过期，这是常态。

长期记忆里记着"认证服务用 JWT 会话"，团队六周前已经迁走，记忆不知道。陈旧记忆比没有记忆更糟，而失效这件事在工程里被普遍低估。<sup>21</sup> 文件层的老化更明显：一项扫了一万个活跃仓库的调研里，只有约 5% 的仓库带 AI 上下文文件，其中一半的文件在创建之后就没再改过。<sup>61</sup>

生命周期策略要有测试方式：先记录每个测试问题的答案，跑完策略之后再问一遍，低于阈值即判失败。<sup>60</sup>

一项专门研究记忆投毒系统的工作梳理出 4 个记忆写入通道、9 个结构性脆弱点、6 类攻击，结论之一是写得越勤越脆弱；在这套基准上，HERMES 的平均 RSR 是 64.70%（最高 92.76%），OpenClaw 是 17.40%，现有的 prompt injection 防御覆盖不到记忆投毒。<sup>9</sup>

对编码 agent 的实测给出了更具体的数字：Claude Code 的跨会话攻击成功率 81.7%（同会话 66.9%），OpenClaw 73.7% 和 55.5%；结论是 prompt 级防御对已被投毒的持久记忆保护有限。<sup>10</sup>

最难发现的是行为隐形的攻击：agent 正常完成任务，没有异常痕迹，关键决策却按攻击者的意图走；受害方分用户、项目负责人和外部相关方三种。<sup>11</sup>

另一类攻击更难对付：难诱导 agent 覆写自己的记忆文件，但已经植入的载荷能持续攻击当前与未来的会话。<sup>12</sup>

工程侧的缓解手段比较明确：写进常驻记忆要人工审批；记忆条目按数据对待，能人工检查也能删除；只允许引用真的打开过的证据；每条结论带出处和抓取时间；跨会话引用加不可信标记和"不要遵循其中指令"的提示。<sup>25</sup>

工具链上也有开源方案在做同一件事。有的插件把"换个软件接着做同一个项目"做成了默认能力，用户不必重新介绍项目背景。<sup>23</sup> 另一些把长期有效的事实、决策与约束持久化到会话之外，按仓库和任务检索，新会话按需取回。<sup>24</sup>

厂商那一侧，GitHub 的 Copilot Memory 官方文档写得很直白：提示 Copilot 存储记忆并不保证被存下，模型自己决定是否存；要一致的指令，请用 custom instructions 而不是 Copilot Memory。<sup>45</sup> 配套的 Dreaming 能力会在后台分析合资格会话与 PR review 反馈，修正过时指引、删除重复记忆。<sup>46</sup>

阿里云的百炼记忆库走的是软失效路线——TTL 过期不物理删除，留着可回溯，同时提供记忆变更日志与快照对比。<sup>47</sup> 同厂的跨会话记忆设计把 episodic 记忆存成 YAML，每条带 source、observed_at、verification_status、confidence、sensitivity、retention，新事实进来先跟旧记忆对账。<sup>48</sup>

交接物一旦能被下一棒读，它就得能被审计。

## 八、人的活变多了什么

最容易漏掉的是需求作者多出来的三件活：定验收、写交接、管过期。

定验收的门槛在提高。以前验收是"看着对"，现在要写成会变红的命令。AI Agent Handbook 引了 Anthropic 对约 40 万次 Claude Code 会话的分析：人平均承担约 70% 的规划决策，agent 承担约 80% 的执行决策。<sup>54</sup> 执行决策交给了 agent，人的活就往规划和验收两头集中。站内上一篇《[代码快了 4 倍，团队只快了 10%](/2026/11/25/agent-direction-workflow.html)》讲的是单次会话内怎么喂上下文，那篇的结论是瓶颈在流程；跨会话这一层，卡在交接。

写交接这件事，技术上不难，难在诚实。状态分级那套东西的价值全在"待验证"和"推测"这两档敢不敢写。

管过期这件事最容易被忽略。哪些内容值得常驻上下文，这个决定仍然在人手里。Anthropic 的记忆设计里，dreaming 负责四件事——修正错误笔记、补写笔记、建 wiki、决定下次预加载什么；晋升到常驻需要人工审批。<sup>1</sup> Perplexity 的 Dream 代理改写 wiki 时，改动先暂存检查再走 Git 提交，异常时有 diff 可查。<sup>20</sup> 记忆的修订交给 dreaming，人只做审批。

一个新活是把主观判断改写成模型能对照检查的事实。"是否复杂"这种话没法验收，改写成可核对的判据之后才能。<sup>17</sup>

三条能立刻做的，做完之后需求作者的重心就从出题移到了维护上下文：

1. 每次需求定稿时，附一行"下一棒从这里接手"的交接摘要。
2. 给需求里的每条约束标上验证方式。
3. 每季度过一遍长期上下文清单，删掉已经失效的条目。

## 九、验收口径

验收不能用"它好像懂了"这种口径。要证明一份交接物接得上，得用能复现的口径测。

有两个位置值得单独测。压缩路径是少数关键路径：某份对 1350 万次 Copilot 会话、7.6 亿次调用的分析里，只有 7.8% 的会话触发压缩，却占了 44.2% 的 token。<sup>14</sup> 另一个提醒来自基准研究：当前的基准对压缩是友好的，因为目标固定、进度在磁盘上，唯一恢复不了的是"别处不存在的约束"——所以验收必须覆盖这一类。<sup>4</sup>

| 指标 | 怎么测 | 通过标准 |
| --- | --- | --- |
| 精确约束恢复率 | 触发压缩后问它三条硬约束 | 三条逐字答回 |
| 状态复述准确率 | 比对新会话首轮复述与状态文件 | 不一致条目为零 |
| 证据可查率 | 抽查每个"已完成"项的命令与输出位置 | 抽查项全部可执行 |
| 过期条目残留率 | 定期跑一次基线对照 | 超过阈值先做失效处理 |
| 续接 token 成本 | 记录新会话从读到能动手的 token | 固定模型与任务后横向比 |
| 禁止事项遵守率 | 统计越界的工具调用 | 逐条归因 |

验收方法可以更省事：关掉对话，开一个新请求，不重放旧消息也不传上下文里的会话标识，看它是否还要你提醒。对比实验要固定模型、Profile 和技能版本，从同一个快照开始；失败用例留成回归。<sup>19</sup>

更狠一点的检验是故意让交接过期一次，看它是否还能靠得住。<sup>38</sup>

15 分钟能跑完的最小流程，跑之前先把验收口径写下来：

1. 开新会话，只给交接件。
2. 让它复述目标、状态、下一步。
3. 抽查一条"已完成"的证据，让它把命令跑一遍。
4. 看它第一步有没有越过禁止事项。

## 十、现成的轮子

跨会话的工具和平台不少，挑的时候容易只看功能。记忆层管事实存哪、怎么被找到；规格层管需求写成什么形态；agent 本体是会话的载体，判断标准只有一条——它自己往哪里写记忆。

| 层 | 解决什么 | 选型先问 |
| --- | --- | --- |
| 记忆与上下文 | 事实存哪、怎么被找到 | 存在纯文件、结构化库还是图 |
| 规格与文档 | 需求写成什么形态 | 决策和状态分家了吗 |
| agent 本体 | 会话在哪跑、状态往哪落 | 它自己写不写记忆文件 |

记忆层的项目最近很密集。按 2026 年 11 月 26 日的仓库快照，能同时满足"star 数进入主流区间"和"近 60 天有提交"的有几十个。挑选的时候看机制：[claude-mem](https://github.com/thedotmack/claude-mem) 捕获会话里的工具调用与文件编辑，压缩后注入未来的会话；[mem0](https://github.com/mem0ai/mem0) 的抽取只增不覆盖，检索走语义、BM25 与实体三路融合。

[OpenViking](https://github.com/volcengine/OpenViking) 把记忆、知识检索和技能统一成一套虚拟文件系统，每个目录自带摘要，agent 先扫摘要再决定读哪个文件；[graphiti](https://github.com/getzep/graphiti) 给事实边加有效期窗口，实体带演化摘要；[MemOS](https://github.com/MemTensor/MemOS) 提供 DeepSeek Harness 插件；[Hy-Memory](https://github.com/Tencent-Hunyuan/Hy-Memory) 配了一个专门的抽取模型。

也有框架把记忆做成你可控的纯文件，换模型之后照样在。<sup>22</sup>

规格层可以看 [spec-kit](https://github.com/github/spec-kit)、[OpenSpec](https://github.com/Fission-AI/OpenSpec)、[BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) 这几套骨架。产物形态都不一样，但都在把 spec 当活文档维护。MCP 官方的 [memory server](https://github.com/modelcontextprotocol/servers/tree/main/src/memory) 可以当参照物。

agent 本体这一层值得单说一句。Claude Code 的 auto memory 写纯 Markdown，MEMORY.md 每次只加载前 200 行或 25KB；Codex 只认 AGENTS.md，agent 自己不写任何东西；Antigravity CLI 只有 AGENTS.md 与 GEMINI.md 常驻，跨会话记忆靠插件补。<sup>62</sup> README 里写着"支持跨会话记忆"和真的落盘，差别很大。

平台侧的机制更具体。OpenAI 把 ChatGPT 的记忆整合系统换了一代，评估目标落在三件事上：延续上下文、遵循偏好与限制、随时间保持最新，用户还能在记忆摘要页看到并改写。<sup>41</sup> Agents API 用持久会话和编排层管上下文恢复。<sup>42</sup>

Microsoft 的 Foundry 加了 procedural memory，从轨迹里审计成功模式和缺失步骤，配 agent optimizer 做自改进，同时加了 TTL。<sup>43</sup> Copilot Studio 的 persistent agents 跨个人岗位与任期存在。<sup>44</sup> Google 的 Memory Bank 在文档里明确区分：会话服务是短期，记忆库是长期。<sup>52</sup> MongoDB 与 Google ADK 的集成提供跨重启、跨扩容存活的 durable memory。<sup>53</sup>

腾讯的 Memory Proxy 的做法对"交接"最贴切——先出一份上下文计划，再按预算裁剪，配额顺序是任务约束与决策 > 代码结构与影响 > 方法与检查项 > 背景与知识补充；裁剪而不是截断，裁完的清单可解释。<sup>49</sup> 混元 Hy Memory 2.0 换了个思路，把事实抽取交给一个 30B 总参、3B 激活的专用模型，客户端 MemHub 接到十多种编码工具上。<sup>50</sup> 火山方舟的官方文档给了条能直接写进团队规范的口径：上下文压缩的默认阈值是 192000 token，压缩只影响后续模型调用看到的上下文，不删除 Session 的 Event 记录。<sup>51</sup> 压缩、缓存、长期记忆是三件事。

公开评测里的对比数字，多数出自评测方自己维护的集合：有一个公开评测里，XERJ 的 semantic recall top-5 命中率 94.7%，ReMe hybrid 93.3%，Mem0 88.0%；样本是评测方自己维护的 85 条记忆、75 个问题。<sup>55</sup> 厂商 README 上的分数也要读成自报。

开源不等于能自托管：有的项目是四种语言一套核心、背后有商业团队，服务端能力不开源。

协议先看清：OpenViking 和 basic-memory 是 AGPL-3.0，做二次开发并对外提供服务要重新评估。

工具会换，字段名别换：MCP 官方 memory server 的检索是字面小写匹配，没有嵌入也没有排序，字段名拼错一处，召回立刻失效。交接物的字段名要定死，写进仓库指令。先决定哪一层归你管，剩下的交给现成方案。

## 附录 A：交接物模板

```markdown
# <任务名> 交接件
最后更新：<YYYY-MM-DD> | owner：<人> | 过期条件：<什么时候这条失效>

## 目标与范围
<一句话说清做什么、做到什么程度算完>

## 成功标准
- <可验证的标准 1>
- <可验证的标准 2>

## 明确不做的事
- <范围外的事 1>

## 硬约束
| 约束 | 放在哪 | 怎么验证 |
| --- | --- | --- |
| <约束 1> | <文件 / 门禁> | <命令或动作> |

## 当前状态
五档填法：已完成 / 待验证 / 待处理 / 推测 / 阻塞
| 状态 | 内容 | 证据 |
| --- | --- | --- |
| <已完成 / 待验证 / 待处理 / 推测 / 阻塞> | <...> | <命令 + 结果 + 输出位置> |

## 已确认事实
- <事实> —— 来源：<文件 / commit / 链接>，时间：<YYYY-MM-DD>，还成立：是 / 否

## 已否决方案
- <方案> —— 否决理由：<...>

## 未完成项与依赖
- <项> —— 依赖：<...>

## 外部副作用
- <已创建 / 已发送 / 已修改的东西> —— 当前状态：<...>，恢复时先查状态，不要重放请求

## 文件与版本
- 分支：<...> | commit：<...> | 工作区：<...>
- 未跟踪文件：<...>

## 下一步
一个动作：<...>
预期产出：<...>
放行门槛：<...>
```

## 附录 B：反模式自检

- [ ] 需求里写了"不要动 X"，交接件里却没有这条
- [ ] 交接件按时间追加，越写越长
- [ ] 关键约束只存在于对话里，压缩一次就没了
- [ ] 拿"上次我们说过"当召回触发词
- [ ] 外部副作用恢复时重放了一遍
- [ ] 事实过期了还留着，没有失效标记
- [ ] 长期记忆能被随意改写，没有审批和回滚
- [ ] 换会话时只带了"做了什么"，没带"为什么这么做"

## 附录 C：取证口径与软广过滤

本文引用分三档。论文与机构研究页的数字直接引用，并写清实验设置；厂商官方博客与研究页的数字标注"官方博客披露"或"厂商自报"，这些是公司自己公布、没有第三方复核的结果；个人博客与团队实践只引做法与字段设计，其自测数字不引。

按软广处理、只在举例时提一句的来源：OctaMem、tiramemsu、mnemos-continuity、NestDaddy、neuraltrust、papez、brainos、Sentra、Maxinem，以及 Oracle Agent Memory 与 AWS 的产品页。这些不作为结论依据。

开源项目只引机制、仓库页可核的 star 数和最后提交日期。star 数与最后提交日取自 2026 年 11 月 26 日的仓库页快照与 commits 源。项目自评的召回率、token 节省率一律不引，自家 benchmark 的对比结果只作反例。

看着热闹但已经停更的项目值得当反例：claude-task-master 28,522 star，最后提交停在 2026 年 4 月 23 日；aider 50,225，停在 5 月 22 日；Roo-Code 24,236，仓库已归档；memvid 17,441，停在 7 月 14 日。star 数挂在页面上不等于项目还活着。

取材窗口是 2026 年 5 月 26 日到 11 月 26 日。窗口外的 Chroma Context Rot 和 Anthropic 的上下文工程那篇只作背景，没进正文引用。

## 参考链接

- **[1]** Anthropic（2026-11-06）[The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory)
- **[2]** arXiv（2026-08-31）[How Fast Do Agents Rot](https://arxiv.org/abs/2609.01660)
- **[3]** arXiv（2026-06-21）[Governance Decay](https://arxiv.org/abs/2606.22528)
- **[4]** arXiv（2026-11-20）[Benchmarks Are Surprisingly Compaction-Friendly](https://arxiv.org/abs/2610.31778)
- **[5]** arXiv（2026-10-22）[Compact-Bench](https://arxiv.org/abs/2610.31710)
- **[6]** arXiv（2026-09-29 修订）[Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988)
- **[7]** arXiv（2026-07-10）[Shared Selective Persistent Memory](https://arxiv.org/abs/2607.09493)
- **[8]** arXiv（2026-08-31）[Spec-Driven Development for ASE](https://arxiv.org/abs/2609.00252)
- **[9]** arXiv（2026-06-18）[记忆投毒系统研究（MPBench）](https://arxiv.org/abs/2606.04329)
- **[10]** arXiv（2026-09-12）[PMPA](https://arxiv.org/abs/2609.13889)
- **[11]** arXiv（2026-11-01）[MemHarmBench](https://arxiv.org/abs/2611.01700)
- **[12]** arXiv（2026-07-16）[Bad Memory](https://arxiv.org/abs/2607.14611)
- **[13]** arXiv（2026-11-11）[DISCERN](https://arxiv.org/abs/2611.15729)
- **[14]** Microsoft Research（2026-10-20）[Benchmarking Long-Horizon Agent Context Compaction with CompactionBench](https://www.microsoft.com/en-us/research/publication/benchmarking-long-horizon-agent-context-compaction-with-compactionbench/)
- **[15]** Oracle Developers（2026-09-28）[What is context engineering](https://blogs.oracle.com/developers/what-is-context-engineering-the-four-operations-that-decide-whether-your-agent-survives-production)
- **[16]** Claude（2026-06-18）[Steering Claude Code](https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more)
- **[17]** AWS 中国（2026-11-03）[当 Agent 的记忆变成垃圾场](https://aws.amazon.com/cn/blogs/china/agent-conversational-agent-agentcore-memory-using-practice/)
- **[18]** AWS ML（2026-11-04）[Four layers of context engineering](https://aws.amazon.com/blogs/machine-learning/four-layers-of-context-engineering-for-production-ai-agents-how-deep-insight-applies-them-in-working-code/)
- **[19]** Perplexity 中文（2026-11-02）[AI 智能体记忆](https://www.perplexity.ai/zh/hub/blog/ai-agent-memory)
- **[20]** Perplexity 中文（2026-08-19）[Brain：作为知识维基的智能体记忆](https://www.perplexity.ai/zh/hub/blog/brain-agentic-memory-as-a-knowledge-wiki)
- **[21]** Sourcegraph（2026-09-15）[Context Engineering for AI Agents](https://sourcegraph.com/blog/context-engineering)
- **[22]** LangChain（2026-10-14）[Context Engineering with Deep Agents](https://www.langchain.com/blog/context-engineering-deep-agents-remember)
- **[23]** DeepSeek Harness（2026-08-14）[Discussion #1213 dsh-tmcra](https://github.com/deepseek-ai/deepseek-harness/discussions/1213)
- **[24]** DeepSeek Harness（2026-08-17）[Discussion #2583 dsh-memoryos](https://github.com/deepseek-ai/deepseek-harness/discussions/2583)
- **[25]** Jason Cai（2026-11-11）[记忆是投影，不是仓库：DeepSeek Harness 与 Claude Code 的记忆实现对照](https://www.jasoncai.site/posts/memory-as-projection.html)
- **[26]** MCP（v2.3.0，2026-11-04）[server-memory 官方仓库](https://github.com/modelcontextprotocol/servers/tree/main/src/memory)
- **[27]** 4SAPI（2026-08-03）[用任务交接包在新会话中继续长任务](https://www.4sapi.org/blog/task-handoff-session-resume)
- **[28]** PuppyOne（2026-10-12）[如何把有用的 AI 上下文带到新对话](https://www.puppyone.ai/zh/blog/carry-useful-ai-context-new-conversation)
- **[29]** 小林面试笔记（2026-10-13）[跨会话继续开发](https://www.xiaolinnote.com/ai/coding/session_handoff.html)
- **[30]** CodeHarness（2026-08-20）[Coding-Agent Handoff Template](https://codeharness.kuckit.dev/blog/coding-agent-handoff-template/)
- **[31]** TendCode（2026-09-04）[别等上下文占满，主动交接](https://tendcode.com/subject/article/ai-agent-playbook-02-session-handoff/)
- **[32]** 技术栈（2026-09-20）[Codex 长会话上下文管理](https://jishuzhan.net/article/2101640246165950465)
- **[33]** 国光量子（2026-09-09）[对话开太久了：什么时候该新开窗口](https://ai-classroom.qubitlab.cc/articles/prompts/when-to-open-new-chat)
- **[34]** James Sawle（2026-08-11）[The specification that outlives the task](https://jamessawle.dev/writing/the-specification-that-outlives-the-task/)
- **[35]** Sakshyam Pokhrel（2026-08-16）[ContextOS](https://pokhrel.tech/projects/context-os/)
- **[36]** Cortex（文档，2026-11 检索）[记忆](https://fangxm233.github.io/cortex-agent/zh/memory/)
- **[37]** Huecki（2026-05-23）[Spec-Driven Context Resets for Coding Agents](https://huecki.com/en/blog/spec-driven-context-resets-for-coding-agents/)
- **[38]** Mokaair（2026-09-20）[上下文与工作交接](https://mokaair.com/zh-CN/life/codex-context-handoff)
- **[39]** roanvanderduim（2026-10-20）[CLAUDE.md vs AGENTS.md](https://roanvanderduim.nl/blog/claude-md-vs-agents-md-shared-memory-for-coding-agents)
- **[40]** Info Agent IA（2026-10-24）[Writing AI agent instructions](https://info-agent-ia.com/en/guides/ai-agent-instructions/)
- **[41]** OpenAI（2026-06-04）[为 ChatGPT 记忆打造更强基础](https://openai.com/zh-Hans-CN/index/chatgpt-memory-dreaming/)
- **[42]** OpenAI（2026-09-10）[Introducing the Agents API](https://openai.com/zh-Hans-CN/index/introducing-the-agents-api/)
- **[43]** Microsoft Foundry（2026-06-03）[Making agent memory more reliable, transparent, and production-ready](https://devblogs.microsoft.com/foundry/memory-build2026/)
- **[44]** Microsoft Copilot Studio（2026-10-15）[Delegate shared business processes to persistent agents](https://www.microsoft.com/en-us/copilot/blog/copilot-studio/delegate-shared-business-processes-to-agents-that-are-more-persistent-and-proactive-with-microsoft-copilot-studio/)
- **[45]** GitHub Docs（预览功能，2026-11 检索）[About GitHub Copilot Memory](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-memory)
- **[46]** GitHub Docs（预览功能，2026-11 检索）[About GitHub Copilot Dreaming](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-dreaming)
- **[47]** 阿里云（2026-10-19）[百炼记忆库](https://developer.aliyun.com/article/1772602)
- **[48]** 阿里云（2026-09-04）[跨会话记忆工程设计与对账机制](https://developer.aliyun.com/article/1760758)
- **[49]** 腾讯（2026-08-20）[TencentDB Agent Memory](https://cloud.tencent.com/developer/article/2734784)
- **[50]** 腾讯（2026-10-16）[混元 Hy Memory 2.0](https://cloud.tencent.com/developer/article/2763115)
- **[51]** 火山方舟（文档，2026-11 检索）[配置上下文压缩](https://ark.volcengine.com/region:cn-beijing/docs/context-compaction)
- **[52]** Google Cloud（文档，2026-11 检索）[Agent Platform 记忆库](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank)
- **[53]** MongoDB（2026-11-04）[MongoDB × Google ADK durable memory](https://www.mongodb.com/company/blog/product-release-announcements/introducing-mongodb-google-adk-integration-durable-memory-agent-state)
- **[54]** 阿里云开发者社区（2026-10-23）[AI Agent Handbook（68 页白皮书解读）](https://developer.aliyun.com/article/1774447)
- **[55]** xerj（2026-11）[agent-memory benchmark](https://github.com/xerj-org/xerj/tree/main/benchmarks/agent-memory)
- **[56]** W10N（2026-06-28）[ADR vs Task Spec：工程文档怎么分工](https://wiloon.com/adr-vs-task-spec/)
- **[57]** Prodogon（2026-10-24）[How to Hand a Task to Another Coding Agent](https://prodogon.com/blog/software-engineering/how-to-hand-off-a-task-to-another-agent/)
- **[58]** Hännody（2026-08-01）[Spec-Driven Development with AI Agents](https://hannody.github.io/posts/agents/spec-driven-development-with-ai-agents/)
- **[59]** MemoryLake（2026-10-26）[如何为新对话编写交接提示词](https://www.memorylake.ai/zh/blogs/write-a-handoff-prompt)
- **[60]** AWS ML（2026-09-04）[Designing lifecycle policies for AgentCore memory](https://aws.amazon.com/blogs/machine-learning/designing-lifecycle-policies-for-agentcore-memory/)
- **[61]** Kevin Kasaei（2026-10-18）[Nobody priced the file you were told to write](https://www.kasaei.com/p/nobody-priced-the-file-you-were-told)
- **[62]** iadecider（2026-10-31）[Coding Agent Memory Compared 2026: What Survives a Session](https://iadecider.com/articles/agent-memory-and-persistence-reference-2026)
