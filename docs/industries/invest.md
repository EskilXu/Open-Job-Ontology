# 投资机构（VC / PE / 资管 / 投行）（Investment Firms）

> 行业代码 `INVEST` · 行业组：Web3 · 金融 · 投资 · NACE K64/K66 · GB/T 4754 J67
>
> Role 数 15：可挂 9 · 弱挂 6 · 自建 0

本文件由 `scripts/build.py` 生成，修改请改脚本中的数据，不要直接改本文件。

## 职能域（L1）

- Investment（8）
- Portfolio Ops（2）
- Fundraising & IR（3）
- Control（2）

## Role 清单（L4）

### Investment

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-INVEST-001` | 投资分析师<br><small>Investment Analyst</small> | IC1–IC2 | Analyst; 投资分析师 | 2413 (group) · financial analysts | 13-2051.00 · Financial and Investment Analysts | 可挂 | 财务建模; 行业研究; 尽调 |
| `R-INVEST-002` | 投资经理<br><small>Investment Associate</small> | IC2–IC3 | Associate; 投资经理 | 2413 (group) | 13-2051.00 | 可挂 | 项目源; 估值; 交易执行 |
| `R-INVEST-003` | 投资副总裁<br><small>Investment VP</small> | IC4 | VP; 投资副总裁 | 2412.11 · venture capitalist | 13-2051.00 | 可挂 | 主导交易; 条款谈判 |
| `R-INVEST-004` | 投资总监 / 执行董事<br><small>Principal / Executive Director</small> | M2–M3 | Principal; ED; 投资总监 | 2412.11 · venture capitalist | 11-3031.00 | 可挂 | 赛道判断; 投后; 退出 |
| `R-INVEST-005` | 合伙人 / 董事总经理<br><small>Partner / Managing Director</small> | M4–C | Partner; MD; 合伙人 | 2412.11 · venture capitalist | 11-3031.00 | 可挂 | 募资; 投资决策; LP 关系 |
| `R-INVEST-006` | 行业研究员<br><small>Industry Researcher</small> | IC2–IC4 | Sector Analyst; 行业研究 | 2413 (group) | 13-2051.00 | 可挂 | 赛道图谱; 专家访谈 |
| `R-INVEST-007` | 并购 / M&A<br><small>M&A</small> | IC2–M4 | M&A Director; 并购 | 2412 (group) · financial and investment advisers | 13-2051.00 | 弱挂 | 交易结构; 整合 |
| `R-INVEST-008` | 投行 IBD<br><small>Investment Banking</small> | IC1–M3 | IBD Analyst/Associate/VP; 保荐 | 2412 (group) | 13-2051.00 | 弱挂 | IPO/再融资; 承销; 材料 |

### Portfolio Ops

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-INVEST-009` | 投后管理 / 价值创造<br><small>Portfolio Operations</small> | IC3–M3 | Portfolio Ops; 投后; Value Creation | 1219 (group) · business services managers | 11-1021.00 · General and Operations Managers | 弱挂 | 经营改善; 高管招聘; 退出准备 |
| `R-INVEST-010` | 被投企业 CFO（输送岗）<br><small>Portfolio Company CFO</small> | M4–C | CFO; 财务负责人 | 1211 (group) · finance managers | 11-3031.00 | 可挂 | 上市准备; 融资; 内控 |

### Fundraising & IR

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-INVEST-011` | 募资 / IR<br><small>Fundraising & Investor Relations</small> | IC2–M3 | IR; 募资负责人 | 2412.5 · investment adviser | 13-2051.00 | 弱挂 | LP 关系; 基金条款; 路演 |
| `R-INVEST-012` | 资管 / 财富产品经理<br><small>Asset & Wealth Product Manager</small> | IC2–M3 | 资管产品; 财富管理 | 2412.5 · investment adviser | 13-2052.00 · Personal Financial Advisors | 弱挂 | 产品设计; 渠道; 合规 |
| `R-INVEST-013` | 家族办公室投资总监<br><small>Family Office CIO</small> | M2–M4 | FO Investment Director | 2412.6 · investment fund manager | 11-3031.03 | 弱挂 | 资产配置; 另类投资 |

### Control

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-INVEST-014` | 基金风控 / 合规<br><small>Fund Risk & Compliance</small> | IC2–M3 | Compliance; 风控 | 2619.10 · regulatory affairs manager | 13-1041.00 | 可挂 | 基金备案; 利益冲突; 信披 |
| `R-INVEST-015` | 基金财务 / 法务<br><small>Fund Finance & Counsel</small> | IC2–M3 | Fund Accountant; Fund Counsel | 2411 (group) · accountants / 2611 lawyers | 13-2011.00 · Accountants and Auditors | 可挂 | 基金核算; SPA/SHA; 架构 |

## 需自建的技能节点（L3 ext）

| skill_id | 技能 | 类型 | 可挂靠上位节点 |
|---|---|---|---|
| `ext:web3/029` | 代币经济学与项目尽调<br><small>Tokenomics & project due diligence</small> | knowledge | financial analysis |
| `ext:web3/031` | 加密资产会计与审计<br><small>Crypto asset accounting</small> | knowledge | accounting |
| `ext:quant/040` | 组合风险（VaR / 压力测试）<br><small>Portfolio risk</small> | specialized | risk management |
| `ext:quant/041` | 私募基金备案与交易合规<br><small>Private fund compliance</small> | knowledge | regulatory compliance |
| `ext:invest/042` | 财务建模与估值<br><small>Financial modelling & valuation</small> | specialized | financial analysis |
| `ext:invest/043` | 投资尽职调查<br><small>Investment due diligence</small> | specialized | financial analysis |
| `ext:invest/044` | 交易条款与法律文件（SPA / SHA / TS）<br><small>Deal terms & documentation</small> | knowledge | corporate law |
| `ext:invest/045` | LP 募资与基金条款<br><small>LP fundraising & fund terms</small> | knowledge | investment |
| `ext:invest/046` | 投后价值创造<br><small>Portfolio value creation</small> | specialized | business management |
| `ext:invest/047` | 退出路径（IPO / 并购 / S 交易）<br><small>Exit strategies</small> | knowledge | corporate finance |
| `ext:web3/053` | RWA 代币化结构设计<br><small>RWA tokenization structuring</small> | specialized | financial products |
