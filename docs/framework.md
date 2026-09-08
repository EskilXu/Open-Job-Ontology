# 框架规范（Open Job Ontology v0.2）

> 本文件是仓库的规范性文档；行业 Role 清单见 `docs/industries/`，字段的机器可读定义见 `schema/ontology.schema.json`。

> 目标：用公开、可商用的标准做骨架（O\*NET 出维度，ESCO 出职业–技能映射，二者已有官方 crosswalk），猎头自有数据填肉。本框架本身建议以 CC BY 4.0 开源，与上游许可一致。

---

## 0. 设计原则

1. **不自造分类树**。职业节点以 ESCO 为主键，通过官方 ESCO↔O\*NET crosswalk 挂接 O\*NET 维度；国内合规对齐《国家职业分类大典 2022》只做映射，不做主键。
2. **公开层与私有层分离**。公开层（L0–L3）可开源；私有层（L4+）是猎头数据资产，不开源，但字段定义开源。
3. **每个节点必须可追溯**。记录来源（source）、版本（source_version）、置信度（confidence）、更新时间。
4. **技能是多对多**。岗位↔技能不做树，做带权重的边（essential / optional，ESCO 原生区分）。

---

## 1. 分层结构

| 层 | 名称 | 主键来源 | 数量级 | 开源 |
|---|---|---|---|---|
| L0 | 行业 (Industry) | NACE Rev.2 / 国民经济行业分类 GB/T 4754 | ~20 大类 | 是 |
| L1 | 职能域 (Career Area) | ESCO 一级（对齐 ISCO-08 大类）+ Lightcast Career Area 参考 | ~10–20 | 是 |
| L2 | 职业 (Occupation) | **ESCO occupation URI**（主键），挂 O\*NET-SOC code、大典编码 | ~3,000 | 是 |
| L3 | 技能/知识 (Skill & Knowledge) | **ESCO skill URI**（主键），挂 O\*NET Skills/Knowledge/Abilities 元素 ID | ~14,000 | 是 |
| L4 | 岗位 (Role) | 自有：职业 × 层级 × 行业 | 猎头自建 | 字段开源，数据私有 |
| L5 | 职位实例 (Position / JD) | 自有：某客户某时点的具体 JD | 猎头自建 | 私有 |

**核心关系**

```
Industry ──has──► Role ◄──instance_of── Position(JD)
                    │
                    ├──is_a──► Occupation(ESCO) ──crosswalk──► O*NET-SOC / 大典
                    │
                    └──requires(weight)──► Skill(ESCO) ──crosswalk──► O*NET element
```

---

## 2. 字段规范

### 2.1 Occupation（L2，来自 ESCO）

| 字段 | 类型 | 来源 | 说明 |
|---|---|---|---|
| occ_id | URI | ESCO | `http://data.europa.eu/esco/occupation/...` |
| isco_code | string | ESCO | ISCO-08 四位码 |
| onet_soc_code | string[] | ESCO–O\*NET crosswalk | 多对多 |
| cn_dictionary_code | string | 人工映射 | 大典 2022 编码，可为空 |
| label_en / label_zh | string | ESCO 28 语（无中文，需自译） | 中文标签需人工审核 |
| alt_labels | string[] | ESCO | 别名，用于 JD 归一 |
| description | text | ESCO | |
| essential_skills | skill_id[] | ESCO | 必备 |
| optional_skills | skill_id[] | ESCO | 可选 |

### 2.2 Occupation 维度打分（L2 扩展，来自 O\*NET）

O\*NET 内容模型六大域，每域下元素按 Importance (1–5) 和 Level (0–7) 打分。v0 只取四域：

| 域 | O\*NET 文件 | 元素数 | 用途 |
|---|---|---|---|
| Skills | Skills.txt | 35 | 通用能力（批判性思维、谈判…） |
| Knowledge | Knowledge.txt | 33 | 知识领域（经济学、工程…） |
| Abilities | Abilities.txt | 52 | 认知/身体能力 |
| Work Activities | Work Activities.txt | 41 | 工作活动（分析数据、指导他人…） |

