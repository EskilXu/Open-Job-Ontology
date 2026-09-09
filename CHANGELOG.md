# Changelog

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
