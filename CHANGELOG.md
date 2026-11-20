# Changelog

## 0.3.0 — 2026-11-20（市场与上游更新）

**上游复核**
- O\*NET 31.0（2026-08）仍是当前生产版本；ESCO v1.2.1（2025-12-10）仍是当前版本，官方未公布新版。全部锚点保持不变，无需迁移。

**新增 Role（5 个，编号追加，既有 `role_id` 不变）**
- `R-AI-LLM-023` 具身智能 / VLA 研究员（弱挂 `2511.10` / `15-1221.00`）——对应人社部第八批新职业"具身智能机器人应用技术员"所在的产业链上游研发岗。
- `R-AI-LLM-024` 前线部署工程师 FDE（弱挂 `2512 (group)` / `15-1252.00`）——此前只是解决方案架构师的一个 title 变体；招聘数据显示该岗位 2026 年初在招数量较 2023 年增长十余倍，且职责（驻场写代码、改造业务流程）与售前架构师不同，故独立成 Role。
- `R-SAAS-029` AI 部署工程师（FDE）——AI 原生 SaaS 的同类岗位。
- `R-WEB3-INFRA-020` RWA 代币化产品经理（弱挂 `1223.1`）。
- `R-WEB3-INFRA-021` 稳定币业务负责人（弱挂 `1211 (group)` / `11-3031.00`）——香港首批稳定币发行人牌照（2026-04-10）与美国 GENIUS Act（2027-01-18 生效）带来的新管理岗。

**新增 `ext:` 技能（7 个，`ext:ai/048`–`ext:quant/054`）**
- 多智能体编排与工具调用；客户现场 AI 交付（FDE）；具身智能 VLA 与遥操作数据。
- 稳定币发行合规（GENIUS Act / 香港《稳定币条例》/ MiCA EMT）；稳定币储备管理与赎回运营；RWA 代币化结构设计。
- 程序化交易报告与高频交易合规（沪深北《程序化交易管理实施细则》）。

**既有条目更新（不改 ID）**
- AI 应用工程师（Agent / RAG）：title 变体加入"AI Agent Engineer"与"智能体开发员（人社部第八批新工种）"，差异化技能加"多智能体编排"。
- 评测研究员：title 变体加入"Evals Engineer / AI 评测工程师"。
- 企业解决方案架构师：去掉"FDE"变体（已独立成 Role）。
- AI 政策与合规：技能补"AI 生成内容标识"，EU AI Act 改注"Omnibus 后时间表"（Annex III 高风险义务推迟至 2027-12-02）。
- Web3 交易所牌照与监管事务：MiCA 改写为"MiCA CASP（过渡期 2026-07-01 结束）"，并加稳定币牌照；Treasury 改为"稳定币储备与赎回"。
- 量化合规：加"程序化交易报告"。
- `ext:ai/008`、`ext:web3/028` 标签措辞同步（概念不变）。

**核验记录**：从 33 条增至 43 条——O\*NET / ESCO 版本复核 2 条；人社部第八批新职业 1 条；监管 6 条（EU AI Act Omnibus、MiCA、GENIUS Act、香港稳定币条例、CLARITY Act、程序化交易细则）；市场 1 条（FDE 在招岗位数）。

**站点**：定位表改为 2026-11 核对；大典一行补充历批新职业累计数；本项目 Role / 技能数改为从数据动态读取，不再手写。

**覆盖率变化**：AI-LLM 24（11/11/2），SAAS 29（22/4/3），WEB3-INFRA 21（1/13/7）；其余行业不变。

## 0.2.2 — 2026-09-08（站点定位章节）

**新增**
- 站点新增"定位"章节：按"覆盖哪一层"横向对照 O\*NET 31.0、ESCO v1.2.1、Lightcast、LinkedIn Skills Graph、国家职业分类大典 2022、招聘平台内部标签，说明本项目只做公开体系之上的 L4 岗位层，并写明"不做什么"（不重建职业分类树、不比覆盖面、不发布私有数据）。
- 5 条上游规模核验记录，支撑对照表中的数量：O\*NET 1,016 个职业（923 个有数据）、ESCO v1.2 约 3,039 职业 / 13,890 技能 / 28 语、Lightcast 33,000+ 技能与 1,900+ 细分职业、LinkedIn Skills Graph 41,000+ 技能、大典 2022 版 1,639 个职业含 97 个数字职业。核验记录从 28 条增至 33 条。

