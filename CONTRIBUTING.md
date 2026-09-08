# 贡献指南 / Contributing

## 原则

1. **单一数据源**。所有 Role、行业、技能节点只在 `scripts/build.py` 里改，然后运行 `python3 scripts/build.py`。PR 里同时包含脚本改动和生成物。
2. **每个锚点都要证据**。新增或修改 ESCO / O\*NET 锚点，必须在 PR 描述里附核验方式，并把编码加进 `VERIFIED` 列表：
   - ESCO：`https://ec.europa.eu/esco/api/search?language=en&type=occupation&text=<term>` 的返回，或 ESCO 网站职业页 URL
   - O\*NET：`https://www.onetonline.org/link/summary/<code>` 页面
3. **四位 ISCO 组编码加 `(group)`**。只有确认了 ESCO 单元编码（如 `2511.3`）才写单元；否则写 `2511 (group)`，覆盖状态最高只能是 W。
4. **不提交私有数据**。薪酬、客户名、候选人信息、具体公司的来源画像一律不进仓库。`typical_source_companies` 只允许写类型（"头部 Fabless"），不写公司名。
5. **中文标签标注来源**。ESCO 无官方中文，自译标签在 PR 里注明"自译"，欢迎修正。

## 新增一个行业

1. 在 `INDUSTRIES` 加一行：内部代码、中英文名、行业组、NACE、GB/T 4754 映射。
2. 在 `R` 段按职能域加 Role，每条填齐 11 个字段；覆盖状态按上面第 3 条判定。
3. 在 `EXT` 加该行业的自建技能，`industries` 字段用 `;` 分隔可复用的行业。
4. 运行 build，检查 `docs/industries/<code>.md` 和 `index.html` 的覆盖率卡片。

## 新增一个 Role

- `name_zh` 用行业内最通用的叫法；客户实际用的其他 title 放 `title_variants`。
- `level_min`/`level_max` 用 `data/levels.csv` 里的编码；单一层级两个字段写同一个值。
- `ext_skills` 只写该 Role 区别于同职业其他 Role 的技能，通用技能不写。

## 治理

- 每个行业有一位 maintainer，负责该行业 PR 的合并和季度 title 变体更新。
- ESCO / O\*NET 发布新版本后，检查 `ext:` 节点能否回收到上游新节点，能回收的在 CHANGELOG 记录映射。
- 破坏性变更（删除 Role、改 role_id）需要 major 版本号。

## 版本

语义化版本。`0.x` 期间 minor 版本可能调整字段名。
