# Web3 交易所（Crypto Exchanges）

> 行业代码 `WEB3-EX` · 行业组：Web3 · 金融 · 投资 · NACE K66 · GB/T 4754 J69
>
> Role 数 29：可挂 14 · 弱挂 13 · 自建 2

本文件由 `scripts/build.py` 生成，修改请改脚本中的数据，不要直接改本文件。

## 职能域（L1）

- Trading & Markets（5）
- Engineering（8）
- Risk & Compliance（7）
- Product（3）
- Growth（4）
- Finance（2）

## Role 清单（L4）

### Trading & Markets

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-WEB3-EX-001` | 做市策略研究员<br><small>Market Making Quant</small> | IC2–IC5 | Market Maker Quant; 做市量化 | 2413 (group) · financial analysts | 13-2099.01 · Financial Quantitative Analysts | 可挂 | 订单簿建模; 库存风险; 跨所对冲 |
| `R-WEB3-EX-002` | 衍生品交易员<br><small>Derivatives Trader</small> | IC2–IC4 | Derivatives Trader; 合约交易员 | 3311.3 · financial trader | 41-3031.00 · Securities, Commodities, and Financial Services Sales Agents | 可挂 | 永续资金费率; 期权定价 |
| `R-WEB3-EX-003` | 流动性 / 做市商关系<br><small>Liquidity Manager</small> | IC3–M2 | Liquidity Manager; MM Relations | — | — | 自建 | 做市商激励; 返佣 |
| `R-WEB3-EX-004` | 交易系统量化开发<br><small>Quant Developer</small> | IC2–IC4 | Quant Dev | 2512 (group) | 15-1252.00 | 弱挂 | 低延迟; C++/Rust; 回测 |
| `R-WEB3-EX-005` | 交易业务负责人<br><small>Head of Trading</small> | M3–C | Head of Trading; 交易 VP | 1211/1346 (group) · financial managers | 11-3031.00 · Financial Managers | 可挂 | 多市场 P&L |

### Engineering

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-WEB3-EX-006` | 撮合引擎工程师<br><small>Matching Engine Engineer</small> | IC2–IC5 | Matching Engine Eng | 2512 (group) | 15-1252.00 | 弱挂 | 内存撮合; 确定性回放; 微秒级延迟 |
| `R-WEB3-EX-007` | 钱包 / 托管系统工程师<br><small>Wallet & Custody Engineer</small> | IC2–IC5 | Wallet Eng; Custody Eng | 2529 (group) | 15-1299.07 · Blockchain Engineers | 弱挂 | 冷热钱包; MPC/TSS; 多链签名 |
| `R-WEB3-EX-008` | 区块链 / 链上工程师<br><small>Blockchain Engineer</small> | IC1–IC4 | Blockchain Eng; 链上开发 | — | 15-1299.07 · Blockchain Engineers | 弱挂 | 多链节点; 充提币; 链上监控 |
| `R-WEB3-EX-009` | 智能合约工程师<br><small>Smart Contract Engineer</small> | IC2–IC4 | Smart Contract Eng; Solidity | — | 15-1299.07 | 弱挂 | Solidity/Move/Rust; 审计 |
| `R-WEB3-EX-010` | 安全工程师（链上 / 应用）<br><small>Security Engineer</small> | IC2–IC5 | Security Eng; 安全研究员 | 2529 (group) | 15-1212.00 | 可挂 | 合约审计; 私钥安全; 应急响应 |
| `R-WEB3-EX-011` | 反欺诈 / 风控系统工程师<br><small>Anti-fraud Engineer</small> | IC2–IC4 | Anti-fraud Eng; 风控平台 | 2512 (group) | 15-1252.00 | 弱挂 | 实时规则引擎; 图分析 |
| `R-WEB3-EX-012` | 后端 / 平台工程师<br><small>Backend Engineer</small> | IC1–IC4 | Backend Eng | 2512 (group) | 15-1252.00 | 可挂 | 高并发; 多活; 合规隔离 |
| `R-WEB3-EX-013` | CTO / 工程负责人<br><small>CTO</small> | M3–C | CTO; VP Engineering | 1330 (group) | 11-3021.00 | 可挂 | 安全事故处置; 多辖区架构 |

### Risk & Compliance

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-WEB3-EX-014` | 市场风控<br><small>Market Risk Manager</small> | IC2–M3 | Risk Manager; 风控经理 | 2413 (group) | 13-2054.00 · Financial Risk Specialists | 可挂 | 保证金模型; 强平; 极端行情 |
| `R-WEB3-EX-015` | 清算 / 保险基金管理<br><small>Liquidation Risk</small> | IC2–IC4 | Liquidation Risk; 清算风控 | 2413 (group) | 13-2054.00 | 弱挂 | ADL; 保险基金 |
| `R-WEB3-EX-016` | AML / 交易监控分析师<br><small>AML Analyst</small> | IC1–IC3 | AML Analyst; TM Analyst | 3411 (group) · legal and related associate professionals | 13-1041.00 · Compliance Officers | 可挂 | 链上溯源; 可疑交易报告 |
| `R-WEB3-EX-017` | KYC 运营<br><small>KYC Operations</small> | IC1–M2 | KYC Ops; 身份核验 | 4312 (group) · statistical, finance and insurance clerks | 13-1041.00 | 可挂 | 多国证件; EDD; 制裁筛查 |
| `R-WEB3-EX-018` | 合规负责人 / MLRO<br><small>Head of Compliance</small> | M2–C | Head of Compliance; MLRO; CCO | 2619.10 · regulatory affairs manager | 13-1041.00 | 可挂 | FATF Travel Rule; 多辖区牌照 |
| `R-WEB3-EX-019` | 牌照与监管事务<br><small>Licensing & Regulatory Affairs</small> | IC3–M3 | Licensing Lead; Regulatory Affairs | 2619.10 | 13-1041.00 | 可挂 | MiCA CASP（过渡期 2026-07-01 结束）; 香港 VATP; MSB; 稳定币牌照 |
| `R-WEB3-EX-020` | 法务<br><small>Legal Counsel</small> | IC2–C | Legal Counsel; GC | 2611 (group) · lawyers | 23-1011.00 | 可挂 | 代币证券属性; 跨境执法 |

### Product

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-WEB3-EX-021` | 合约 / 衍生品产品经理<br><small>Derivatives Product Manager</small> | IC2–M3 | Futures PM | 1223.1 · product manager | 11-2021.00 | 弱挂 | 合约机制; 风险参数 |
| `R-WEB3-EX-022` | 现货 / 理财产品经理<br><small>Spot & Earn Product Manager</small> | IC2–M3 | Spot PM; Earn PM | 1223.1 · product manager | 11-2021.00 | 弱挂 | 收益产品结构 |
| `R-WEB3-EX-023` | Web3 钱包 / DeFi 产品经理<br><small>Wallet & DeFi Product Manager</small> | IC2–M3 | Wallet PM; DeFi PM | 1223.1 · product manager | — | 弱挂 | 链上交互; Gas; 跨链 |

