# LinkedIn 档案文案（English）

> 主简历 [README_eng.md](./README_eng.md) 的 LinkedIn 专用版：按 LinkedIn 的字段拆开，
> 每个字段标字数上限，可直接复制粘贴。跑 `make check-profile` 检查超限字段。
>
> 更新日期：2026-12-01。与主简历的差异：补上 2026-12 新发版的多引擎语音识别融合插件
> `dsh-asr-fusion`，npm 已发版插件由 4 个增加到 5 个。

## 1. 基础字段

| 字段 | 填什么 |
| --- | --- |
| First / Last name | Xiang / Wang |
| Location | Shanghai, China (Greater Shanghai Area) |
| Industry | Software Development |
| Custom URL | `linkedin.com/in/ramwin`（若被占，用 `xiang-wang-ramwin`；把这个 URL 同步回 GitHub 主页） |
| Profile photo | 与 GitHub 头像同一张，深色背景正装 |
| Open to work | 标题选：AI Engineer / Machine Learning Engineer / Software Engineer；地点 Shanghai, Open to remote |
| Languages | Chinese (Native or bilingual), English (Professional working proficiency) |

## 2. Headline

字段上限 220 字符。前 60 字符会出现在搜索结果和评论里，所以关键词放最前面。

<!-- field: headline | limit: 220 -->
Agent R&D Engineer | Multi-agent platform design, agent evaluation & versioning, human-in-the-loop review | 11+ yrs Python/Django distributed systems | 5 DSH plugins on npm
<!-- /field -->

## 3. About

字段上限 2,600 字符。第一人称，前 2 行是折叠前唯一可见的部分。

<!-- field: about | limit: 2600 -->
I build agent systems that can be measured, versioned and rolled back — and I write the tooling I need myself.

**Now.** Since September 2026 I have been designing a multi-agent testing platform at Huawei. It only accepts, never provisions: seven stages (requirement understanding → case generation → case review → script generation → execution → verdict → report) pass only structured contracts between them, so swapping a model or an implementation never breaks its neighbours. Every AI stage carries a golden evaluation set with pass criteria (contract compliance, diff size, defect interception rate, cost per task), and failed samples are clustered and fed back as new cases. One agent version = six behaviour factors + evaluation-set coordinates, with manifest, quality gates, gradual rollout and rollback. Critical verdicts keep a human review entry point; model and human conclusions are booked separately for attribution.

**Shipped, not just designed.** DSH (DeepSeek Harness, a coding-agent host in the Claude Code family) is my daily driver; when something is missing I write the plugin. Five packages are on npm: workspace session status, turn-finish reminder, merged-branch cleaner, repo-maintenance skill package, and a multi-engine speech-recognition fusion plugin that lifts technical-term retention from 61% to 87% and cuts Chinese CER from 24.5% to 6.8% on my own 23-term benchmark. Each ships browser-free unit tests and goes source → test → npm release → marketplace PR.

**The base underneath.** 11+ years of Python/Django and distributed systems: ten-million-scale test cases filtered by any condition and dispatched across 1,000+ execution machines; 100M+ CPU/SoC instruction log lines analysed per run; 100GB+ single-run logs parsed with a custom file format and multi-process chunked reading; TB-level tick data cross-validated across brokers; 99.99% availability delivered with containerisation, Nginx gradual routing and Redis clusters. Earlier: a 40-million-scale matching and recommendation queue, and a Solana market-data system at 1,000+ QPS WebSocket push.

**In public.** 50+ upstream PRs, 42 packages on PyPI, Stack Overflow 6.4k reputation, and a technical notes site on agent engineering, context engineering, DAG orchestration and model routing:

https://linux-reference.ramwin.com

Looking for AI Agent, LLM application, agent evaluation/platform or AI full-stack roles where quality must be measurable, not just demoable.
<!-- /field -->

## 4. Experience

在 Huawei 拆成 4 段（同一家公司多职位是 LinkedIn 的正常用法，也让时间线没有空洞），
每段 description 上限 2,000 字符，title 上限 100 字符。

### Huawei Technologies (Shanghai) · 2021.07 – Present

<!-- field: exp-huawei-agent | limit: 2000 -->
**System Designer · AI Agent & Test Intelligence** (2026.09 – Present)

