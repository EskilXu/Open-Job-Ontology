# 2026 年 HR / 猎头国际公司对比：AI 原生玩家与行业商业模式接口

> 检索日期 2026-09-15。数字均标注来源；"运行率""估值"等为媒体报道口径，非审计数据。本文是 `landscape-2026.md`（公共部门）的姊妹篇，看商业侧。

---

## 0. 一句话结论

2025–2026 年行业分成了六层，AI 在每一层的落点不同：**系统层**（Workday、SAP、Microsoft/LinkedIn）用收购把 AI 招聘代理内置进 HCM；**流量层**（Indeed、LinkedIn、Boss 直聘、BizReach）把"搜人"变成代理服务并已产生可披露的收入；**人力服务集团**（Adecco、Randstad、Manpower、Recruit）把代理 AI 用于降低交付成本，Adecco 甚至设了"2026 年底 50% 收入来自代理 AI"的目标；**高端猎头**（Korn Ferry、Heidrick 等）把 AI 用在评估数据和交付周期，核心资产是"成功画像"而不是简历库；**AI 原生公司**分两支——做"专家人才市场"的 Mercor 一年内跑到 $2B 年化 GPV，做"招聘代理/情报"的 Juicebox、Paraform、Eightfold 等靠工作流嵌入；**全球雇佣基础设施**（Deel、Rippling）掌握合同与薪酬数据但不做岗位定义。

六层都需要同一样东西：**一个跨公司、跨系统的岗位与技能定义**。目前每家都自建，没有互通。这就是开源岗位本体的接口位置。

---

## 1. 六层版图与代表公司

```
系统层      Workday · SAP SuccessFactors · Oracle HCM · Microsoft (LinkedIn/Viva)
流量层      LinkedIn · Indeed/Glassdoor (Recruit) · Boss 直聘 · BizReach (Visional) · SEEK
服务层      Adecco · Randstad · ManpowerGroup · Recruit Staffing · Persol · Robert Half · Hays · PageGroup
高端猎头    Korn Ferry · Heidrick & Struggles · Spencer Stuart · Egon Zehnder · Russell Reynolds · JAC
AI 原生     Mercor · Eightfold · Juicebox · Paraform · Paradox(→Workday) · HireVue · Phenom · Beamery · TechWolf · Dover · Metaview
雇佣基础设施 Deel · Rippling · Remote
```

---

## 2. 对比表

