---
title: "LoopForge: Turning a Team's Delivery Method into a Process Agents Can Run"
date: 2026-12-02 22:00:00
categories: [AI]
tags: [AI, AI Coding, LLMs, development process, teamwork, multi-agent, open source]
description: "Coding ability is a commodity now; team delivery still runs on someone shouting in a chat group. Tencent's open-source LoopForge turns definition-of-done and its paper trail into versioned process assets."
translation_key: loopforge-team-delivery
lang: en
ai_written: true
permalink: /en/2026/12/02/loopforge-team-delivery.html
image: /dist/img/cover-loopforge-team-delivery.png
---

One defect ticket: change one line of time-formatting logic, run the tests once, open a PR.

Do it alone and the developer opens Claude Code, runs one round and is done. Put the same ticket into a team of five and it has to be sorted out in the chat first, then wait for a reviewer to free up, then someone still has to confirm "did this change really pass the tests".

Writing code is already a level playing field. The next thing to level up is who decides that something is finished.

Tencent's open-source LoopForge works on exactly that stretch. It describes itself as turning a team's delivery method into an Agent-executable LOOP. In practice it is a workbench you deploy yourself: you choose the coding Agent that does the work, it edits the repo, runs commands and opens PRs inside a sandbox per role, and the platform owns the process, the gates and the audit trail.<sup>1</sup>

Nearly all the hidden cost of team delivery sits in three things: making it clear who owns the work, deciding whether it is done, and deciding where a failure goes back to. LoopForge turns those three from habits into objects you can version.

## 1. The product unit is a process

To decide what to compare a project against, start with its unit of product.

LoopForge's unit of product is called a LOOP. From v0.4.3 the official docs renamed the old SOP to LOOP across the board, and API routes and existing IDs stay compatible.<sup>2</sup> A LOOP is a versionable delivery process, and it holds five kinds of node: Agent node, script node, manual gate, sub-LOOP, preview build.

The official README states the positioning carefully: it leaves the CLI in place and adds roles, sandboxes, checkpoints and an audit trail around it.<sup>1</sup> A third-party breakdown sums the same thing up as four discriminators: an isolated execution environment, separated role context, deterministic gates, and an audit trail you can inspect.<sup>10</sup>

The workers are existing coding Agent CLIs. Ten executors ship built in: CodeBuddy is bundled by default, Codex comes in the image, Claude Code is installed with npm on first use, OpenCode, Kimi Code and Pi go through npm, Cursor CLI and Antigravity are installed with the vendor's script outside the sandbox, DeepSeek Harness comes in the image, and ZCode has to be put on PATH yourself.<sup>1</sup>

The platform carries no model capability of its own. go.mod has 12 direct dependencies and none of them is an LLM SDK; every model call goes through a CLI in a subprocess.<sup>3</sup> The constraint pays off in a very practical way: when Claude Code changes its CLI parameters tomorrow, LoopForge does not have to ship a release.

Two paths share the same requirement model. One is a conversation with the Main Bot, which spins up a Docker sandbox workspace with the repo mounted as needed and dispatches tasks to project roles. The other is running a LOOP, with a separate sandbox per run. Both paths feed the delivery stats and the cost stats.<sup>1</sup>

The stack is Go 1.26.11 + MySQL 8.4 + Node 22/React, brought up with one Docker Compose command, listening on 0.0.0.0:8090 by default. The repository was created on 28 July 2026; by 2 December it had 6337 stars and 881 forks, and the latest release is v0.4.3 from 26 November.<sup>1</sup><sup>2</sup>

The README carries a self-interview section titled "why this is needed". The answers land on four points: every step is repeatable, roles keep their context separate from each other, a human stays on the loop, and a problem can be stopped and inspected; the stack and the servers stay in your own hands.<sup>1</sup>

The docs also paste in a delivery that actually ran: four CodeBuddy roles did planning, implementation, independent review and delivery summary in turn, three real tests passed, and the run stopped at the manual approval step. After approval it checked once more whether the code and the acceptance conclusion matched.<sup>1</sup> The order is worth copying: review sits before the delivery summary, acceptance sits after approval, and both live in the process rather than in a chat group.

| Capability | Who does it best | LoopForge |
| --- | --- | --- |
| Self-hosted control plane | GitLab Self-Managed, private CodeBuddy | Yes, MIT licence |
| Multiple roles | Qoder Coordinator/Child/Advisor | Yes, roles are nodes with contracts |
| Process canvas | LangGraph, Dify, kandev | Yes, a LOOP graph |
| Manual gate | Qoder tool confirmation layer | Yes, a standalone node |
| Docker sandbox | Most products have one | Yes, on by default |
| PR delivery | Almost every coding Agent | Yes, gates check the PR tip |
| Cross-vendor executors | Few have them | Ten CLIs |

As of December 2026 I could not find a second product that meets all seven.

One difference gets little mention: LoopForge exposes both an HTTP API and an MCP API, so other agents can orchestrate it in return; most competitors only offer an entry point where a person or an IDE drives the agent.<sup>13</sup>

The official site gives a LOOP you can read straight off. The built-in bug-fix flow has six steps, each handing over one file: requirement shaping by CodeBuddy into `requirement.md`, design by Codex into `design.md`, implementation by Claude Code handing over `patch.diff`, independent review writing a further `review.md`, the test step running `go test ./...`, and finally manual acceptance. Four roles, three CLIs, four documents, one manual gate, each in its place inside a single process.<sup>4</sup>

## 2. Switching executor, process untouched

Tencent describes LoopForge's structure as five layers.<sup>7</sup> Taken apart, each layer owns something the others do not.

| Layer | What it owns | What you touch to change it |
| --- | --- | --- |
| Job-role layer | Responsibilities, standards, skills, objective verification gates | The role definition and its prompt |
| SOP process layer | Node dependencies, parallel branches, routing failures back | The flow graph and node parameters |
| Execution engine layer | Switching CLI and model tier | The executor allowlist and the model catalogue |
| Runtime environment layer | Containers, sandboxes, your own machines | The sandbox profile and the execution host |
| Delivery contract layer | What passes upstream and downstream, which versions are kept | The artefact contract and the acceptance rules |

The value of the layering is that changes stay local. A third-party breakdown puts it most plainly: swapping the tool touches only layer three, swapping the environment touches only layer four, adjusting a role's standards touches only layer one.<sup>9</sup> Another breakdown says the same thing in different words: change the model and the process stays, change the process and the roles stay, change the machine and the tasks stay.<sup>51</sup>