Design lead of a multi-agent testing platform on the acceptance side: the platform measures an agent's capability boundary instead of being yet another agent builder.

- Seven-stage pipeline — requirement understanding, case generation, case review, script generation, execution, verdict, report. Stages exchange only structured contracts, so any stage can swap its model or implementation without touching its neighbours.
- Golden evaluation sets per AI stage: contract compliance, diff size, defect interception rate, cost per task. Prompts, models and parameters only change after the set is re-run.
- Failure feedback loop: failed samples are clustered into new cases and evaluation assets, so the platform gets sharper with use instead of drifting.
- Agent versioning: one agent version = six behaviour factors + evaluation-set coordinates, with manifest, quality gates, gradual rollout and rollback.
- Human in the loop: manual review entry points on critical verdicts; model and human conclusions are booked separately for attribution.
- Design and companion articles published as an open knowledge base, cross-checked point by point against external models, with unverified claims kept on a separate "pending evidence" list.
<!-- /field -->

<!-- field: exp-huawei-soc | limit: 2000 -->
**System Designer · SoC Performance & Power Optimisation** (2025.04 – 2026.08)

- Estimated the performance and power gains of base-station SoC optimisation options from simulation logs, and compared the options against each other so the trade-off could be argued with numbers instead of intuition.
- Built the comparison method for simulation-derived projections: same workload, same accounting, side-by-side deltas.
<!-- /field -->

<!-- field: exp-huawei-lte | limit: 2000 -->
**Project Lead & Full-stack Owner · LTE 4G Test System** (2022.12 – 2025.04 · led 6 engineers)

- Connected test-case design, strategy planning and execution into one flow, with unified APIs and an adaptation layer for other subsystems. Ten-million-scale cases filtered by any condition and dispatched in several matching modes.
- Millions of tasks scheduled in batches across 1,000+ execution machines, with upgrade-path and execution-flow planning; everything leaves a trace, so every bug can be replayed against its task and logs.
- Containerisation + Nginx gradual routing + Redis cluster + company ops standards for 99.99% availability.
<!-- /field -->

<!-- field: exp-huawei-perf | limit: 2000 -->
**System Architect & Project Lead · LTE Performance Monitoring Platform** (2021.07 – 2022.12)

- Fully automated daily performance testing, archiving and comparison; analysed 100M+ CPU/SoC instruction log lines to infer CPU behaviour and locate performance deltas.
- Hard problem one — a very long pipeline (request VM → mount disk → sync a 50+GB repo → build → dispatch → collect → analyse) used by hundreds of concurrent users, with per-task stall localisation. Solved with shared-disk locking, per-commit artefact caching and task-level resume.
- Hard problem two — 100GB+ logs per run. A custom file format plus multi-process chunked parsing (each process loads only local structures) brought parse time into an acceptable range.
<!-- /field -->

### Ruitian Investment Management · 2020.04 – 2021.07

<!-- field: exp-ruitian | limit: 2000 -->
**Full Stack Engineer**

- Cleaning, validation and analysis of multi-broker tick and price data at TB level, cross-validated between sources.
- Designed three internal frameworks: a batch task framework (Ceph + Redis, parallelised on the company K8s), a pandas processing framework (normalise a new broker by changing configuration only), and a data-comparison framework (per-rule tolerance ranges and cross-check counts) that monitors multi-source consistency automatically.
<!-- /field -->

### Sharegine Network Technology (Duishang) · 2017.08 – 2020.04

<!-- field: exp-sharegine | limit: 2000 -->
**System Architect**

- Business social product; owned all backend APIs and the real-time interaction layer (WebSocket chat and live web interaction).
- Redis + Celery + RabbitMQ behind a 40-million-scale matching queue and the recommendation mechanism; microservice development with layer isolation.
- Ten-million-scale data computed in seconds.
<!-- /field -->

### Higgs Intelligence Technology · 2016.08 – 2017.07

<!-- field: exp-higgs | limit: 2000 -->
**Full Stack Engineer**

- Deep dive into Django REST Framework — read serializer, view and mixin internals rather than using them as black boxes.
- Delivered a meeting-room system and a recruiting system end to end.
<!-- /field -->

### Nanjing Zettage Information Technology · 2015.06 – 2016.07

<!-- field: exp-zettage | limit: 2000 -->
**Full Stack Engineer**

