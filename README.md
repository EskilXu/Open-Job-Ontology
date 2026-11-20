# Open Job Ontology

**用公开职业分类做骨架、用猎头数据填肉的开源岗位本体。**
An open job ontology for executive search: ESCO / O\*NET as the public skeleton, headhunter data as the private flesh.

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)
版本 0.3.0 · 上游 ESCO v1.2.1 · O\*NET 31.0 · 构建 2026-11-20

---

## 这是什么

猎头公司数字化的第一块基础设施：一套跨行业、可追溯、可商用的岗位分类模型。

- **职业层（L2）** 以 ESCO occupation URI 为主键，通过欧盟官方 ESCO–O\*NET crosswalk 挂接 O\*NET 内容模型的维度打分（Skills / Knowledge / Abilities / Work Activities）。
- **技能层（L3）** 以 ESCO skill 为主键；公开体系缺失的技能放进 `ext:` 命名空间自建，并标注可挂靠的上位概念。
- **岗位层（L4）** 是猎头自建的 Role：职业 × 层级 × 行业，含 title 变体、技能权重、隐性要求、薪酬带宽。本仓库开源字段定义和 Role 清单，不开源任何客户 / 候选人数据。
- **职位实例层（L5）** 完全私有。

当前覆盖 7 个试点行业、148 个 Role、54 个自建技能节点：

| 行业 | 代码 | Role | 可挂 | 弱挂 | 自建 |
|---|---|---|---|---|---|
| AI 大模型公司 | `AI-LLM` | 24 | 11 | 11 | 2 |
| 大数据 / 数据平台公司 | `BIGDATA` | 15 | 9 | 6 | 0 |
| 软件服务 SaaS 公司 | `SAAS` | 29 | 22 | 4 | 3 |
| Web3 交易所 | `WEB3-EX` | 29 | 14 | 13 | 2 |
| Web3 基础设施 / 协议 | `WEB3-INFRA` | 21 | 1 | 13 | 7 |
| 量化金融机构 | `QUANT` | 15 | 9 | 6 | 0 |
| 投资机构（VC / PE / 资管 / 投行） | `INVEST` | 15 | 9 | 6 | 0 |

"可挂"指 ESCO 或 O\*NET 有直接对应节点且职业描述覆盖该 Role 的核心工作；"弱挂"指只有上位组或近似节点，或有节点但核心工作不同（如 Web3 衍生品产品经理挂 ESCO product manager）；"自建"指公开体系无节点。Web3 基础设施是压力测试：ESCO 里 blockchain / crypto 的职业和技能都是 0 条。

**0.3.0 市场更新（2026-11-20）**：上游 ESCO v1.2.1 与 O\*NET 31.0 复核后仍为最新版，锚点无需迁移。新增 5 个 Role——前线部署工程师 FDE（AI 大模型、SaaS 各一）、具身智能 / VLA 研究员、RWA 代币化产品经理、稳定币业务负责人；新增 7 个 `ext:` 技能，覆盖多智能体编排、FDE 交付、具身智能、稳定币发行合规与储备运营、RWA 代币化、A 股程序化交易合规。同步了人社部第八批新职业（“智能体开发员”成为新工种）、MiCA 过渡期结束、美国 GENIUS Act 生效日、香港首批稳定币牌照、EU AI Act 高风险义务延期等变化。既有 `role_id` / `skill_id` 全部保持不变，新增项一律追加编号。详见 [CHANGELOG](CHANGELOG.md)。

## 快速开始

```bash
git clone <this-repo>
cd open-job-ontology
python3 scripts/build.py        # 无第三方依赖；重新生成 data/ docs/industries/ index.html
open index.html                 # 浏览 Role、覆盖率、扩展技能
```

`scripts/build.py` 里的 Python 字面量是**唯一数据源**。CSV、JSON、行业文档和网页都由它生成，不要直接改生成物。

## 仓库结构