The seams between the layers are designed too. Layer three passes the executor allowlist and the model catalogue downwards, and passes "who gets the baton, what comes out, whether it counts as passed" upwards. The node dependencies, parallel branches and failure routing that layer two owns all live in the flow graph, independent of whichever CLI runs inside it. Layer five owns what crosses the boundary and which versions are kept, and that decides whether one run's artefacts can be checked by the next node.

One detail I like a lot. Each node loads only the standards and skills for its own role, and it automatically blocks the messy personal local config lying around in the repo.<sup>7</sup> The worst consistency killers in a team are scattered `.cursorrules` files, personal hooks and local scripts, because they make the same role behave differently in different people's hands.

The execution engine layer goes a few steps further. `AGENTFLOW_MANAGED_CLI_ROOT` together with `AGENTFLOW_MANAGED_CLIS` can name a set of CLIs that update themselves every day; the update checks npm package integrity with SRI, and Antigravity is checked against SHA512 from the official manifest. Cursor has no content check, only TLS.<sup>16</sup> In other words the platform catches the fact that tools change on their own before it bites.

Adding an eleventh executor has a published blueprint. The author of issue #954 lists the full chain: the allowlist is `AgentCLIExecutorKinds` in `internal/domain/agent.go`, the model catalogue is `executorModelCatalogs()` in `internal/httpapi/executor_models.go`.

Command assembly and event-stream parsing sit in `internal/runtime/provider_agentcli.go` and `agent_cli_stream.go`, the approval hook adapter is `internal/runtime/conversation_approval.go`, execution host detection is `internal/runner/detect.go`, plus the front-end i18n.<sup>20</sup>

Copy the `AgentCLIZCode` set: a provider, a credential writer, a stream adapter and i18n. No new architecture needed.

The four built-in LOOPs (backend, front-end, bug fix, product plan) are read-only blueprints maintained by the platform. Copying one into a project makes it editable, and the copy also creates the roles the template references in the target project and rewrites `agentId`.<sup>13</sup> A template can also declare runtime dependencies such as `gongfeng-git-token` and `tapd-mcp`, and the platform runs a dependency pre-check before the copy.

Cross-project sharing goes through the `generic_templates` table: the template's `projectId` is empty and `payload.generic=true`, so every project can see it, read it and copy it.<sup>13</sup> This design runs opposite to the one in the earlier post on this site, [Code got 4× faster, the team only got 10% faster](/2026/11/25/agent-direction-workflow.html): there a person hands work to an agent, here agents orchestrate agents.

## 3. Being done comes down to three kinds of evidence

This is the sharpest difference between LoopForge and its competitors. Other products make "done" a single boolean. LoopForge splits it into three independent kinds of evidence.

| Evidence type | Who produces it | What it blocks |
| --- | --- | --- |
| command | A script node runs one command and checks the exit code | Code that will not compile, failing unit tests |
| manual | A person signs off | Irreversible merges and releases |
| mr | The platform asks the host to check the tip the PR points at | A PR whose content no longer matches the version that was just verified |

The mr gate arrived in v0.4.0.<sup>2</sup> The first two types are common. The third one is rare, and what it blocks is a PR that was opened while the code no longer matches the version that was just verified.

A failure has four destinations: loop retries on the same node, reject sends the work back to a named node, fail ends the whole process, human hands over to a person.<sup>2</sup> The fields you can set on a node include `maxAttempts`, `maxReworks`, `retryStrategy`, `carryOver` and `rejectTo`.<sup>10</sup>

At the API level this is a hard-coded structure. A process definition has `nodes` and `edges`, edges carry conditions like `when: success`, node types come in three kinds (agent, script and approval), and script nodes come in two languages, shell and python.<sup>13</sup> Command nodes from the early versions migrate automatically into shell script nodes when the definition is saved. That kind of compatibility detail tells you how often the thing has actually been used.

The categories LoopForge uses for evidence are a separate scheme from the three gate types, and they point at the same thing. A regression set in Discussions sorts evidence into three kinds: the run trace, test and acceptance evidence, and the project's run database.<sup>21</sup> The first tells you which step the process reached, the second tells you whether the result is right, the third tells you what the project turned into during that run. With all three in hand the word "done" holds up.

The inner ring is the gate that comes with the node: compilation, unit tests, the kind of objective check a lint rule makes. If one fails, the node does not let the work through, so the Agent fixes it on the spot with the real error in hand, and retries have a ceiling. There is a demo on the official site where `npm run test:e2e` exits 1, two of fourteen cases fail, the error context gets routed back to the "interface implementation" node, and the second attempt comes out 14/14 passed.<sup>4</sup>

Where to keep a human in the loop, a third-party breakdown gives a standard I would copy straight into a design document: the criterion is whether a mistake here can be undone cheaply.<sup>11</sup> If the Agent widens the scope on its own, everything downstream runs on a wrong premise, so the design review needs a person. Merging and releasing are irreversible, so a person is required there. Credentials, permissions and production data migrations are hard to roll back and should never be handed to an Agent at all. Writing code, running tests and reformatting can be redone, so they do not need a gate each.

The three-way split has converged across the industry in 2026: what a command can decide goes to a script, what needs understanding and whose output can be checked goes to an Agent, and what is irreversible goes to a person's signature. LoopForge makes it a configuration item.

Applied to your own process, the gates can be ordered like this: every step's exit-code check becomes a command node, rerun each time the code changes; the step that needs human judgement becomes a manual node; once the code reaches the host you add an mr node to check the tip. All three gate types stack on the same process, and the order you stack them in runs from low risk to high.

## 4. The process is frozen while it runs

Changing a process easily contaminates deliveries that are already running. You change three steps in the morning, look at yesterday's pipeline in the afternoon and find it running the new rules.

LoopForge handles it by freezing. SOP and LOOP versions are immutable, and the runtime freezes the sandbox profile, the artefact contract, the metric categories and the checkpoints, so changing the process does not touch deliveries in flight, and a retry can rebuild the environment as it was. The wording in the source is "frozen in the run JSON, never frozen in the catalogue definition".<sup>49</sup>

Version actions come with it. `publish` bumps the version, `clone` copies it into a draft, a revision conflict returns 409, and a LOOP with a running or waiting run, or one bound to an unclosed issue, cannot be deleted. Roles have version history too: `GET /api/agents/{id}/revisions` lists it, `POST .../restore` rolls back.<sup>13</sup>

Jiang Lu from Tencent's lightweight cloud puts it more concretely: each run pins the process version, nodes hand artefacts over through files and keep a snapshot of every attempt, and downstream checks the artefact version instead of trusting a natural-language retelling from the previous step.<sup>6</sup> She also said something I think should be written down: when the code changes, the old check report has to go stale, otherwise the old report cannot prove that the new version passed verification.

