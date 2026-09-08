# 准确性复核记录（v0.2.1，2026-09-08）

三轮复核，每轮一个视角。结论：发现 1 处版本事实错误、1 处计数错误、9 个 Role 锚点漏检（ESCO 其实有直接节点）、1 处 ISCO 组名错误。已全部修正并写入 CHANGELOG。

## 第一轮：外部事实——ESCO 锚点是否真的不存在

方法：对所有标"—"或组级弱挂的 Role，用 ESCO API 逐个复查是否有单元级职业。

| 原状态 | 复查结果 | 处理 |
|---|---|---|
| 产品经理 → "—" | ESCO 有 `1223.1 product manager`、`1330.6 ICT product manager` | 通用 PM 改可挂；Web3 交易所三个领域 PM 挂 `1223.1` 但保持弱挂 |
| 研究负责人 → `1330 (group)` | ESCO 有 `1223.2 research and development manager` | 改可挂 |
| 解决方案架构师 / 售前 → `2434 (group)` | ESCO 有 `2434.3 ICT presales engineer` | 改可挂 |
| 软件架构师 → `2511 (group)` | ESCO 有 `2512.2 software architect` | 改可挂，并纠正组（2512 不是 2511） |
| 产品设计师 → `2513 (group)` | ESCO 有 `2513.3 user interface designer` | 改单元 |
| 用户研究员 → `2431 (group)` | ESCO 有 `2511.18 user experience analyst` | 改可挂，组从 2431 改 2511 |
| 数据分析师 → `2511.3 data scientist` | ESCO 有独立 `2511.2 data analyst` | 改单元 |
| DevOps / SRE → `2522 (group)` | ESCO 搜 "devops" 0 条 | 保持弱挂，记录核验 |
| 2529 组名写作 "ICT security specialists" | ISCO-08 2529 官方名是 "Database and network professionals n.e.c."，ESCO 把 ICT 安全类放在此组 | 改组名 |

未复查到单元的（保持组级）：2512 软件开发（ESCO 有多个单元，但 Role 粒度比单元粗，组级更稳）、2522 系统管理、2413 金融分析、2611 律师、2411 会计、2423 人事、1221 销售经理、3323 采购、4312 金融文员、3411 法律助理。

## 第二轮：外部事实——O\*NET 版本与编码

方法：读 onetcenter.org/db_releases.html；抽查此前未核验的 O\*NET 细分编码页面。

| 项 | 结果 |
|---|---|
| O\*NET 当前版本 | **31.0（2026-08）**。仓库原写 30.3（2026-05 版），全部更正。署名文本按 O\*NET 要求带版本号 |
| `15-1299.08` | Computer Systems Engineers/Architects ✓ |
| `11-3031.03` | Investment Fund Managers ✓ |
| `15-2051.01` | Business Intelligence Analysts ✓ |
| `15-1299.07` / `13-2099.01` | 0.1.0 已核验 ✓ |

其余 O\*NET 编码（约 30 个）仍为常见对应关系，未逐一打开页面；`scripts/load_upstream.py` 加载数据库后会自动列出不匹配项。

## 第三轮：内部一致性与逻辑

| 检查项 | 结果 | 处理 |
|---|---|---|
| CHANGELOG 0.1.0 的 Role 数 | 写 24 + 30 = 54，实际 22 + 29 = 51 | 更正 |
| README 覆盖率表 vs build 输出 | 第一轮修正后数字变化，README 手写表已过时 | 同步为 11/9/2、9/6/0、22/3/3、14/13/2 |
| 覆盖状态判定规则 | 只有编码定义，没写"单元存在但核心工作不同"算什么 | README 补充：可挂 = 单元存在且描述覆盖核心工作；弱挂含"单元存在但核心不同" |
| 层级 `IC4–IC4`（投资副总裁） | 单一层级两字段相同，符合 CONTRIBUTING 规则 | 保留 |
| GB/T 4754 映射 | I65 软件和信息技术服务业、J67 资本市场服务、J69 其他金融业；Web3 交易所在中国无合法对应行业，J69 只是最近似 | 保留，README 已说明只做映射 |
| ESCO "data scientist" alt label 含 "data engineer" | API searchHit 确认 | 保留 |
| ESCO "regulatory affairs manager" alt label 含 "bank compliance officer" | API searchHit 确认 | 保留 |
| 中文标签 | 全部自译，无官方来源 | README 已知缺口已说明 |

## 仍未核验、使用者需自查的

- 约 30 个 O\*NET 细分编码（除已列入 `verified_anchors.csv` 的 8 个）。
- ESCO–O\*NET crosswalk 对每个 Role 的实际映射结果——本仓库只给锚点，不替代 crosswalk 表。
- `ext:` 技能的上位节点提示（parent_hint）是概念名，不是 ESCO URI，加载数据后需要人工对齐。
- 国家职业分类大典编码未填（`cn_dictionary_code` 全空）。
