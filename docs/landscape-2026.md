# 2026 年职业/技能数据基础设施动态：日本与 OECD 市场，价值与商业模式

> 检索日期 2026-09-15。所有事实均附来源，未核到的标"待核"。本文是对 `index.html` 定位一节的延伸，回答一个问题：公共部门正在把职业分类变成"数字劳动力市场基础设施"，这对一个开源岗位本体意味着什么。

---

## 0. 一句话结论

2024–2027 是各国政府集中重建职业/技能分类的窗口期：欧盟把 ESCO 写进《EU Talent Pool 条例》成为跨境招聘的法定数据格式，英国、澳大利亚 2026 年发布全新技能分类，加拿大 2026 年大修 NOC，日本 2026 年同时更新 job tag、DSS 2.0 和人的资本开示义务，并在 2027 年 4 月启动育成就労制度。共同点是：**分类正在从统计工具变成匹配基础设施，而且都是政府免费提供**。因此商业价值不在"再做一套分类"，而在三件政府不做的事：跨体系 crosswalk、岗位层（层级/薪酬/行业专项）、以及把这些嵌进招聘与合规流程。

---

## 1. 关键动态时间线

| 时间 | 事件 | 对本项目的含义 |
|---|---|---|
| 2024-12 | 澳大利亚 OSCA v1.0 发布，取代用了 20 年的 ANZSCO | 又一个国家把职业分类从"统计"改为"基于技能" |
| 2025-01 | WEF《Future of Jobs 2025》，Global Skills Taxonomy 定位为各国分类间的"通用适配器"；Indeed 2,800 技能已映射 | 适配器思路被主流采纳 |
| 2025-12 | ESCO v1.2.1（质量修订） | 上游稳定，无 v1.3 公开路线图 |
| 2026-03-13/17 | 日本 job tag 改版：新增 15 个职业至 556 个，加用户注册 | 日本版 O\*NET 持续投入 |
| 2026-02-20 | 日本内阁府令修订：2026 年度有价证券报告书起人的资本开示扩充为义务 | 企业需要标准化的技能/岗位口径 |
| 2026-03-30 – 04-01 | OECD 第五届 AI in Work 大会 | AI 对职业的影响成为分类更新的驱动 |
| 2026-04-16 | 日本 METI/IPA 发布 デジタルスキル標準 ver.2.0（DSS 2.0） | 政府级"角色 × 技能"定义，最接近本项目 L4 |
| 2026-04-30 | 英国 UK Standard Skills Classification v1.0 发布：3,350 技能、22,583 任务、5,056 知识概念，免费 | 英国有了 ESCO 级别的国家技能分类 |
| 2026-05-12 | 《EU Talent Pool 条例》(EU) 2026/1047 刊登公报，06-01 生效 | ESCO 成为法定数据格式 |
| 2026-06/07 | OECD Employment Outlook 2026：结构性短缺持续，移民技能利用不足 | 跨境技能识别是政策痛点 |
| 2026-07 | OECD《Skills in the AI age》论文 No.60 | — |
| 2026-08 | O\*NET 31.0 | 上游版本 |
| 2026-08 | 澳大利亚 OSCA 2027 修订草案征询（至 09-18） | 年度修订节奏 |
| 2026-Q3（计划） | 欧盟 Fair Labour Mobility Package 含 Skills Portability Initiative | 技能可携带 = 跨体系映射需求 |
| 2026 年度内 | 日本法务省拟提高高度専門職年收要件 | 高端外国人才门槛上调 |
| 2026（计划） | 加拿大 NOC 2026 大修，约 150 个单元组（1/3）更新 | — |
| 2027-04-01 | 日本育成就労制度施行，技能実習废止，允许转籍 | 中低技能外国劳动力流动性上升，需要职业/技能对齐 |
| 2027 年底 | EU Talent Pool 平台全面运行 | 第三国求职者档案必须用 ESCO 描述 |
| 2030 | ISCO-08 修订版目标实施（配合 2030 人口普查） | 所有国家分类将随之重排 |