The workbench on the official site shows what that principle looks like in practice: once an improvement is written back a new version is generated, and the snapshot of the run in progress stays untouched.<sup>4</sup>

The demo also puts a "parallel 2" branch on screen, with the front-end plan and the interface design running at the same time; after a manual pause the code is edited online, and when the run resumes the change note is injected into the later nodes. The snapshot records the world as it was, and a change lands on the next run.

The maintainers later added a way to verify changes, in Discussions. Failed, human-corrected and stably passing tasks are turned into a versioned regression set with pinned inputs, code snapshots, environments and evaluation criteria; the candidate version and the current version run side by side in isolated sandboxes and are compared on three axes: delivery (tests, CI, artefacts, acceptance), process (tool failures, retries, human intervention) and resources (time, tokens, cost). Only after it passes offline does it go to a limited canary on real tasks; key gates and permission changes get human review, and any regression can be paused or rolled back at any time.<sup>21</sup>

The official example is concrete: one SOP kept skipping migration tests, the candidate version added the missing gate, the same batch of tasks ran again to see whether test coverage and extra human intervention had improved, and then it shipped as a canary.

An acceptance test in the repo takes this down to the assertion level: after manual approval it runs `sha256sum -c code.sha256` to verify the code was not modified, and it also requires every Agent node's `usage.totalTokens` to be greater than zero.<sup>14</sup> The precondition for auditability is a world that stands still while the run happens. That is written into the code.

## 5. A human is a node

Products in 2026 split three ways on how a person takes part.

One camp turns approval into a confirmation event on a tool call. Qoder's Cloud Agents emit an `agent.tool_use` event and the client replies with `user.tool_confirmation`; while one is pending the session shows `session.status_idle` with `stop_reason.type=requires_action`.<sup>22</sup> LangGraph and the OpenAI Agents SDK offer the same kind of primitive, with a HITL interrupt that stops the graph at a point to wait for input.<sup>23</sup>

Another camp keeps a person watching the same session throughout. GitHub Copilot's agent mode asks for confirmation on every terminal command by default,<sup>24</sup> which is the most extreme version of this camp. Devin 2.0 lets the plan be changed before execution; Cursor, Amazon Q, CodeBuddy, TRAE and ZCode confirm or pause before key operations, with the process structure unchanged.

A third camp takes the person off the loop entirely. GitLab's Code Review Flow runs on the customer's runner and its comments land in the PR review chain; Jules dispatches work the moment an issue is labelled, and a person only shows up at the PR stage.<sup>27</sup> This shape is being retired across the product lines: Jules went read-only on 11 November and stops on 31 December, with the official reason being that investment in agentic coding is being consolidated into Antigravity.<sup>29</sup>

LoopForge offers a fourth option: a person is a node. The LOOP graph can hold a manual gate, approval requests land in an inbox called "Needs review", and the person has four actions to pick from: approve, pass, reject, retry. A reject can carry a targetId to roll back to a named node and can attach a reason; a request on a run bound to an issue that is closed or locked comes back as 409.<sup>15</sup>

The chat side has its own three-level approval scheme. Full permissions execute directly. "Approve for me" starts a separate review model in the background to assess the risk of the operation and the authorisation intent of whoever asked; the review gets a 60-second budget, each hook waits at most 10 seconds, a timeout returns pending and the polling continues, and a review that rejects, is unavailable or times out rejects the action outright, with the Agent receiving "the operation was not executed, do not retry it another way". "Request approval" puts an external write card in the conversation; only the person who spoke in that turn can approve it, it is valid for that request only, and waiting more than 9 minutes rejects it automatically.<sup>15</sup>

The table that detects external writes is fairly thorough: `git push`, the write methods of `gh`, `gh api` with `-f/-F/--input`, `curl` with `-X POST/PUT/PATCH/DELETE` or `-d/-F/--json`, `npm/pnpm/yarn/bun/poetry/cargo publish`, `twine upload`, `gem push`, `docker/podman push`, `kubectl apply/delete`, `helm install/upgrade`, `terraform apply/destroy`. The detection looks at the `command/cmd/args/script` fields in the tool input and ignores the tool name.<sup>15</sup>

The official docs draw the line themselves: "this is a guardrail against misoperation, not a security boundary", and a script that reaches the network on its own is not detected.<sup>15</sup> I would copy that sentence verbatim into any team document that uses this.

On the collaboration side it made a trade-off too. The team discussed dropping the multi-bot group chat: messages flood the screen, contexts contaminate each other, and write permissions held by several people get pulled off course by one offhand remark from someone else. It went with one shared session, one Main Bot window and one cloud workspace, where a different member picking up the thread continues the same context automatically.<sup>5</sup>

### Roles and people

The other side of the mechanism deserves a paragraph of its own.

Jiang Lu put it this way: "role boundaries open up, but responsibility boundaries have to get clearer. Who does the work can change; who answers for the result cannot."<sup>6</sup> The example they give: a product colleague removes a parameter, it runs fine locally, and it breaks the logic on other pages, which surfaces only when a front-end engineer compares the test against expectations. The fix is to write the professional experience into Skills, checklists and review rules, and to pin responsibility on a module owner.

The role setup of a LOOP in LoopForge is exactly those names: "architect", "front-end", "back-end", "test", plus the standards and gates that belong to each.<sup>7</sup> Once this structure runs, what gets taken over is the task. Writing code, running tests, reformatting go to the Agent, and the person steps back to owning the result.

Two separate things need to be kept apart here. A role disappearing and a person disappearing are different events. A platform launch sends no layoff notice. Once a role's delivery can be taken over reliably by the process, the need to hire for that role falls. That is contraction at the level of roles.

The people remain and take on different work: whoever signs has to judge whether the evidence the gate produced is good enough, and when a person no longer reads the code, the test moves from "can I understand this" to "do I believe this evidence". That bar is higher than reading code.

Another line of Jiang Lu's is more practical: "put people in the right place first, rather than rushing to take people out."<sup>6</sup> A person's focus moves from pushing each step along to setting goals, watching the process, handling exceptions and answering for the result. The industry calls the first human-in-the-loop and the second human-on-the-loop.