| 公司 | 层 | 2025–2026 关键动作 | 核心数据资产 | AI 落点 | 规模（已核验口径） | 与岗位本体的接口 |
|---|---|---|---|---|---|---|
| **Workday** | 系统 | 2025-10 完成收购 Paradox（对话式招聘）；宣布 $1.1B 收购 Sana（代理与学习）；此前收 HiredScore、Evisort、Flowise | Skills Cloud、客户 HCM 数据 | 代理内置：Recruiting + HiredScore + Paradox 组成端到端 TA 套件 | — | Skills Cloud 导入：本体的 Role/技能作为客户自定义岗位架构模板 |
| **Microsoft / LinkedIn** | 系统+流量 | Hiring Assistant 2025-09 GA，2026-02 季度性 AI 发布；41,000+ 技能图谱 | 12 亿会员档案、Skills Graph | 代理招聘：试点用户少看 62% 档案、每岗省 4h+ | AI 招聘代理年化收入 $450M（2026-04，微软首次在财报单列） | 代理需要"岗位定义"作为输入；本体可作 prompt/工具层的结构化 JD |
| **Recruit / Indeed** | 流量+服务 | 2025-07 裁 1,300 人（6%）把 Glassdoor 并入 Indeed 转 AI；2026-06 发布 Sourcing Assistant（自然语言替代 Boolean） | 全球最大求职流量 | 代理找人："sources while you sleep"，客户招聘快 30%+ | HR Technology 板块 FY2026 预计 $11.4B（+18.7%），Q1 $2.85B（+20.9%） | 职位归一：Indeed 2,800 技能已映射 WEF 分类，说明其接受外部分类 |
| **Boss 直聘** | 流量 | 自研南北阁 Nanbeige 模型（4.1-3B 开源，4B 以下第一）；超千万用户用 AI 服务 | 7,200 万 MAU、710 万付费企业 | 匹配与对话效率：开聊到达成提速 60% | 2026Q1 营收 20.7 亿元（+7.6%）；AI 岗位收入 1–4 月 +100% | 不开放；但中国侧 title 变体的最大来源 |
| **Visional / BizReach** | 流量（直招） | 2026-04 推 Onboard AI、HRMOS 労務；AI Product Studio；生成 AI 专利日本第一；Internal BizReach 用自然语言搜内部人才 | 17 年日本高端市场数据 | 定制 scout AI、自动 JD 生成、技能匹配 | 导入企业 31,700+ 社；1/3 以上求人年收 >1,000 万円 | 日本侧接口：scout AI 的岗位定义 + DSS ロール映射 |
| **Adecco Group** | 服务 | 2026-03 与 Salesforce 签无限量 Agentforce 协议；2026-06 宣布 100 万次 AI 候选人交互（10 国） | 全球交付网络 | 代理交付：时间节省 15%，time-to-deliver 减半；目标 2026 年底 >50% 收入来自代理 AI | — | 大规模代理需要统一岗位字典做跨国交付 |
| **Randstad / Randstad Digital** | 服务 | 收购 Torc（AI 数字人才市场）；与 Google Cloud 部署代理（Gemini Enterprise） | — | 客户侧代理与知识转移；"Great Integration" 判断 | — | 数字人才市场的岗位分类 |
| **ManpowerGroup** | 服务 | Sophie AI：75+ 国、数十亿数据点的预测分析与劳动力规划 | 劳动力市场数据 | 规划与情报，不是代理招聘 | — | 劳动力规划需要跨国职业对齐（ESCO/O\*NET/本体） |
| **Robert Half / Hays / PageGroup** | 服务（专业岗位） | 永久招聘承压，临时/合同更有韧性；RH 称 AI 对核心业务"影响可忽略"；67% HR 称 AI 生成的申请拖慢招聘 | — | 防御性：筛选 AI 生成简历 | — | 中端专业岗位的 JD 归一 |
| **Korn Ferry** | 高端猎头 | Intelligence Cloud（2021 起）：4,000+ 角色 Success Profiles；17 条内部 AI 工作流；严格保护 1.13 亿份高管评估数据 | Success Profiles + 评估数据 | 评估与订阅，非搜人 | FY2026 fee revenue $2.9075B，净利 $277.4M；Executive Search +7%，均价两年 +10% | 最接近本体 L4 的商业版；本体是其开源对照物 |
| **Heidrick & Struggles** | 高端猎头 | 与 Eightfold 合作开发数字领导力平台 | 领导力评估 | 借 AI 原生公司的图谱 | C 级交付周期从 18–20 周压到 14–16 周（行业报道） | 猎头买外部图谱的先例 |
| **Mercor** | AI 原生（专家市场） | 2025-10 $350M C 轮 @ $10B；2026-07 洽谈 $500M @ $20B | 专家（博士、律师、医生等）档案与评测 | AI 面试 + 匹配，为 AI 实验室供专家数据标注 | 年化收入 2026-02 $1B → 2026-06 $2B（GPV 口径，净 take 约 30%） | 专家分类学：其"专家类型 × 领域"就是一套私有本体 |
| **Eightfold** | AI 原生（情报） | 与 Heidrick 合作；累计融资 >$400M，2021 估值 $2.1B | 16 亿档案、160 万技能的图谱 | 深度学习技能图谱驱动的 TA/TM | — | 竞争或数据许可对象 |
| **Juicebox** | AI 原生（搜人代理） | 2026-03 $80M B 轮 @ $850M（DST）；ARR 自 2025-07 三倍；约 5,000 客户 | 公开档案索引 | 自然语言搜人 | — | 搜索需要结构化岗位定义 |
| **Paraform** | AI 原生（猎头市场） | 2026-03 $40M B 轮，累计 $65M | 数千专业猎头网络 | 给猎头配 AI 代理分析岗位要求 | — | **猎头市场平台的岗位标准**——最直接的接口 |
| **Paradox（Olivia）** | AI 原生（高频招聘） | 2025-10 被 Workday 收购 | 对话数据 | 一线岗位筛选、排程 | — | 被吸收进系统层 |
| **TechWolf** | AI 原生（技能推断） | 累计 €53.3M，B 轮 $42.7M（SAP、ServiceNow、Workday 参投） | 企业内部数据推断技能 | 嵌入 HCM 的技能推断引擎 | — | 推断结果需要落到一套公共技能 ID |
| **Deel / Rippling** | 雇佣基础设施 | Deel 2025-10 $300M @ $17.3B，连续三年盈利，150+ 国 EOR；Rippling 2025-05 $450M @ $16.8B，2026 初年化 ~$1B | 合同、薪酬、合规数据 | 运营自动化 | EOR 市场 2026 约 $5.97B（第三方估计） | 跨国合同的岗位/职级对齐、薪酬带宽 |