---

## 2. 按市场盘点

### 2.1 欧盟：ESCO 从"推荐"变成"法定"

- **EU Talent Pool**：条例 2026/1047，2026-06-01 生效，平台预计 2027 年底运行。面向居住在欧盟外的第三国求职者，匹配 EU-wide 短缺职业（工程、IT、医护、建筑、酒店等）。成员国自愿参加，可增减本国短缺职业。委员会将以实施法案规定数据交换标准，**明确包含 ESCO**。
- **Skills Portability Initiative**：2026 Q3 Fair Labour Mobility Package 的一部分，目标是技能与资格在单一市场内的透明、认可与数字可携带。
- **Europass / European Digital Credentials**：已有数字签名凭证基础设施，ESCO 作为 CV 与凭证的参考语言。
- **德国**：KldB 2010（2020 修订版）仍是官方分类；BERUFENET 有约 4,000 职业的能力画像，能力目录约 7,000 条。未见 2026 大修。

含义：任何想向欧盟输送人才的机构（包括日本、中国的猎头和登録支援機関）从 2027 年起都需要把本国职业/技能翻译成 ESCO。这是一个被法规创造出来的 crosswalk 市场。

### 2.2 日本：公共数据比想象中完整，缺的是桥

**公共基础设施**

| 资产 | 主体 | 现状（2026） | 开放性 |
|---|---|---|---|
| job tag（職業情報提供サイト，日本版 O\*NET） | 厚労省 / JILPT | 556 个职业；职业解说 + 数值信息（技能水平、知识重要度，跨职业可比）+ 任务信息 + 就业统计（人数、工资、工时） | 数值系下载数据允许二次利用（编辑、加工、再统计），需注明出处 |
| 厚生労働省編職業分類 | 厚労省 | 2022 年改定，2023-03 起在ハローワーク使用；废除细分类，对齐日本標準職業分類 | 公开 |
| ハローワーク求人情報 Web API | 厚労省 | 面向外部服务的求人信息 API，有公开接口规格书 | 需申请 |
| デジタルスキル標準 DSS ver.2.0 | METI / IPA | 2026-04-16 发布。DX リテラシー標準 + DX 推進スキル標準；5 类人材（ビジネスアーキテクト、デザイナー、データサイエンティスト、ソフトウェアエンジニア、サイバーセキュリティ），每类定义ロール与技能；2.0 加强数据管理、AX | 公开 |
| 人的資本開示 | 金融庁 | 2026-02-20 府令修订，2026 年度起扩充为义务 | 法规 |

**移民与人才政策**

- 育成就労制度 2027-04-01 施行（2024-06-21 改正入管法公布），3 年培育到特定技能 1 号水平，允许转籍，强化日语要求；覆盖制造、建设、介护、外食等。
- J-Skip（特別高度人材）/ J-Find（未来創造人材）2023-04 起；高度専門職年收要件拟于 2026 年度提高。
- 政府目标：2026 年度末培养 230 万数字推进人才（骨太方針 2022）。

**市场结构**

- 人材紹介市场约 4,490 億円，事业所 30,561 家，参入过多；手数料通常年收 20–35%，2024–2026 年 IT 工程师和经营干部的费率上升。
- ビズリーチ导入企业 31,700+ 社，1/3 以上求人年收超 1,000 万円；JAC 专注管理职/专门职。
- ジョブ型雇用推进 + 人的资本开示，企业开始需要职务记述书（JD）和岗位架构——而日本传统上没有 JD 文化。

**判断**：日本是 OECD 里公共职业数据第二完整的市场（仅次于美国），但三块是空的：① job tag/DSS 与 ESCO/ISCO/O\*NET 之间没有官方 crosswalk；② job tag 停在 556 个职业，没有层级、没有行业专项（AI、Web3、量化几乎没有）；③ ジョブ型转型需要的"岗位架构"没有公共模板。这三块正好是本项目的 L2 映射、L4 岗位层和 ext: 扩展。