暂不取：Work Context、Interests、Work Values（对猎头匹配贡献低）。

字段：`{occ_id, element_id, scale (IM|LV), value, source_version: "O*NET 31.0"}`

### 2.3 Skill（L3，来自 ESCO）

| 字段 | 类型 | 说明 |
|---|---|---|
| skill_id | URI | ESCO skill URI |
| skill_type | enum | `skill` / `knowledge` / `language` / `transversal`（ESCO 原生） |
| reusability | enum | `transversal` / `cross-sector` / `sector-specific` / `occupation-specific`（ESCO 原生） |
| onet_element_id | string[] | 映射到 O\*NET 元素，可为空 |
| label_en / label_zh / alt_labels | | 同上 |
| broader_skills | skill_id[] | ESCO 技能层级 |

### 2.4 Role（L4，猎头自建——这是差异化所在）

| 字段 | 类型 | 说明 |
|---|---|---|
| role_id | string | 内部主键 |
| occ_id | URI | 归属 ESCO 职业 |
| industry_code | string | L0 |
| level | enum | `IC1–IC5` / `M1–M4`（Lead→VP）/ `C`（CxO），见 `data/levels.csv`。只借用商业等级体系的结构，不复制其定义 |
| title_variants | string[] | 客户实际用的 title（"产品总监"/"Head of Product"/"产品线负责人"） |
| skill_weights | {skill_id: 0–1}[] | 在 ESCO essential/optional 基础上按成单数据校准的权重 |
| implicit_requirements | text[] | 隐性要求（"必须有 0→1 经验"、"需带过 50 人团队"）——JD 上不写但顾问知道 |
| typical_source_companies | string[] | 常见来源公司/公司类型 |
| typical_next_roles | role_id[] | 职业路径下一步 |
| comp_band | {currency, region, p25, p50, p75, base/total, as_of} | 薪酬带宽，时间戳和地区必填（Web3 / 量化按辖区差异极大） |
| owner | string | 维护责任人（治理必需） |
| confidence | 0–1 | 数据支撑度 |
| updated_at | date | |

### 2.5 Position / JD（L5，实例）

| 字段 | 说明 |
|---|---|
| position_id, client_id, role_id | 关联 |
| raw_jd | 原文 |
| extracted_skills | {skill_id, evidence_span, confidence}[] |
| extracted_level | 抽取的层级 + 置信度 |
| comp_offered | 实际薪酬 |
| outcome | 成单/流失/撤单 + 周期天数 |
| placed_candidate_profile | 脱敏后的成功候选人画像（来源公司、年限、技能） |

`outcome` 和 `placed_candidate_profile` 是反哺 L4 权重的唯一来源，缺失则 Role 层无法校准。

---

## 3. 构建步骤（v0，4–8 周）

| 周 | 动作 | 产出 |
|---|---|---|
| 1 | 下载 ESCO v1.2.1 CSV/RDF、O\*NET 31.x 数据库、ESCO–O\*NET crosswalk 表 | 三张源表入库 |
| 1–2 | 以 ESCO occupation 为主键建 L2，join crosswalk 挂 O\*NET 码，join O\*NET 四域打分 | L2 + 维度表 |
| 2 | 加载 ESCO skills 及 occupation–skill 关系（essential/optional） | L3 + 关系表 |
| 2–3 | 选一个试点行业，圈出该行业相关 ESCO 职业（通常 30–80 个），人工翻译中文标签 + 别名 | 中文标签表 |
| 3–4 | 从历史 JD 抽取 title 变体、技能、层级，聚类到 Role | L4 初版（试点行业 50–150 个 Role） |
| 4–6 | 顾问访谈补隐性要求、来源公司、薪酬带宽；成单数据反算 skill_weights | L4 校准版 |
| 6–8 | 接入检索/匹配，跑对照实验：新流程 vs 旧流程的候选人命中率 | 验证报告 |

---

## 4. 许可与合规