```
open-job-ontology/
├── README.md                 项目说明
├── LICENSE                   CC BY 4.0
├── ATTRIBUTION.md            上游署名要求
├── CONTRIBUTING.md           贡献与治理规则
├── CHANGELOG.md
├── index.html                说明页（GitHub Pages 直接可用）
├── docs/
│   ├── framework.md          v0 框架：六层结构、字段规范、构建步骤、许可
│   ├── review-log.md         准确性复核与市场更新核验记录
│   └── industries/*.md       7 个行业的 Role 与锚点表（生成）
├── schema/
│   └── ontology.schema.json  JSON Schema：Occupation / Skill / Role / Position
├── data/
│   ├── industries.csv        L0 行业与 NACE / GB/T 映射
│   ├── levels.csv            层级体系 IC1–IC5 / M1–M4 / C
│   ├── roles.csv             L4 Role 清单（生成）
│   ├── ext_skills.csv        ext: 技能节点（生成）
│   ├── verified_anchors.csv  已核验的编码与上游规模数据及其证据
│   └── ontology.json         全量打包（生成）
├── scripts/
│   ├── build.py              单一数据源 → 全部产物
│   └── load_upstream.py      下载 ESCO / O*NET 并建本地表（骨架）
└── site/
    ├── index.template.html   页面模板
    └── artifact.html         body-only 版本（生成）
```

## 怎么用到自己的系统里

1. 用 `scripts/load_upstream.py` 拉 ESCO v1.2.1 CSV、O\*NET 31.x 数据库和 ESCO–O\*NET crosswalk，建三张源表。
2. 把 `data/roles.csv` 里的 `esco` / `onet` 锚点 join 到源表，得到每个 Role 的 ESCO URI、O\*NET 元素打分和 ESCO essential / optional 技能。
3. 按 `schema/ontology.schema.json` 的 `Role` 和 `Position` 定义建私有表，填 title 变体、技能权重、薪酬带宽、成单结果。
4. 从历史 JD 抽取 title → 归一到 Role；用成单数据反算 `skill_weights`。
5. 接入检索 / 匹配，跑对照实验（新标签检索 vs 旧自由文本检索的首屏命中率）。

详细步骤和字段规范见 [docs/framework.md](docs/framework.md)。

## 数据来源与核验

所有写进 `data/verified_anchors.csv` 的 ESCO / O\*NET 编码都在构建日通过 ESCO API（`https://ec.europa.eu/esco/api/search`）或 O\*NET OnLine 页面确认；其余行记录的是各体系的公开规模数据（用于站点"定位"对照表），证据列注明了来源页面与核对日期。未列出的 O\*NET 编码是常见对应关系，加载数据库后请二次核对。四位 ISCO 编码后标 `(group)` 表示挂在职业组，不是具体 ESCO 单元。

- O\*NET Database — https://www.onetcenter.org/database.html
- ESCO — https://esco.ec.europa.eu/en/use-esco/download
- ESCO–O\*NET crosswalk — https://esco.ec.europa.eu/en/about-esco/data-science-and-esco/crosswalk-between-esco-and-onet
- 国家职业分类大典 2022 及人社部历批新职业公告（最近一批：第八批，2026-09-09）— 只引用名称与编码，不复制文本
- 监管与市场事实（MiCA、GENIUS Act、香港稳定币条例、EU AI Act、程序化交易细则、FDE 招聘数据）见 `verified_anchors.csv` 中 `监管` / `市场` 行，用于支撑 Role 与 `ext:` 技能的标签措辞

## 已知缺口

- ESCO 无官方中文；中文标签为本仓库自译，需人工审核。
- 层级体系无公开标准，本仓库的 IC/M/C 只是结构，不对应任何商业等级体系的具体定义。
- 薪酬带宽、来源公司、隐性要求属于私有层，本仓库不提供。
- 新兴岗位（Agent、FDE、具身智能、ZK、DAO、稳定币）在 ESCO / O\*NET 里覆盖滞后，`ext:` 节点需要随上游更新回收。国内侧，“智能体开发员”已作为新工种进入人社部第八批新职业，是 `ext:ai/005`、`ext:ai/048` 的首个回收候选；官方定义与编码发布后再写入映射。
- 监管类技能（牌照、稳定币、AI 合规）时效性强，本版按 2026-11-20 的状态措辞；美国 CLARITY Act 仍未立法，未单列技能节点。

## 许可

本仓库内容采用 [CC BY 4.0](LICENSE)。上游 O\*NET 与 ESCO 同为 CC BY 4.0，署名要求见 [ATTRIBUTION.md](ATTRIBUTION.md)。