### 2.3 英国

UK Standard Skills Classification v1.0（2026-04-30，Skills England）：3,350 技能分四层，链接 13 核心技能、22,583 任务、5,056 知识概念；免费通过 UK Skills Explorer 访问；一年后可能大改，之后五年一轮。这是继 ESCO 之后第二个开放的、任务级的国家技能分类，且英语原生。

### 2.4 澳大利亚

OSCA v1.0（2024-12）取代 ANZSCO，"基于技能"的职业分类；JSA 发布 OSCA 职业画像；OSCA 2027 修订草案 2026-08 征询。National Skills Taxonomy 仍在设计阶段（2024-06 起咨询）。

### 2.5 加拿大

NOC 2021 + OaSIS（900 个职业，基于 516 个 NOC 单元组，含技能/能力评分，明显借鉴 O\*NET）；OaSIS 2025 v1.0 现行；NOC 2026 定为大修，约 150 个单元组更新。Skills and Competencies Taxonomy 在 open.canada.ca 开放。

### 2.6 新加坡

SkillsFuture Skills Framework 覆盖 30+ 行业，定义岗位角色 × 技能；Jobs-Skills Portal 有 "AI Potential on Tasks" 仪表盘：分析约 37,000 项任务，约 24% 可由 AI 辅助。新加坡是少数由政府直接维护"岗位角色"层的国家，粒度最接近本项目 L4。

### 2.7 韩国

NCS（国家职务能力标准）按 KECO 分 24 大类 / 81 中类 / 270 小类 / 1,096 细类；HRD Korea 引入 GPT 基础的 "NCS Check Mate" 做格式校验，并在 OECD 场合分享 AI 驱动的 NCS 开发。

### 2.8 美国

O\*NET 31.0（2026-08）；数据模型仍是全球模板。无重大结构变化。

### 2.9 国际组织

- **ILO**：ISCO-08 修订进行中，目标 2030 普查轮实施。这意味着所有以 ISCO 为骨架的分类（ESCO、KECO、大典等）2028–2030 会集中重排——本体的 crosswalk 层需要版本化。
- **OECD**：Skills for Jobs 数据库覆盖 44 国短缺；Employment Outlook 2026 强调结构性短缺与移民过度资格化；AI and skills 系列研究。
- **WEF**：Global Skills Taxonomy + 2025 Adoption Toolkit，明确"适配器"定位。

---

## 3. 商业玩家动态

| 玩家 | 2024–2026 动作 | 模式 |
|---|---|---|
| Lightcast | 收购 Skill Collective，走"数据 + 咨询"一体化；3B+ 招聘广告、1.2B 档案、6.3M 公司；Open Skills 免费，其余定制报价 | 数据订阅 + 咨询 |
| TechWolf | 累计融资 €53.3M，Series B $42.7M（SAP、ServiceNow、Workday 参投） | 企业技能推断引擎，嵌入 HCM |
| SkyHive | 被 Cornerstone 收购，并入 Cornerstone Galaxy | 被平台吸收 |
| Workday / SAP / Oracle / Microsoft | 各自建 "skills cloud" | 平台内置 |
| Eightfold / Gloat / Draup / Degreed | 招聘、内部流动、人才情报 | 垂直 SaaS |
| HR Open Standards + T3 Network | 发布 Trusted Career Profile（TCP），连接 LER / 可验证凭证与 ATS | 开放标准 |
| Velocity Network | W3C VC / DID 基础上的职业凭证网络 | 基础设施 |

规律：技能图谱本身已经商品化（大厂内置、Lightcast 免费开放），独立厂商要么被收购，要么向"推断引擎 + 嵌入工作流"收敛。**没有人靠卖分类表活着**。

---

## 4. 背后的价值：五个观察

**1. 政府在做"公共品化"，把分类的定价压到零。** ESCO、O\*NET、UK SSC、OSCA、OaSIS、job tag 全部免费。任何商业模式如果建立在"我有一套更好的分类"上，护城河会在下一次政府更新时消失。