**修正**
- 定位章节原先只改在生成物 `index.html` 上，没有回写 `site/index.template.html` 和 `scripts/build.py`，任何人重跑构建都会把它覆盖掉。现已回填模板与页头，`python3 scripts/build.py` 可逐字节复现 `index.html`。
- 版本号统一为 0.2.2：`scripts/build.py`、`README.md`、`ATTRIBUTION.md`、`data/ontology.json` 此前仍写 0.2.1，只有页面内嵌 JSON 是 0.2.2。

## 0.2.1 — 2026-09-08（三轮准确性复核）

**修正**
- O\*NET 当前生产版本是 **31.0（2026-08）**，不是 30.3（30.3 为 2026-05 版）。README / ATTRIBUTION / LICENSE / framework / schema / 页面全部更正；署名按 O\*NET 要求带版本号。
- 0.1.0 条目里的 Role 数写错：AI 大模型实际 22（非 24）、Web3 交易所实际 29（非 30），合计 51（非 54）。
- 以下 Role 原标"—"或组级弱挂，复核后 ESCO 有直接单元，改为可挂并更新锚点：产品经理（`1330.6 ICT product manager` / `1223.1 product manager`）、研究负责人（`1223.2 research and development manager`）、解决方案架构师 / 售前（`2434.3 ICT presales engineer`）、软件架构师（`2512.2 software architect`）、产品设计师（`2513.3 user interface designer`）、用户研究员（`2511.18 user experience analyst`）、数据分析师（`2511.2 data analyst`）。
- Web3 交易所三个产品经理 Role 从"—/自建"改挂 `1223.1 product manager`，覆盖状态为弱挂（节点存在但核心工作不同）。
- ISCO 2529 的组名更正为 "database and network professionals n.e.c."（ESCO 将 ICT 安全类职业置于此组），原写的 "ICT security specialists" 不是 ISCO 官方组名。
- 覆盖状态判定规则在 README 中写明：可挂 = 单元存在且职业描述覆盖核心工作；弱挂 = 仅组级 / 近似 / 单元存在但核心不同。

**新增核验**（均 2026-09-08）
- ESCO：`2511.2` `2511.18` `2512.2` `2513.3` `2434.3` `1223.1` `1223.2` `1330.6`；"devops" 0 条职业。
- O\*NET：`15-1299.08` `11-3031.03` `15-2051.01` 页面确认；db_releases 页面确认 31.0 为当前版。

**覆盖率变化**：AI-LLM 可挂 7→11，BIGDATA 7→9，SAAS 19→22，WEB3-EX 自建 3→2。


## 0.2.0 — 2026-09-08

- 行业从 2 个扩到 7 个：新增 `BIGDATA`、`SAAS`、`WEB3-INFRA`、`QUANT`、`INVEST`。
- Role 从 51 个扩到 143 个；自建技能节点从 2 个命名空间扩到 6 个（`ext:ai` `ext:data` `ext:saas` `ext:web3` `ext:quant` `ext:invest`），共 47 个。
- 新增核验：ESCO `2412.5` investment adviser、`2412.6` investment fund manager、`2412.11` venture capitalist、`2421.3` business intelligence manager、`1330.1.1` ICT information and knowledge manager；ESCO 中 "customer success" 无匹配职业。
- 引入 `scripts/build.py` 作为单一数据源；CSV / JSON / 行业文档 / 页面全部生成。
- 新增 `schema/ontology.schema.json`（JSON Schema 2020-12）。
- 新增说明页 `index.html`，含覆盖率、Role 浏览器、扩展技能、核验记录。
- 覆盖状态改为三级编码 A / W / X，四位 ISCO 组编码统一标 `(group)`。

## 0.1.0 — 2026-09-08

- v0 框架：六层结构、字段规范、构建步骤、许可说明。
- 试点行业：AI 大模型公司（22 Role）、Web3 交易所（29 Role）。
- 核验：ESCO 中 blockchain / crypto 职业与技能均为 0；O\*NET `15-1299.07` Blockchain Engineers、`13-2099.01` Financial Quantitative Analysts 存在。