---

## 3. 五个结构性观察

**1. AI 收入已经可见，但集中在流量层和系统层。** LinkedIn 代理 $450M 年化、Recruit HR Tech $11.4B、Mercor $2B GPV——钱在"有流量或有系统"的公司手里。人力服务集团的 AI 目前是降本（Adecco 时间省 15%、交付减半），还没变成新收入。高端猎头的 AI 是提价工具（Korn Ferry 均价 +10%）。

**2. 收购路径已定型：系统层买 AI 原生，AI 原生买不到系统。** Workday 一年内收了 Paradox、Sana、HiredScore、Evisort、Flowise；Cornerstone 收 SkyHive；Randstad 收 Torc。独立 AI 招聘公司的终局大概率是被系统层或服务层吸收，除非像 Mercor 那样开辟了系统层不碰的市场（专家数据劳动力）。

**3. 每家都在自建岗位/技能定义，且互不兼容。** Korn Ferry 4,000+ Success Profiles、Eightfold 160 万技能、LinkedIn 41,000 技能、Boss 南北阁标签、BizReach 17 年数据、Mercor 专家分类——六套私有本体。企业客户同时用其中 3–4 家时，岗位口径无法对齐。这是行业最明显的公共品缺口，也是为什么 Indeed 愿意把 2,800 技能映射到 WEF 分类。

**4. 猎头正在被平台化：Paraform 模式。** Paraform 把"数千专业猎头 + AI 代理"做成市场，猎头成为供给端而非品牌方。这对传统猎头是威胁，但对拥有行业深度的猎头是渠道——前提是猎头的岗位理解能被结构化地表达，否则在平台上没有议价力。

**5. 高端搜寻的护城河从"人脉"移到"评估数据"。** Korn Ferry 明确把 1.13 亿份评估数据当核心资产并严格保护；Heidrick 借 Eightfold 补图谱。中高端猎头如果没有可积累的结构化数据（成单、画像、隐性要求），AI 时代会被压到中端。

---

## 4. 行业商业模式接口：开源岗位本体能插在哪

按"谁付费 / 接什么 / 为什么现在"列出可落地的接口点。