**2. 但政府只做到"职业 + 技能"，不做"岗位"。** 没有一个公共体系提供层级（总监 vs VP）、薪酬带宽、行业专项（AI 研究员、ZK 工程师、做市量化）。新加坡 Skills Framework 和日本 DSS 是仅有的两个做到"角色"的，也只覆盖政府关心的行业。

**3. 跨体系映射是法规刚性需求，且正在增加。** EU Talent Pool（2027）要求 ESCO；日本育成就労（2027）和 EU 短缺职业清单之间没有桥；ISCO 2030 修订会让所有 crosswalk 失效一次。谁维护高质量、版本化的 crosswalk，谁就在每一次跨境招聘和每一次分类更新里收一次费。

**4. 合规创造了企业侧付费意愿。** 日本人的资本开示 2026 义务化、欧盟 CSRD 的 S1 社会指标，都要求企业用可比口径报告技能与岗位结构。企业不会自己建本体，会买。

**5. AI 抽取把数据成本压低，把"判断"变成稀缺品。** LinkedIn 用 AI 抽 41,000 技能，韩国用 GPT 校验 NCS，新加坡用 AI 评 37,000 任务。当 JD → 标签的抽取成本趋零，剩下值钱的是"这个岗位在这个行业这个层级真正要什么"——这恰是猎头顾问的隐性知识，也是本项目 L4 私有层的内容。

---

## 5. 可能的商业模式（按可行性排序）

| # | 模式 | 谁付费 | 为什么现在 | 与开源本体的关系 |
|---|---|---|---|---|
| 1 | **Crosswalk-as-a-Service**：job tag / DSS / 厚労省分類 / 大典 ↔ ESCO ↔ O\*NET 的版本化映射 API | 向欧盟输送人才的机构（登録支援機関、猎头、EU Talent Pool 集成商）、HR SaaS | EU Talent Pool 2027 + 育成就労 2027 + ISCO 2030 | 开源本体是骨架；映射表和版本维护收费 |
| 2 | **岗位架构（Job Architecture）交付**：为ジョブ型转型企业建岗位库、层级、JD 模板 | 日本大中型企业、跨国公司日本分部 | 人的資本開示 2026 义务化；ジョブ型雇用推进 | 用开源 L0–L3 + 客户私有 L4，交付即数据资产 |
| 3 | **中高端岗位薪酬与画像基准（Role × 层级 × 地区）** | 猎头同业、企业 TA、投资机构 | 公共体系不做，Lightcast 在日本/中国粒度粗 | 多家猎头以本体为公共键贡献脱敏成单数据，形成数据合作社；本体方运营基准 |
| 4 | **开放核心（open-core）**：本体 CC BY 免费，托管 API、JD 归一、候选人匹配收费 | HR SaaS、ATS、招聘平台 | 大厂 skills cloud 不覆盖中日双语中高端岗位 | Lightcast 路线的东亚版 |
| 5 | **数据许可给人才情报厂商**：把日本/中国中高端岗位层卖给 Lightcast、Eightfold、TechWolf 等 | 情报厂商 | 它们的东亚深度不足，收购比自建快（SkyHive 先例） | 需要先有可证明的数据密度 |
| 6 | **公共部门与行业协会资助**：为 job tag 补行业专项、为 EU Talent Pool 做日语/中文侧映射 | 厚労省 / JILPT、经产省、欧盟项目、行业协会 | 政府有预算但无行业深度 | 本体作为公共品接受资助，保持开放 |

**对猎头公司自身的判断**：模式 2 和 3 最贴近现有业务——把做单过程沉淀成客户的岗位架构（2），把跨客户的成单数据沉淀成基准（3）。模式 1 是新业务，但窗口明确（2027），且日本没有明显竞争者。模式 4–6 需要先跑通 1–3 积累数据密度。

