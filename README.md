# Open-Job-Ontology
用公开职业分类做骨架、用猎头数据填肉的开源岗位本体。 An open job ontology for executive search: ESCO / O*NET as the public skeleton, headhunter data as the private flesh.

## 人力资源价值地图 v0.3

[`overview.html`](overview.html)：综合分析（2026-12-12 更新）——七层价值结构、Total Rewards、行业版图、公共基础设施、日本切入点、Agent 路线、创业者校准、问题清单与两周验证。

静态页面，通过 Vercel 部署；站点根路径 `/` 指向 `overview.html`（之后若加入 `index.html`，根路径会自动改为它）。

## 文档

| 文件 | 内容 |
|---|---|
| [`docs/framework.md`](docs/framework.md) | 框架规范 v0.2：分层（L0–L5）、字段、构建步骤、许可、覆盖状态编码 |
| [`docs/industries/`](docs/industries/) | 7 个行业的 Role 清单（L4）与自建技能（L3 ext）：143 Role，可挂 75 · 弱挂 54 · 自建 14，自建技能 47 |
| [`docs/landscape-2026.md`](docs/landscape-2026.md) | 公共基础设施动态（EU、日本、英、澳、加、新、韩、ILO / OECD），2026-09-15 |
| [`docs/players-2026.md`](docs/players-2026.md) | 国际公司对比：六层 20 家公司、10 个接口，2026-09-15 |
| [`docs/japan-entry-2026-12.md`](docs/japan-entry-2026-12.md) | 日本切入点、Agent 路线与 2026-12 更新日志 |
| [`docs/founder-vs-headhunter.md`](docs/founder-vs-headhunter.md) | 创业者视角 vs 猎头视角：认知差、关键问题、坑与框架 |
| [`docs/review-log.md`](docs/review-log.md) | 准确性复核记录 v0.2.1 |

行业 Role 清单 | 行业代码 | Role | 可挂 | 弱挂 | 自建
---|---|---|---|---|---
[AI 大模型](docs/industries/ai-llm.md) | `AI-LLM` | 22 | 11 | 9 | 2
[大数据 / 数据平台](docs/industries/bigdata.md) | `BIGDATA` | 15 | 9 | 6 | 0
[软件服务 SaaS](docs/industries/saas.md) | `SAAS` | 28 | 22 | 3 | 3
[量化金融](docs/industries/quant.md) | `QUANT` | 15 | 9 | 6 | 0
[投资机构](docs/industries/invest.md) | `INVEST` | 15 | 9 | 6 | 0
[Web3 交易所](docs/industries/web3-ex.md) | `WEB3-EX` | 29 | 14 | 13 | 2
[Web3 基础设施](docs/industries/web3-infra.md) | `WEB3-INFRA` | 19 | 1 | 11 | 7

## 许可

框架与公开层建议以 CC BY 4.0 开源。上游数据署名：O\*NET 31.0 Database by USDOL/ETA, CC BY 4.0；ESCO v1.2.1 © European Commission, CC BY 4.0。