| # | 接口 | 对手方 | 接什么 | 为什么现在 | 收费形态 |
|---|---|---|---|---|---|
| 1 | **HCM 岗位架构模板** | Workday Skills Cloud、SAP SuccessFactors、HRMOS | 本体 L0–L4 作为客户导入的岗位库/职级/技能模板 | 企业上 skills-based 组织，Gartner 称 65% 企业优先 | 实施服务 + 模板许可 |
| 2 | **代理招聘的结构化 JD 输入** | LinkedIn Hiring Assistant、Indeed Sourcing Assistant、Juicebox、Workable Agent | Role → 自然语言 prompt + 技能约束的生成器；反向把代理输出归一到 Role | 代理已 GA 并产生收入，但输入仍是自由文本 | API 调用 / SaaS 座席 |
| 3 | **猎头市场的岗位标准** | Paraform、Dover 等猎头市场 | 平台上的岗位需求用本体 Role 描述，猎头按 Role 匹配和报价 | Paraform 2026-03 融资后扩张，需要供给端标准化 | 平台数据合作 / 猎头侧工具订阅 |
| 4 | **高端搜寻的开放 Success Profile** | 中型猎头、Heidrick 类想补图谱的机构 | 本体 L4（层级、隐性要求、来源公司类型）作为 Korn Ferry Intelligence Cloud 的开源对照 | Heidrick 已示范"买外部图谱" | 数据许可 + 行业专项交付 |
| 5 | **专家市场的分类学** | Mercor 及同类（AI 实验室专家供给） | AI-LLM 行业 Role 与专家类型对齐（如 RLHF 标注专家 ↔ 后训练研究员） | Mercor $2B GPV 说明专家供给是新市场 | 分类许可 / 评测 rubric 合作 |
| 6 | **人力服务集团的跨国交付字典** | Adecco Agentforce、Manpower Sophie、Randstad Digital | 10 国 100 万次代理交互背后需要统一岗位字典；ESCO/O\*NET/本体三向表 | Adecco 2026 年底 50% 代理收入目标 | 企业许可 |
| 7 | **日本直招平台的 scout 定义** | BizReach scout AI、doda、リクルートエージェント | DSS 2.0 ロール ↔ 本体 Role ↔ ESCO，供 scout AI 和自动 JD 生成使用 | Visional AI Product Studio 2026 启动；ジョブ型 + 人的資本開示 | 日本侧数据合作 |
| 8 | **中国侧 title 变体来源** | Boss 直聘、猎聘（不开放） | 不对接系统，而是把公开职位 title 作为本体 `title_variants` 的校准来源 | Boss AI 岗位收入 +100% 说明 AI 岗位命名快速分化 | 无直接收入，数据质量 |
| 9 | **EOR / 全球雇佣的岗位与职级对齐** | Deel、Rippling、Remote | 跨国合同里的职位归一到 Role × 层级，供签证分类、薪酬带宽、合规 | Deel 150+ 国、$22B 薪酬流水；EU Talent Pool 2027 需要 ESCO | 合规数据许可 |
| 10 | **技能推断引擎的公共 ID** | TechWolf、Eightfold、Lightcast | 推断出的技能落到 ESCO URI 或 `ext:` ID，而不是各家私有 ID | WEF/Indeed 已示范映射到公共分类 | 映射表许可 / 联合维护 |

**优先级建议**：接口 3（猎头市场）、4（开放 Success Profile）、7（日本 scout）最贴近猎头公司自身能力且对手方有明确需求；接口 2（代理 JD 输入）技术门槛低、可先做成开源工具换取采用；接口 1、6 需要企业销售能力；接口 5、9、10 是数据许可，需要先有密度。

---

## 5. 对猎头公司的三种身份判断

| 对手方 | 你是它的… | 本体的作用 |
|---|---|---|
| Workday / SAP / LinkedIn / Indeed | 渠道的用户，不是竞争者 | 让你的岗位定义能被它们的代理和 skills cloud 读懂 |
| Adecco / Randstad / Manpower | 中高端的互补者，中端的竞争者 | 用行业专项 Role 守住中高端，不在通用岗位上比交付成本 |
| Korn Ferry / Heidrick | 同业，数据规模不对等 | 用开源换生态：你做不出 1.13 亿份评估，但可以做出行业专项的开放画像 |
| Mercor / Paraform / Juicebox | 潜在渠道，也可能替代 | 在它们的平台上以结构化 Role 作为供给端标准，换取议价力 |
| BizReach / Boss | 流量来源 | 用它们的公开 title 校准本体，不指望接口 |

---

## 6. 待核项

- Adecco、Randstad、ManpowerGroup 2025 年度收入未列入（未在本轮检索核验）。
- Eightfold 2026 年估值/收入未公开。
- Mercor "$2B" 为 GPV 口径，净收入依赖 take rate 假设（媒体估 ~30%）。
- Heidrick "C 级周期 18–20 周 → 14–16 周" 来自行业博客，非公司披露。
- Boss 直聘南北阁"4B 以下第一"为 Artificial Analysis 榜单报道，未直接核对榜单页。

---

## 来源