**日本市场的具体切入**：以 DSS 2.0 的 5 类人材 × ロール为起点，与本项目 AI-LLM / BIGDATA / SAAS 三个行业的 Role 做映射，得到第一张"DSS ↔ Open Job Ontology ↔ ESCO/O\*NET"三向表；再把 job tag 的数值信息（技能/知识重要度）作为 L2 维度的日本侧来源，与 O\*NET 维度并列。这两步都用公开数据，不需要客户数据就能验证。

---

## 6. 对本项目路线图的调整

1. **L2 增加日本侧主键映射**：`jobtag_id`、`mhlw_occ_code`（厚労省編職業分類 2022），字段进 schema，数据待填。
2. **新增 `ext:jp/` 命名空间**：承接 DSS 2.0 ロール（如 ビジネスアーキテクト、データサイエンティスト 各ロール）与本项目 Role 的对应。
3. **crosswalk 版本化**：`data/crosswalks/` 目录，每张表带 `source_version` 和 `valid_until`，为 ISCO 2030 预留。
4. **覆盖状态增加第四来源**：可挂/弱挂/自建的判定加入 UK SSC 与 job tag，减少 X 的数量（UK SSC 22,583 任务可能覆盖不少 ext: 节点）。
5. **定位一节补三行**：UK SSC、job tag、SkillsFuture Skills Framework。

---

## 7. 待核项

- EU Talent Pool 实施法案中 ESCO 的具体强制范围（求职者档案 vs 职位）——条例文本已刊登，实施法案未出。
- job tag 是否有面向民间的 Web API（检索只确认ハローワーク求人 API 有，job tag 本身只确认下载数据）。
- ESCO v1.3 是否有公开路线图——未检索到。
- 日本人材紹介市场规模 4,490 億円来自商业媒体汇总，非官方统计。
- 高度専門職年收要件的具体新数字——日经 2026-07 报道为"拟"，省令未出。

---

## 来源

**欧盟**
- Regulation (EU) 2026/1047 — https://eur-lex.europa.eu/eli/reg/2026/1047/oj/eng
- EU Talent Pool, Migration and Home Affairs — https://home-affairs.ec.europa.eu/policies/migration-and-asylum/legal-migration-and-resettlement/work/eu-talent-pool_en
- Commission news 2026-06-15 — https://commission.europa.eu/news-and-media/news/addressing-worker-shortages-attracting-global-talent-2026-06-15_en
- Ius Laboris — https://iuslaboris.com/insights/eu-talent-pool-regulation-new-framework-takes-effect-in-june-2026/
- Vialto Partners — https://vialtopartners.com/regional-alerts/european-union-immigration-european-parliament-adopts-eu-talent-pool-regulation
- Grant Thornton — https://www.grantthornton.nl/en/insights-en/human-capital-services/eu-talent-pool-regulation/
- Europass digital credentials — https://europa.eu/europass/european-digital-credentials-learning-interoperability
- ESCO versions — https://esco.ec.europa.eu/en/about-esco/escopedia/escopedia/esco-versions
- BA KldB 2010 — https://statistik.arbeitsagentur.de/DE/Navigation/Grundlagen/Klassifikationen/Klassifikation-der-Berufe/KldB2010-Fassung2020/KldB2010-Fassung2020-Nav.html

