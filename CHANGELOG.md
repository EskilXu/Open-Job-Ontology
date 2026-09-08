# Changelog

## 0.2.0 — 2026-09-08

- 行业从 2 个扩到 7 个：新增 `BIGDATA`、`SAAS`、`WEB3-INFRA`、`QUANT`、`INVEST`。
- Role 从 54 个扩到 143 个；自建技能节点从 2 个命名空间扩到 6 个（`ext:ai` `ext:data` `ext:saas` `ext:web3` `ext:quant` `ext:invest`），共 47 个。
- 新增核验：ESCO `2412.5` investment adviser、`2412.6` investment fund manager、`2412.11` venture capitalist、`2421.3` business intelligence manager、`1330.1.1` ICT information and knowledge manager；ESCO 中 "customer success" 无匹配职业。
- 引入 `scripts/build.py` 作为单一数据源；CSV / JSON / 行业文档 / 页面全部生成。
- 新增 `schema/ontology.schema.json`（JSON Schema 2020-12）。
- 新增说明页 `index.html`，含覆盖率、Role 浏览器、扩展技能、核验记录。
- 覆盖状态改为三级编码 A / W / X，四位 ISCO 组编码统一标 `(group)`。

## 0.1.0 — 2026-09-08

- v0 框架：六层结构、字段规范、构建步骤、许可说明。
- 试点行业：AI 大模型公司（24 Role）、Web3 交易所（30 Role）。
- 核验：ESCO 中 blockchain / crypto 职业与技能均为 0；O\*NET `15-1299.07` Blockchain Engineers、`13-2099.01` Financial Quantitative Analysts 存在。