- Workday completes Paradox — https://newsroom.workday.com/2025-10-01-Workday-Completes-Acquisition-of-Paradox
- Workday to acquire Sana — https://www.reworked.co/digital-workplace/workday-launches-build-platform-for-custom-ai-solutions/
- LinkedIn Hiring Assistant 2026 — https://www.hcamag.com/asia/specialisation/hr-technology/its-a-miraculous-solution-for-recruiters-linkedin-hiring-assistant-redefines-recruitment-in-2026/557480
- LinkedIn AI recruiting revenue run rate — https://recruitsignals.com/intelligence/articles/linkedin-ai-hiring-bd-2026
- Indeed Sourcing Assistant — https://www.indeed.com/news/releases/indeeds-ai-powered-sourcing-assistant-helps-employers-hire-over-30-faster
- Recruit Holdings Q1 FY2026 — https://hrtechfeed.com/recruit-holdings-hr-tech-segment-soars-q1-results-and-big-guidance-upgrades/
- Recruit HR Tech layoffs — https://recruit-holdings.com/en/newsroom/20250711_0001/
- BOSS 直聘 2026Q1 — https://www.21jingji.com/article/20260527/herald/bdcfb21945b50311762860eac946df54.html
- BOSS 直聘 AI 服务 — https://finance.sina.cn/stock/jdts/2026-05-21/detail-inhyrmms9214966.d.html
- BizReach AI — https://www.bizreach.co.jp/ai/
- Visional FY2026/7 3Q — https://fs2.magicalir.net/tdnet/2026/4194/20260611568135.pdf
- Adecco × Salesforce Agentforce — https://www.adeccogroup.com/our-group/media/press-releases/the-adecco-group-to-scale-agentic-ai-at-speed-with-unlimited-agentforce-license-agreement
- Adecco 1M AI interactions — https://www.adeccogroup.com/our-group/media/press-releases/adecco-surpasses-one-million-ai-powered-candidate-interactions
- Randstad Digital acquires Torc — https://www.randstaddigital.com/insights/newsroom/press-releases/randstad-digital-acquires-torc-ai-powered-digital-talent/
- Randstad Digital × Google Cloud — https://www.googlecloudpresscorner.com/2026-06-11-Randstad-Digital-and-Google-Cloud-Deploy-Agentic-AI-to-Drive-Productivity-and-Accelerate-Onboarding-at-Forze-Hydrogen-Racing
- ManpowerGroup Sophie — https://www.mpgtalentsolutions.com/us/en/insights/customizing-ai-for-workforce-planning
- Robert Half survey 2026-03 — https://press.roberthalf.com/2026-03-10-Robert-Half-survey-67-of-HR-leaders-report-AI-generated-applications-are-slowing-hiring
- Staffing under AI pressure — https://www.detroitnews.com/story/business/2026/02/18/ai-threatens-staffing-industry-as-companies-bring-recruitment-in-house/88738387007/
- Korn Ferry FY2026 10-K summary — https://www.stocktitan.net/sec-filings/KFY/10-k-korn-ferry-files-annual-report-bde17f94de11.html
- Korn Ferry Q4 FY2026 call — https://finance.yahoo.com/markets/stocks/articles/korn-ferry-q4-2026-earnings-204333206.html
- Korn Ferry Intelligence Cloud — https://huntscanlon.com/korn-ferry-launches-ai-enabled-talent-analytics-platform/
- AI in executive search 2026 — https://recruiterhustle.com/ai-in-executive-search-2026/
- Mercor $20B talks — https://www.forbes.com/sites/richardnieva/2026/07/09/mercor-fundraise/
- Mercor revenue — https://sacra.com/c/mercor/ ; https://valueaddvc.com/blog/how-does-mercor-make-money-2b-arr-20b-valuation-and-the-expert-data-marketplace-explained
- Eightfold funding — https://startupintros.com/orgs/eightfold-ai
- Juicebox / Paraform 2026 — https://www.secondtalent.com/resources/top-ai-recruiting-startups-usa/ ; https://www.herohunt.ai/blog/paraform-pricing-alternatives-2026/
- TechWolf Series B — https://www.techwolf.ai/press/announcing-techwolfs-series-b-funding-round
- Deel vs Rippling 2026 — https://valueaddvc.com/tools/deel-vs-rippling ; https://www.startuphub.ai/ai-news/reviews/2026/rippling-vs-deel-global-workforce-platforms
- Indeed × WEF taxonomy mapping — https://www.hiringlab.org/2025/01/28/world-economic-forum-joint-research/