- Frontend, backend, deployment and operations for client projects; managed a team of 10.
<!-- /field -->

### Zhongtian Technology Group · 2014.07 – 2015.06

<!-- field: exp-zhongtian | limit: 2000 -->
**Process Engineer**

- First job after a chemical engineering degree; self-taught programming in parallel and moved into software engineering the following year.
<!-- /field -->

## 5. Education

Shanghai Jiao Tong University — B.Eng, Chemical Engineering & Technology, 2010.09 – 2014.07.
（Description 里加一句：Switched to software engineering by self-teaching after graduation — Coursera
algorithms, cryptography and Linux courses, then projects and open source, continuously since 2014.）

## 6. Licenses & certifications

| Name | Issuing organisation | Issue date |
| --- | --- | --- |
| Software Designer (Intermediate) · 软件设计师 | Computer Technology and Software Professional Qualification (China) | 2019 |
| Programmer (Junior) · 程序员 | Computer Technology and Software Professional Qualification (China) | 2019 |

拿到手后上传证书图：`中级程序员-软件设计师证书.png`。

## 7. Projects

LinkedIn 的 Projects 挂在 Experience 下面，选 4 个就够，多了稀释。

| Project | 说明 |
| --- | --- |
| Multi-Agent Testing Platform (design notes) | Seven-stage acceptance platform for AI-generated test work; architecture, agent versioning, self-evolution and environment-stability articles published at linux-reference.ramwin.com |
| dsh-asr-fusion | Multi-engine speech-recognition fusion plugin (whisper.cpp / SenseVoice / OpenAI-compatible endpoints), fused transcript + per-engine confidence. npm `0.1.1`. |
| dsh-workspace-tree-status | Session status aggregation on the workspace tree of a coding-agent host; runtime DOM decoration where the host exposes no slot. npm `0.1.0`. |
| Solana trading system | Full market-data listening and archiving, TB-level storage, 1,000+ QPS WebSocket push, 2,000+ QPS trade processing, millisecond-level triggering, 10+ server plan. |

## 8. Featured（链接卡片）

* `https://linux-reference.ramwin.com` — agent engineering / context engineering / DAG / model routing notes
* `https://github.com/ramwin` — GitHub profile
* `https://pypi.org/user/ramwin/` — 42 PyPI packages
* 英文简历 PDF：`Xiang_Wang_resume_AI_Agent_Shanghai_Jiaotong_University.pdf`
* 算法与密码学课程证书 PDF（斯坦福 Coursera）

## 9. Skills（建议按此顺序，挑前 30 个重点维护 endorse）

**Agent / LLM（最前，招聘方按这些搜）**
AI Agents · LLM Application Development · Agent Evaluation · Prompt Engineering · Retrieval-Augmented
Generation (RAG) · Multi-Agent Systems · Model Routing · Context Engineering · Evaluation Frameworks ·
Human-in-the-Loop · MCP (Model Context Protocol) · Speech Recognition (ASR) · Data Annotation & Golden Sets

**Backend / 架构**
Python · Django · Django REST Framework · Distributed Systems · High Availability · Celery · Redis ·
RabbitMQ · Kubernetes · Docker · Ceph · Nginx · MySQL · PostgreSQL · Software Architecture ·
Performance Tuning · Log Analysis · Message Queues

**前端与其他**
JavaScript · TypeScript · Vue.js · Node.js · Linux · Git · CI/CD · WebSocket · Algorithms ·
Cryptography · Technical Writing · Open Source

## 10. 不要写进 LinkedIn 的内容

* 手机号（LinkedIn About 不放手机号，只放站点/GitHub；号码留在简历 PDF 里）。
* 内部项目代号、客户名、未公开的指标出处——公开平台上只用已发布到 linux-reference 的口径。
* 「精通/资深」这类无证据的形容词：每条能力都挂一个可验证的产物（npm 版本号、star、PR、可用性数字）。

## 版本记录

* v1 · 2026-12-01 · 模型 deepseek-flash · 依据 README_eng.md + npm/GitHub/Stack Overflow 实时核对
  （npm 5 个插件版本、GitHub 58 followers、SO 6383 分）；新增 dsh-asr-fusion 实测数字
  · 本次消耗 token：本机会话日志未记录 usage 字段，未统计