### Growth

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-WEB3-EX-024` | 上币 / Listing 负责人<br><small>Listing Manager</small> | IC3–M3 | Listing Manager; 上币负责人 | — | — | 自建 | 项目尽调; 代币经济; 法律审查 |
| `R-WEB3-EX-025` | 机构业务 BD<br><small>Institutional BD</small> | IC2–M3 | Institutional BD; VIP | 2431/1221 (group) | 11-2022.00 | 可挂 | 机构接入; OTC; 大宗 |
| `R-WEB3-EX-026` | 区域市场负责人<br><small>Country Manager</small> | M2–M4 | Country Manager; 区域负责人 | 1221 (group) | 11-2022.00 | 弱挂 | 本地牌照; 本地渠道 |
| `R-WEB3-EX-027` | 社区 / KOL 运营<br><small>Community & KOL</small> | IC1–M2 | Community Lead; KOL Manager | 2432 (group) · public relations professionals | 27-3031.00 · Public Relations Specialists | 弱挂 | Telegram/X; 多语言社区 |

### Finance

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-WEB3-EX-028` | 资金 / Treasury<br><small>Treasury Manager</small> | IC3–M3 | Treasury Manager | 1211 (group) · finance managers | 11-3031.00 | 弱挂 | 储备金证明 PoR; 链上资金调度; 稳定币储备与赎回 |
| `R-WEB3-EX-029` | 财务负责人<br><small>CFO</small> | M3–C | CFO; VP Finance | 1211 (group) | 11-3031.00 | 可挂 | 加密资产会计; 审计; 多实体 |

## 需自建的技能节点（L3 ext）

| skill_id | 技能 | 类型 | 可挂靠上位节点 |
|---|---|---|---|
| `ext:web3/018` | 智能合约开发（Solidity / Move / Rust）<br><small>Smart contract development</small> | specialized | software development |
| `ext:web3/019` | 智能合约审计与形式化验证<br><small>Smart contract auditing</small> | specialized | ICT security testing |
| `ext:web3/020` | 多链节点运维与充提币<br><small>Multi-chain node operations</small> | specialized | systems administration |
| `ext:web3/021` | MPC / 门限签名 / 冷热钱包架构<br><small>MPC & custody architecture</small> | specialized | cryptography |
| `ext:web3/024` | 撮合引擎与低延迟交易系统<br><small>Matching engine & low-latency trading</small> | specialized | software development |
| `ext:web3/025` | 永续合约机制（资金费率 / 强平 / ADL）<br><small>Perpetual futures mechanics</small> | knowledge | financial products |
| `ext:web3/026` | 链上分析与交易溯源<br><small>On-chain analytics & tracing</small> | specialized | AML |
| `ext:web3/027` | FATF Travel Rule / VASP 合规<br><small>FATF Travel Rule & VASP compliance</small> | knowledge | regulatory compliance |
| `ext:web3/028` | 多辖区加密牌照（MiCA CASP / VATP / MPI / MSB）<br><small>Multi-jurisdiction crypto licensing</small> | knowledge | regulatory compliance |
| `ext:web3/029` | 代币经济学与项目尽调<br><small>Tokenomics & project due diligence</small> | knowledge | financial analysis |
| `ext:web3/030` | 储备金证明与链上资金管理<br><small>Proof of reserves & on-chain treasury</small> | specialized | treasury management |
| `ext:web3/031` | 加密资产会计与审计<br><small>Crypto asset accounting</small> | knowledge | accounting |
| `ext:web3/032` | DeFi 协议机制（AMM / 借贷 / 清算）<br><small>DeFi protocol mechanics</small> | specialized | financial products |
| `ext:quant/036` | 市场微观结构与订单流<br><small>Market microstructure</small> | knowledge | financial markets |
| `ext:quant/038` | 低延迟系统（内核旁路 / FPGA）<br><small>Low-latency systems</small> | specialized | software optimisation |
| `ext:web3/051` | 稳定币发行合规（GENIUS Act / 香港《稳定币条例》/ MiCA EMT）<br><small>Stablecoin issuance compliance</small> | knowledge | regulatory compliance |
| `ext:web3/052` | 稳定币储备管理与赎回运营<br><small>Stablecoin reserve & redemption operations</small> | specialized | treasury management |