**日本**
- job tag 改版（労働新聞社） — https://www.rodo.co.jp/column/175064/
- 厚労省 2026-03-13 发表 — https://www.mhlw.go.jp/content/11602000/001671415.pdf
- job tag 数据存档 — https://shigoto.mhlw.go.jp/User/ArchiveData
- job tag 利用規約 — https://sgteprdstaplog01.blob.core.windows.net/web-app-contents/tos/R6/職業情報提供サイト（job%20tag）利用規約.pdf
- JILPT job tag 研究 — https://www.jil.go.jp/activity/project/o-net/index.html
- 厚生労働省編職業分類改定 — https://www.hellowork.mhlw.go.jp/info/mhlw_job_exposition.html
- ハローワーク API 仕様書 — https://www.hellowork.mhlw.go.jp/doc/apiintahyeisusiyousyomasukinngu.pdf
- IPA DSS ver.2.0 发布 — https://www.ipa.go.jp/pressrelease/2026/press20260416.html
- METI DSS ver.2.0 — https://www.meti.go.jp/press/2026/04/20260416002/20260416002.html
- 人的資本開示 2026（Deloitte） — https://www.deloitte.com/jp/ja/services/audit-assurance/perspectives/human-capital-disclosure-2026.html
- 育成就労制度（マイナビグローバル） — https://global-saponet.mgl.mynavi.jp/visa/18276
- J-Skip / J-Find（出入国在留管理庁） — https://www.moj.go.jp/isa/applications/resources/nyukan_nyukan50_00002.html
- 高度人材年収条件引き上げ（日経） — https://www.nikkei.com/article/DGXZQOUA234ED0T20C26A7000000/
- 人材紹介市場 2026（L reach） — https://lreach.jp/media/article026
- 手数料相場（L reach） — https://lreach.jp/media/article023

**英国 / 澳大利亚 / 加拿大 / 新加坡 / 韩国 / 美国**
- UK SSC 发布 — https://www.gov.uk/government/news/simpler-shared-system-for-describing-skills-needs-launched
- UK SSC 开发报告 2026-04 — https://assets.publishing.service.gov.uk/media/69f07a6608ecdb5c6f34b04f/UK_Standard_Skills_Classification_-_Development_Report.pdf
- Skills England blog 2026-07-06 — https://skillsengland.blog.gov.uk/2026/07/06/updating-the-uk-standard-skills-classification-a-simpler-shared-system-for-describing-skills-needs-by-frank-bowley/
- OSCA 2027 consultation draft — https://www.abs.gov.au/statistics/classifications/consultation-draft-occupation-standard-classification-australia-osca/aug-2026
- JSA National Skills Taxonomy — https://www.jobsandskills.gov.au/data/national-skills-taxonomy
- OaSIS 2025 v1.0 — https://open.canada.ca/data/en/dataset/10ce43bd-fb58-4969-806b-4bffebc87bec
- NOC 2026 revision — https://noc.esdc.gc.ca/
- SkillsFuture AI Potential on Tasks — https://jobsandskills.skillsfuture.gov.sg/data-and-tools/dashboards/ai-potential-on-tasks
- NCS 分类 — https://www.ncs.go.kr/
- HRD Korea AI NCS（헤럴드경제） — https://biz.heraldcorp.com/article/10785031
- O\*NET releases — https://www.onetcenter.org/db_releases.html

**国际组织 / 商业**
- ILO ISCO 修订进展 — https://unstats.un.org/unsd/classifications/Meetings/UNCEISC2024_2nd/Session_3_Progress%20of%20work%20ISCO_08.pdf
- OECD Employment Outlook 2026 — https://www.oecd.org/en/publications/oecd-employment-outlook-2026_7e710f54-en.html
- OECD Skills in the AI age — https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/07/skills-in-the-ai-age_e8d8c1e6/972bd15e-en.pdf
- WEF Global Skills Taxonomy Adoption Toolkit 2025 — https://reports.weforum.org/docs/WEF_Global_Skills_Taxonomy_Adoption_Toolkit_2025.pdf
- Lightcast acquires Skill Collective — https://lightcast.io/resources/blog/lightcast-acquires-skill-collective-to-advance-skill-based-transformation-for-glo
- TechWolf Series B — https://www.techwolf.ai/press/announcing-techwolfs-series-b-funding-round
- Josh Bersin on skills tech market — https://joshbersin.com/2024/06/techwolf-accelerates-corporate-skills-tech-market-with-43-million-round/
- HR Open Standards TCP — https://www.hropenstandards.org/news/hr-open-standards-announces-official-release-of-the-trusted-career-profile-tcp
- Velocity Network — https://www.velocitynetwork.foundation/enabling-the-golden-age-of-workforce-data