| 数据 | 许可 | 要求 |
|---|---|---|
| O\*NET 31.x Database | CC BY 4.0 | 署名须含版本号，例："O\*NET 31.0 Database by USDOL/ETA, CC BY 4.0" |
| ESCO v1.2.1 | CC BY 4.0（欧盟 Europa 内容通用许可） | 署名 European Commission |
| ESCO–O\*NET crosswalk | 随 ESCO 发布 | 同上 |
| 国家职业分类大典 | 政府出版物，未见明确开放许可 | 只用编码做映射，不复制描述文本 |
| 本框架 | 建议 CC BY 4.0 | 与上游兼容 |

私有层（L4/L5）含客户和候选人信息，受《个人信息保护法》约束，`placed_candidate_profile` 必须脱敏且不对外。

---

## 5. 最小 JSON 示例（一个 Role）

```json
{
  "role_id": "R-SEMI-PM-M3-001",
  "occ_id": "http://data.europa.eu/esco/occupation/<uuid>",
  "occ_label_zh": "产品经理",
  "crosswalk": {"onet_soc": ["11-2021.00"], "isco08": "1221", "cn_dictionary": "2-06-07-xx"},
  "industry_code": "C39",
  "level": "M3",
  "title_variants": ["产品总监", "Head of Product", "产品线负责人"],
  "skill_weights": [
    {"skill_id": "esco:skill/<uuid-roadmap>", "label_zh": "产品路线图规划", "type": "essential", "weight": 0.92},
    {"skill_id": "esco:skill/<uuid-semi>", "label_zh": "半导体制程知识", "type": "essential", "weight": 0.85}
  ],
  "onet_dimensions_top": [
    {"element_id": "2.B.1.a", "name": "Judgment and Decision Making", "importance": 4.5}
  ],
  "implicit_requirements": ["需有 fab 端客户对接经验", "带过 ≥10 人团队"],
  "typical_source_companies": ["<类型：IDM / Fabless 头部>"],
  "comp_band": {"currency": "CNY", "p25": 900000, "p50": 1200000, "p75": 1600000, "basis": "total", "as_of": "2026-06"},
  "owner": "consultant_id",
  "confidence": 0.7,
  "updated_at": "2026-09-08"
}
```

---

## 6. 覆盖状态编码

| 码 | 含义 | 判定 |
|---|---|---|
| A 可挂 | ESCO 或 O\*NET 有直接对应节点 | 写得出 ESCO 单元编码或 O\*NET 细分编码 |
| W 弱挂 | 只能挂上位职业组或近似节点 | 四位 ISCO 组编码 `(group)`，或语义相近但不等价 |
| X 自建 | 公开体系无节点 | 两侧均为 `—`，技能放 `ext:` 命名空间 |

## 7. 已知缺口（v0 不解决，v1 再说）

- ESCO 无官方中文，翻译质量决定 JD 归一效果，是最大的人力成本。
- ESCO/O\*NET 对新兴岗位（AI 应用、具身智能）覆盖滞后，L4 需允许"无 ESCO 父节点"的临时 Role。
- 层级体系无公开标准，Radford/Mercer 是商业产品，v0 只能借用其结构不复制内容。
- 中国区薪酬没有开放数据源，comp_band 只能来自自有成单。

---

## 数据源

- O\*NET Database: https://www.onetcenter.org/database.html （许可：https://www.onetcenter.org/license_db.html）
- O\*NET Content Model: https://www.onetcenter.org/content.html
- ESCO 下载: https://esco.ec.europa.eu/en/use-esco/download
- ESCO 版本说明: https://esco.ec.europa.eu/en/about-esco/escopedia/escopedia/esco-versions
- ESCO–O\*NET crosswalk: https://esco.ec.europa.eu/en/about-esco/data-science-and-esco/crosswalk-between-esco-and-onet
- ESCO–O\*NET 技术报告: https://esco.ec.europa.eu/system/files/2022-12/ONET%20ESCO%20Technical%20Report.pdf
- O\*NET Crosswalk Files: https://www.onetcenter.org/crosswalks.html
- 国家职业分类大典 2022: http://www.news.cn/politics/2022-09/28/c_1129039796.htm