The earlier post on this site, [Is the Frontend Job Disappearing? This Time, Maybe It Isn't Crying Wolf](/2026/11/17/ai-frontend-role-evolution.html), unpacks how a job title gets taken away step by step. Tools like LoopForge work a layer further back: they change who carries the work.

## 6. Self-evolution is kept in a cage

Almost every multi-agent project talks about self-evolution. The real difference lies in what it allows to change.

LoopForge's self-evolution has two rings. The inner ring is the gate inside the node: objective checks that fail block the run, the Agent heals on the spot with the error in hand, and retries are capped. The outer ring is a review engine that walks back over the trajectory of the whole chain and produces a health score from 0 to 100 plus a "prescription"; once a person approves it, one click applies it and generates a new version.<sup>2</sup>

A review result looks like this: the first run needed two reworks and scored 55; after the prescription added a gate, the second run passed first time and scored 96.<sup>7</sup>

A third party reading the source gives a more precise account of the implementation. The score is a weighted sum of six items: control-flow health 25, time and waiting 20, tool waste 20, token efficiency 15, error recovery 10, delivery completeness 10, with a pass mark of 70. The server recomputes the total with integer arithmetic and ignores any score the model reports about itself.<sup>10</sup>

A prescription can land in only four kinds of action: change a node's retry ceiling, rework ceiling, failure routing or retry strategy; add a gate to a role; delete a gate; append text to the end of a role's standards or the task prompt. The prompt explicitly forbids rewriting a whole SOP or role, changing edges, or deleting nodes.<sup>10</sup>

A Tencent Cloud article names this kind of prescription in three phrases: evolve the process topology, accumulate foolproof memory, tighten the acceptance checkpoints.<sup>7</sup>

The workbench on the official site shows what a prescription looks like in practice. The retry ceiling goes from 3 to 2 and a failure routes straight back to the design node; the developer role's standards get one more line appended, "convert everything to the user's time zone before export"; and a new verification gate requires the time-zone cases to cover both UTC and +08:00.<sup>4</sup> All three examples land inside those four kinds of action, and the flow graph is not touched at all.

The topology cannot be changed. That is the cage.

v0.4.3 also gave it a workbench. A team can review asset proposals, replay real runs, do canary changes, then publish or roll back a version. What changes is the asset; the live pipeline keeps running as before.<sup>19</sup>

Other projects from the same period went a different way. ChatDev describes itself as having evolved from a multi-agent system specialised in software development into a general-purpose multi-agent orchestration platform, and 2.0 widened the node types to Agent/Python/Human/Subgraph/Passthrough/Literal/Loop Counter.<sup>39</sup>

Flowise gives the reason in its sunset announcement: developers increasingly rely on new coding agents such as Claude Code and OpenClaw, and rigid low-code workflows hit a complexity wall fast; the repository was archived on 13 August and reached end of life on 31 August.<sup>40</sup>

MetaGPT's main line stopped at its last commit on 21 January 2026, and its commercial product MGX was renamed Atoms in January 2026.<sup>41</sup>

Vibe Kanban was once the closest in shape to LoopForge, with board-driven work, one branch per workspace, inline diff comments, PRs and merges. Its parent company posted a shutdown notice on 10 April, with the reason that the overwhelming majority of users were free users and no business model could be found.<sup>42</sup>

| Who | What can change | The cost |
| --- | --- | --- |
| LoopForge | Four scalars, gates added and removed, prompt appends | The topology stays put |
| ChatDev 2.0 | The whole graph structure is open | Code execution is off by default, and the official comment says "this is not a sandbox" |
| MetaGPT, Vibe Kanban | No process asset that can evolve | The main line stalls, the project shuts down |

Projects that put a cage on the Agent keep running. Projects that hand the architecture to an Agent to change tend to stop updating within a year.

One study puts it more coldly. DeepSeek's Super-agent ran an ablation: when prompts alone tell an Agent to delegate subtasks on its own, complex long-tail tasks make it collapse back into doing the work itself.<sup>48</sup> Once self-evolution lands in engineering, what can change is those four scalars plus the gates and the tail of the prompt. The topology belongs to whoever writes the process.

## 7. Its neighbours sit in other boxes

The FAQ in LoopForge's README names three comparison targets: Dify, n8n and Flowise. All three are picked badly.

Flowise is already at end of life, and the README still writes it up as a live competitor. AutoGen has been archived too, with an official statement that it will no longer provide bug fixes, security fixes, new features or support, and new users should start with Microsoft Agent Framework.<sup>43</sup> The direct reference points for the two lines that actually matter, "multi-role SOP" and "orchestration primitives" (MetaGPT, ChatDev, CrewAI, LangGraph), appear nowhere in the README or the docs.

A more accurate description: general-purpose platforms do have sandboxes and approvals, they just do not treat code delivery as their unit of meaning.

| Category | Representative | The missing piece |
| --- | --- | --- |
| General workflow platforms | Dify, n8n, Coze Studio | The repo stops at an API call |
| Multi-agent development frameworks | MetaGPT, ChatDev, CrewAI, LangGraph | The deliverable stops at documents and a new repo |
| Commercial coding agents | Devin, Cursor, Copilot, GitLab Duo | The control plane defaults to the vendor's side |
| Open-source self-hosted coding agents | OpenHands, Cline, goose, kandev | The process is mostly a tool-level popup |

The new Agent node in Dify is a full worker, and the official description gives it its own capabilities and sandbox: it can run commands, install software and read and write files.<sup>35</sup> Its GitHub integration has four read-only tools, the plugin description says every tool reads public data only, and Pull Requests are automatically filtered out.

Someone opened a PR to connect Dify to the GitHub workflow; the maintainer closed it and said the feature was not planned. That PR's own description lists "create a Pull Request from the Dify interface" as a future item. Another user asked how to hook up GitLab to fix bugs, and the maintainer suggested importing your own code files into a self-hosted Dify and doing RAG over them.<sup>36</sup> The official boundary for that sandbox is stated there too: "the Agent runtime is not intended to provide a hardened security boundary".

n8n's GitHub node merged the full Pull Request resource on 19 June 2026: create, update, close, reopen, comment, diff, patch and merge are all there.<sup>37</sup> It is an ordinary API node. There is no implementer role inside, no code gate, and no "delivery means the tests passed" layer of meaning; the code node also runs inside n8n's own process, with no repo-level sandbox.

The more telling signal at n8n is that the direction has flipped. Someone opened a PR to make the n8n agent support the harnesses of Claude Code and Codex, touching 5,312 lines across 74 files; its state is closed and draft, and the author wrote "still a draft for architecture, product, and security review" at the end of the description.<sup>37</sup>

At the same time n8n published `n8n-io/skills`, which lets Claude Code, Codex, OpenCode and Antigravity create and edit workflows through n8n's MCP.<sup>38</sup> Coding agents are now the ones orchestrating n8n.

The real neighbours sit in a different box. OpenHands, renamed Agent Canvas, says it can run OpenHands, Claude Code, Codex, Gemini, Pi, OpenCode or any ACP-compatible agent, and its Automations connect to Slack, GitHub and Linear triggered by cron or webhook.<sup>44</sup>

The official sandbox example in the OpenAI Agents SDK takes a git repository directly as the workspace: `Manifest(entries={"repo": GitRepo(repo="openai/openai-agents-python", ref="main")})`.<sup>23</sup> Checking out a repo inside a container is no longer unusual; the gate semantics are.

Following that thread, several commercial products come close in their own ways. GitLab Duo Agent Platform's Code Review Flow runs as a CI/CD job on the customer's runner; on the Self-Managed side 18.8 only went GA on 15 January 2026.<sup>28</sup> Credits are priced at 1 Credit = $1, and Code Review Flow has a flat $0.25 per review.<sup>52</sup>

Factory Droid's Private tier can put the sandbox inside the customer's VPC, though the control plane stays hosted by default. Cursor is the only one offering a path where the customer runs the execution hardware, with `env.type` accepting `machine` in the `create-agent` API, and no canvas and no approval nodes.<sup>31</sup> Copilot explicitly does not support GitHub Enterprise Server.<sup>25</sup>

The lifecycle of a product line is part of the choice too. The technical preview of Copilot Workspace ended on 30 May 2025, and the matching roadmap entry was closed in January 2026.<sup>26</sup> Amazon Q Developer's front page announces that support for the Q Developer IDE plugin ends on 30 April 2027, with a recommendation to migrate to Kiro.<sup>30</sup> LoopForge's own README marks Local as deprecated as well.

The open-source self-hosted side is being reshuffled too. Roo Code shut down its extension on 15 May and archived the repository; Continue was acquired by Cursor and its README says it is no longer maintained; Aider has had zero commits since 22 May; SWE-agent moved to maintenance-only; OpenCode keeps Workspaces, member management and budgets inside its hosted Console; and Cline keeps SSO, RBAC, OpenTelemetry, cost breakdown and audit logs in Cline Enterprise.<sup>45</sup>

The projects that actually put Docker sandboxes on the main path and make human approval a node in the process are mostly the small ones that appeared in 2026: kandev (AGPL-3.0), Cezar, operator, SuperPlane, Fabro, approving.<sup>46</sup> approving has zero stars, and its author is the same person behind LoopForge; it is a state machine plus an approval gate plus a Docker sandbox.

On sandboxing, LoopForge is not much stronger than its peers. The open-source OpenHands Local Backend has no isolated sandbox, and its Helm page states plainly that the app is unauthenticated, single-tenant, has no RBAC and no tenant isolation; Codebuff's official documentation admits the agent code is not sandboxed, "a line of trust rather than isolation".<sup>44</sup><sup>47</sup>

## 8. What you can take away

Spread the features out and LoopForge does roughly five kinds of work for you.

**Turn your delivery method into a reusable asset.** A LOOP can be published as a version, cloned into a draft, and cannot be deleted once it has run; roles carry version history and rollback; rules and skills can be shared across projects; the four built-in LOOPs are read-only blueprints, and copying one into a project brings a whole set of roles with it.<sup>13</sup>

**Turn the delivery process into a ledger you can audit.** Status tracking from requirement to run to PR, the artefacts and logs of every Agent node, token cost calculated at published list prices (this number is not the amount on your invoice), and efficiency reports you can export as static HTML/SVG.<sup>18</sup>

**Turn the gates into checks that go red.** Exit-code checks, PR tip verification, a person's signature, four-way failure routing. Covered earlier.

**Line up multi-role collaboration as one pipeline.** A three-layer structure of main and copilot, human ↔ Main Bot ↔ LOOP node, with three ways for a human to take over: pause and step in (edit files, run commands), resume and continue (hand the downstream nodes a change note), or take over outright (stop the pipeline; after the edits the Main Bot pushes the branch or updates the MR).<sup>7</sup> On top of that come AI scheduled tasks, a shared task marketplace, and IM channels for Feishu, DingTalk and WeCom.

**Turn access gates and cost into configuration.** The MCP server binds a token per actor, takes the model and Base URL from the requirement owner's personal settings, and the sandbox can ship its own Dockerfile, cap CPU and memory, run in privileged mode, and hang on shared execution machines.

| What you want | The LoopForge equivalent | Typical misuse |
| --- | --- | --- |
| Swap out a coding agent | Ten executors plus the execution engine layer | Hard-coding a CLI name into the process |
| Make "done" checkable by someone | Three gate types plus run snapshots | Announcing it in the chat and moving on |
| Bring a human in only for exceptions | A manual gate plus the Needs review inbox | A confirmation popup on every step |
| Keep moving when nobody is around | Scheduled tasks plus the shared task marketplace | Using it as a plain cron script |

The official numbers on the benefit side: more than 20 business lines running internally, over 200 requirements and routine tickets delivered automatically per month; the AICon talk page gives 836 MRs merged in total, a 7.8× rise in daily throughput, a 54.8% first-pass rate, and a 95.4% final success rate after gate rejections and Agent reworks.<sup>8</sup>

How you measure progress matters too. Jiang Lu splits progress into four measures: the process finishing, an MR being raised, code being merged, and business acceptance passing. Mixed into one number, they overestimate the deliveries that really finished.<sup>6</sup> Count them separately and you can see which segment is stuck.

The floor on quality rests on the gates. Inside Tencent the practice is five gates, picked according to the risk of the change: unit tests and incremental coverage, defect mining on the diff, cross-review with models of different families, a three-minute branch environment plus E2E, and a product experience walkthrough.<sup>8</sup> The official explanation for the low first-pass rate is blunt: the root cause is upstream requirement quality, and a requirements-clarification gate at the front beats adding concurrency.<sup>8</sup>

The process can also extend past delivery. After log, K8s and slow-SQL inspection, clustering produces a ticket, the fix runs through the same SOP and produces an MR, a test report and a root-cause report, and a person confirms the merge at the end; access is read-only by default, and ticket creation has a threshold to filter out alert noise.<sup>6</sup>

All these numbers are vendor self-reported. There is no public dataset and no control group, and other vendors' efficiency numbers use different bases, so they cannot be ranked side by side. Even so the 54.8% first-pass rate is useful in the other direction: a first-time pass is out of reach today, so the money goes on the rework path.

For getting started, I would take this order.

Turn off self-registration (`AGENTFLOW_ALLOW_SIGNUP=false`) and put HTTPS in front. Bind the project to a single test repository to start; the GitHub OAuth app asks for the `repo` scope, and if you care about least privilege use a machine account or a fine-grained PAT. Pick the built-in `generic-docker` sandbox and mount the workspace at `/workspace`. Configure the executors and keys in personal settings, and the run takes the owner's credentials at run time.

Then run the demo LOOP that needs no key: scripts and manual approval only, no model calls at all. The repo ships that no-API-key path so you can confirm the deployment works before anything else. Copy a built-in LOOP last, and edit from there.<sup>11</sup>

One more minimal recommendation is worth pulling out on its own: pin the executor and the model tier for each role, every time.<sup>11</sup> Without that, when a retry fails you cannot tell whether the code changed or the model changed.

## 9. Pitfalls and limits

This section is for people about to put this into production.

The platform starts sandboxes through the host's Docker socket, which amounts to holding control of the host daemon. The official docs state the scope of use themselves: it suits trusted teams only and is not an isolation boundary for untrusted multi-tenant use.<sup>1</sup> It listens on all network interfaces by default, the first registered account becomes the administrator, and team members can register themselves. The default logged-in user can read the project data of the whole instance.

Repository content is itself executable. Hooks in `AGENTS.md`, `CLAUDE.md` and `.claude/settings.json`, plus `.mcp.json`, can all start commands or MCP servers inside the sandbox. Bind trusted repositories only.<sup>11</sup>

The credential handling is comparatively careful. Every run gets a private HOME in which the model and MCP configuration is generated, using the requirement owner's personal key and Base URL; GitHub credentials go through `GIT_ASKPASS` and answer only for https://github.com with an x-access-token, and there is a GH_TOKEN as well; SSH keys are bound per host:port; the platform's own tokens are not passed into the sandbox, and tokens are masked in tool results and replies.<sup>1</sup>

The hosted version goes further: the gateway injects repository credentials temporarily per identity, wipes them when the task ends, and the model never touches a plaintext key.<sup>5</sup> A script node can use `credentialEnv` to map variable names to credential types, and if the owner has not saved the credential the node fails before it starts, with the secret appearing in no flow definition, node configuration or log.<sup>11</sup>

There is a native sandbox mode as well as a Docker one. The native mode uses bwrap on Linux and seatbelt on macOS, and it calls the toolchain already installed on the host; the platform image in a Compose deployment ships no bwrap, and an unprivileged container cannot create namespaces, so in that case you go with the Docker sandbox.<sup>15</sup> macOS seatbelt has no per-process mount namespace, and HOME lands under the session root.

There are a few rough edges operationally. The public repository is a blood descendant of the internal main line: before open-sourcing, the team audited 1718 source files, 1466 kept as they were, 178 rewritten, 74 excluded and 58 added. The official docs also admit that the detailed source-sync record is maintained privately by the maintainers and does not ship with the public source.<sup>17</sup><sup>12</sup> The long-term supply depends on the pace of the internal main line.

v0.4.3 is a breaking release: the `local` sandbox type is gone, the `/api/dockerfiles` and `/api/environments` endpoints are gone, sandboxes take an inline Dockerfile, and upgrading means running `migrations/041_native_sandbox_inline_assets.sql` by hand; `./start.sh pull` backs up and then migrates automatically.<sup>2</sup>

The executor catalogue is read-only. `GET /api/executors` returns the list of built-in CLIs, and the API allows neither adding nor changing entries; adding an executor means changing the source and going through the issue backlog.<sup>13</sup>

A self-hosted deployment can also trip over CLI mounting: the logic that installs general agent CLIs on demand assumes the sandbox image is exactly the built-in image, and once your Dockerfile differs it falls back to a self-built image where the CLI is missing from PATH and the node exits with status 127.<sup>16</sup>

Every vendor has topology limits. Qoder is explicit that only a Coordinator can create child threads: a session holds at most 25 unarchived threads, an ordinary Agent is capped at 20 plus one Advisor, and parallel sub-agents share the same Environment and filesystem. LoopForge's roles are bound by the filesystem boundary inside the sandbox in the same way, and the README offers no cross-role directory isolation.<sup>22</sup>

The licence is worth a look too. Among this group of self-hosted projects, kandev, opcode and CloudCLI are AGPL-3.0; the LICENSE files of Paseo and SuperPlane are modified Apache 2.0 (Definition 9 was replaced), which makes them source-available; Crush uses FSL-1.1, which forbids competitors in plain text and only turns into Apache-2.0 after two years.<sup>46</sup> LoopForge's LICENSE text is MIT; GitHub shows it as "other" because the text carries a list of third-party components.

Last is how checkable the performance numbers are. There is no baseline behind these figures, and the zero-incidents claim is also an internal statistic.<sup>8</sup> Turned on your own team, the questions are concrete: how is the denominator of the first-pass rate defined, does a gate rejection count as a failure, and whose hours does the rework land on. Until those three are answered, the multiples a vendor hands you cannot serve as a baseline.

Self-hosting buys you control, and the price is running your own Docker host, applying your own migrations and trusting your own repositories.

## 10. The judgment is yours

Back to the defect ticket from the opening. The barrier to writing code has collapsed, and the cost of team delivery sits in three things: making it clear who owns the work, deciding whether it is done, and deciding where a failure goes back to. LoopForge turns those three from habits into versioned process objects.

Whether to add this layer, here are three criteria you can take away and use.

First, how many steps in your delivery process need a person's signature before they count as finished. Above three, an orchestration layer is worth putting in.

Second, whether your process has deliveries that cross repositories, roles and days. If it does not, a Markdown process document is enough.

Third, whether your code can leave the internal network. If it cannot, half the control you bought with self-hosting never arrives, and all you have done is maintain one more Docker host.

If you want to try, pick a delivery you have been running by hand for three months, draw it as six steps, and write down the input, the artefact, the deciding command and where a failure goes for each step. Once it is drawn you know which pieces are missing.

Here is Jiang Lu's version, and I am keeping it: the problems cluster at the two ends, while the encoding in the middle stays comparatively stable. One end is understanding the requirement, the other is verification and merge.<sup>6</sup> The segment a tool saves you is exactly the middle one, and the two ends keep needing people.

## Appendix A: key numbers

| Metric | Value | Basis | Source |
| --- | --- | --- | --- |
| MRs merged, cumulative | 836 | Vendor self-reported, counted on the conference talk page | <sup>8</sup> |
| Daily throughput increase | 7.8× | Same | <sup>8</sup> |
| First-pass rate | 54.8% | Same | <sup>8</sup> |
| Final success rate after rework | 95.4% | Same | <sup>8</sup> |
| Automatic deliveries per month | 200+ requirements and tickets | Vendor self-reported | <sup>6</sup> |
| Business lines running internally | 20+ | Vendor self-reported | <sup>6</sup> |
| Review score weights | Control flow 25 / duration 20 / tools 20 / Token 15 / recovery 10 / delivery 10 | Third party reading the source, pass mark 70 | <sup>10</sup> |
| Actions a prescription can apply | 4 kinds | Third party reading the source | <sup>10</sup> |
| Built-in executors | 10 CLIs | Official docs | <sup>1</sup> |
| Repository stars | 6337 | Repository-page snapshot, 2026-12-02 | <sup>1</sup> |
| Review model budget | 60 seconds, at most 10 seconds of waiting per hook | Official docs | <sup>15</sup> |
| Approval card timeout | Auto-reject after 9 minutes | Official docs | <sup>15</sup> |
| Devin billing unit | ACU $2.25 | Official pricing | <sup>50</sup> |
| Copilot computing unit | 1 AI credit = $0.01 | Official pricing | <sup>25</sup> |
| GitLab Code Review Flow | $0.25 per review, 1 Credit = $1 | Official pricing | <sup>52</sup> |
| CodeBuddy Enterprise | ¥198 SaaS / ¥316 private cloud, per person per month | Official pricing | <sup>33</sup> |
| TRAE Enterprise | ¥149 team / ¥259 flagship, per seat per month | Official pricing | <sup>34</sup> |
| Qoder Enterprise | ¥99 / ¥149 / ¥199 per seat per month | Official pricing | <sup>22</sup> |
| Cursor subscription | $8 to $200 per seat per month | Official pricing | <sup>32</sup> |

## Appendix B: terminology

| LoopForge | Common name | Difference |
| --- | --- | --- |
| LOOP | SOP, workflow, flow | A delivery process with versions and run snapshots |
| Role | agent, role, persona | A node with an executor, an input/output contract and gates |
| Gate | check, guard, policy | Three kinds of evidence, with its own inbox |
| Run | run, session, job | Bound to a requirement, with a frozen snapshot |
| Sandbox profile | environment, runner, container | Reusable configuration of image plus environment variables |
| Executor | model, engine, backend | Points at an external CLI; the platform hosts no model |

## Appendix C: self-check list

- Some steps in your delivery process rely on verbal confirmation to count as done.
- Your role prompts are scattered across personal machines and are not in version control.
- You have had the experience of a PR being opened while its content no longer matches the version that was just verified.
- Your rework path is decided ad hoc by people, with no fixed rule.
- You cannot find out how many tokens last month's requirements cost.
- Your code cannot leave the internal network, and you already have self-hosted infrastructure.

Three or more out of six, and an orchestration layer is worth trying.

## Appendix D: sourcing and how soft marketing was filtered

The official material cited here falls into three kinds: repository documentation and source, Tencent's public articles and conference talk pages, and third-party breakdowns. The performance numbers on official articles and talk pages are entirely vendor self-reported, with no third-party verification and no public dataset, and the body says so where they appear. The competitor pricing numbers come from each vendor's official pricing page, captured between November and December 2026.

Four items could not be verified a second time through official channels: the workspace upload events for ZCode collected by a third party, the pricing of Atoms (the renamed commercial product of MetaGPT), some of the ChatDev 1.0 source files, and MetaGPT's 46.67% on SWE-Bench Lite (from the closed-source MetaGPT X). The body cites none of these four.

Star counts and last commit dates for open-source projects all come from the repository snapshot of 2 December 2026. LoopForge shows two numbers, 6337 on the repository page and 6024 through the API; I took the repository-page one.

## References

The superscript numbers in the text map to the list below. Items marked "vendor self-reported" are numbers the company published itself; no third party has verified them.

- **[1]** Tencent (retrieved 2026-12-02) [LoopForge repository README and docs](https://github.com/Tencent/LoopForge)
- **[2]** Tencent (2026-11-26) [LoopForge v0.4.3 release notes and CHANGELOG](https://github.com/Tencent/LoopForge/releases)
- **[3]** Tencent (retrieved 2026-12-02) [LoopForge go.mod and Dockerfile](https://github.com/Tencent/LoopForge/blob/main/go.mod)
- **[4]** Tencent (retrieved 2026-12-02) [LoopForge official site and product demo](https://loopforge.cn/)
- **[5]** InfoQ China (Chinese, 2026-11-05) [When the coding agent enters the R&D team: we built and open-sourced the self-evolving R&D platform LoopForge](https://www.infoq.cn/article/qgaiwsgd9uwx2wgw0yfv)
- **[6]** InfoQ China (Chinese, 2026-11-18) [From "can write code" to "can deliver": Tencent lightweight cloud LoopForge cloud LOOP practice](https://www.infoq.cn/article/Ae5uw6m9wC2gj5QUCC36) — vendor self-reported
- **[7]** Tencent Cloud Developer Community (Chinese, 2026-11-09) [When the coding agent enters the R&D team: Tencent open-sources the cloud self-evolving R&D platform LoopForge](https://developer.cloud.tencent.com/article/2779233)
- **[8]** AICon Beijing 2026 (Chinese, 2026-11-09) [From "can write code" to "can deliver": Tencent lightweight cloud LoopForge multi-agent orchestration practice](https://aicon.infoq.cn/2026/beijing/presentation/7421) — vendor self-reported
- **[9]** CK Huang (Chinese, 2026-11-23) [From laptop-close disconnects to self-evolution: the five-step engineering evolution of Tencent's LoopForge](https://www.ckhuang.com/2026-11-23-loopforge-cloud-self-evolving-rd-platform/)
- **[10]** Wang Junjie (Chinese, 2026-11-17) [A deep breakdown of LoopForge](https://wangjunjian.com/posts/2026-11-17-loopforge-delivery-orchestration.html)
- **[11]** hifox (Chinese, 2026-11-23) [A breakdown of the LoopForge self-hosted coding agent SOP](https://hifox.com/blog/loopforge-self-hosted-coding-agent-sop/)
- **[12]** Research (Chinese, 2026-11-09) [LoopForge comprehensive research report](https://blog.michealwayne.cn/2026/11/09/ai/【调研】LoopForge_综合总报告/)
- **[13]** Tencent (retrieved 2026-12-02) [LoopForge orchestration API docs](https://github.com/Tencent/LoopForge/blob/main/docs/api/orchestration.md)
- **[14]** Tencent (retrieved 2026-12-02) [LoopForge delivery model acceptance tests](https://github.com/Tencent/LoopForge/blob/main/e2e/api/45-delivery-model.test.mjs)
- **[15]** Tencent (retrieved 2026-12-02) [LoopForge native CLI and approval docs](https://github.com/Tencent/LoopForge/blob/main/docs/conversation-native-cli.md)
- **[16]** Tencent (retrieved 2026-12-02) [LoopForge deployment docs](https://github.com/Tencent/LoopForge/blob/main/docs/deployment.md)
- **[17]** Tencent (retrieved 2026-12-02) [LoopForge open-source scope notes](https://github.com/Tencent/LoopForge/blob/main/docs/open-source-scope.md)
- **[18]** Tencent (retrieved 2026-12-02) [LoopForge token pricing and accounting docs](https://github.com/Tencent/LoopForge/blob/main/docs/token-pricing.md)
- **[19]** Tencent (retrieved 2026-12-02) [LoopForge RSI workbench docs](https://github.com/Tencent/LoopForge/blob/main/docs/rsi-workbench.md)
- **[20]** GitHub Issue (2026) [Tencent/LoopForge #954 natively support Hermes Agent as an executor](https://github.com/Tencent/LoopForge/issues/954)
- **[21]** GitHub Discussions (2026-11-19) [Tencent/LoopForge #1105 RSI Loop: engineering-grade RSI and trace evaluation](https://github.com/Tencent/LoopForge/discussions/1105)
- **[22]** Qoder (Chinese, retrieved 2026-12-02) [Qoder Cloud Agents and multi-agent docs](https://docs.qoder.cn/cloud-agents/overview)
- **[23]** OpenAI (retrieved 2026-12-02) [OpenAI Agents SDK sandbox concepts guide](https://openai.github.io/openai-agents-python/sandbox/guide/), [OpenAI Agents SDK human-in-the-loop guide](https://openai.github.io/openai-agents-python/human_in_the_loop/), [LangGraph interrupts docs](https://docs.langchain.com/oss/python/langgraph/interrupts)
- **[24]** GitHub Docs (retrieved 2026-12-02) [GitHub Copilot agent mode docs](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent)
- **[25]** GitHub Docs (retrieved 2026-12-02) [GitHub Copilot plans and limits](https://docs.github.com/en/copilot/get-started/plans)
- **[26]** GitHub Roadmap (closed 2026-01-23) [github/roadmap #1041 Copilot Workspace](https://github.com/github/roadmap/issues/1041)
- **[27]** GitLab (retrieved 2026-12-02) [GitLab Duo Agent Platform docs](https://docs.gitlab.com/user/duo_agent_platform/)
- **[28]** GitLab (2026-01-15) [GitLab 18.8 release notes: Duo Agent Platform goes GA](https://docs.gitlab.com/releases/18/gitlab-18-8-released/)
- **[29]** Google (2026-10-29) [Jules changelog](https://jules.google/docs/changelog/2026-10-29)
- **[30]** AWS (retrieved 2026-12-02) [Amazon Q Developer pricing and product pages](https://aws.amazon.com/q/developer/pricing/)
- **[31]** Cursor (retrieved 2026-12-02) [Cursor Cloud Agents docs](https://cursor.com/docs/cloud-agent)
- **[32]** Cursor (retrieved 2026-12-02) [Cursor pricing](https://cursor.com/pricing)
- **[33]** Tencent Cloud CodeBuddy (Chinese, retrieved 2026-12-02) [CodeBuddy pricing](https://www.codebuddy.cn/docs/ide/Account/pricing)
- **[34]** TRAE (Chinese, retrieved 2026-12-02) [TRAE pricing](https://trae.cn/pricing)
- **[35]** LangGenius (retrieved 2026-12-02) [Dify repository and docs](https://github.com/langgenius/dify)
- **[36]** LangGenius (2026) [Dify PR #31175 and issue #2167](https://github.com/langgenius/dify/issues/2167)
- **[37]** n8n (retrieved 2026-12-02) [n8n repository and GitHub node docs](https://github.com/n8n-io/n8n)
- **[38]** n8n (2026-04-20) [n8n-io/skills](https://github.com/n8n-io/skills)
- **[39]** OpenBMB (retrieved 2026-12-02) [ChatDev repository](https://github.com/OpenBMB/ChatDev)
- **[40]** Flowise (2026) [Flowise sunset announcement](https://flowiseai.com/sunset)
- **[41]** FoundationAgents (retrieved 2026-12-02) [MetaGPT repository](https://github.com/FoundationAgents/MetaGPT)
- **[42]** Bloop (2026-04-10) [Vibe Kanban shutdown announcement](https://vibekanban.com/blog/shutdown)
- **[43]** Microsoft (retrieved 2026-12-02) [AutoGen repository archive notice](https://github.com/microsoft/autogen)
- **[44]** All-Hands-AI (retrieved 2026-12-02) [OpenHands repository and Agent Canvas](https://github.com/All-Hands-AI/OpenHands)
- **[45]** Cline / OpenCode / goose (retrieved 2026-12-02) [Cline](https://github.com/cline/cline), [OpenCode](https://github.com/anomalyco/opencode), [goose](https://github.com/aaif-goose/goose)
- **[46]** kandev / Cezar / operator / SuperPlane / Fabro / approving / opcode / CloudCLI / Paseo / Crush (retrieved 2026-12-02) [kandev](https://github.com/kdlbs/kandev), [Cezar](https://github.com/open-mercato/cezar), [operator](https://github.com/iishyfishyy/operator-oss), [SuperPlane](https://github.com/superplanehq/superplane), [Fabro](https://github.com/fabro-sh/fabro), [approving](https://github.com/lukesky0919/approving), [opcode](https://github.com/winfunc/opcode), [CloudCLI](https://github.com/siteboon/claudecodeui), [Paseo](https://github.com/getpaseo/paseo), [Crush](https://github.com/charmbracelet/crush)
- **[47]** Codebuff (retrieved 2026-12-02) [Freebuff sandbox notes](https://github.com/CodebuffAI/freebuff)
- **[48]** DeepSeek (Chinese, 2026-11-03) [Exploring Super-agent Design: Towards a More Autonomous Agent System (full Chinese text)](https://vigenz.com/posts/deepseek-superagent-zh-full/), [dsh-superagent prototype repo](https://github.com/deepseek-ai/dsh-superagent-prototype)
- **[49]** Tencent (retrieved 2026-12-02) [LoopForge architecture docs](https://github.com/Tencent/LoopForge/blob/main/docs/architecture.md)
- **[50]** Cognition (retrieved 2026-12-02) [Devin pricing](https://devin.ai/pricing)
- **[51]** Cosolar (Chinese, 2026-11-23) [A breakdown of LoopForge](https://juejin.cn/post/7710761549636665379)
- **[52]** GitLab (2026-03-19) [Agentic Code Reviews at a flat $0.25 per review](https://about.gitlab.com/blog/agentic-code-reviews-with-flat-rate-pricing/)
