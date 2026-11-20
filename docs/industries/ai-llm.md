# AI 大模型公司（AI / LLM Labs）

> 行业代码 `AI-LLM` · 行业组：AI · 数据 · 软件 · NACE J62/J63 · GB/T 4754 I65
>
> Role 数 24：可挂 11 · 弱挂 11 · 自建 2

本文件由 `scripts/build.py` 生成，修改请改脚本中的数据，不要直接改本文件。

## 职能域（L1）

- Research（7）
- Engineering（8）
- Product（3）
- Go-to-Market（3）
- Safety & Policy（2）
- Corporate（1）

## Role 清单（L4）

### Research

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-AI-LLM-001` | 预训练研究员<br><small>Pretraining Research Scientist</small> | IC2–IC5 | Research Scientist (Pretraining); 预训练算法研究员 | 2511.10 · ICT intelligent systems designer | 15-1221.00 · Computer and Information Research Scientists | 弱挂 | 分布式训练; 数据配比; scaling law |
| `R-AI-LLM-002` | 后训练 / RLHF 研究员<br><small>Post-training Research Scientist</small> | IC2–IC5 | Post-training RS; 对齐算法工程师 | 2511.10 · ICT intelligent systems designer | 15-1221.00 | 弱挂 | RLHF/DPO/GRPO; 奖励建模; 偏好数据 |
| `R-AI-LLM-003` | 多模态研究员<br><small>Multimodal Research Scientist</small> | IC2–IC5 | Multimodal RS; 视觉语言模型研究员 | 2511.10 | 15-1221.00 | 弱挂 | 扩散模型; 跨模态对齐 |
| `R-AI-LLM-004` | 评测 / Benchmark 研究员<br><small>Evaluation Researcher</small> | IC2–IC4 | Eval Lead; 模型评测负责人; Evals Engineer; AI 评测工程师 | 2511.3 · data scientist | 15-2051.00 · Data Scientists | 弱挂 | 评测集设计; 污染检测 |
| `R-AI-LLM-005` | 研究工程师<br><small>Research Engineer</small> | IC1–IC4 | Research Engineer; 算法工程师 | 2511.10 | 15-1252.00 · Software Developers | 可挂 | 训练框架; 实验平台 |
| `R-AI-LLM-006` | 研究负责人<br><small>Head of Research</small> | M2–M4 | Head of Research; 研究院院长 | 1223.2 · research and development manager | 11-9121.00 · Natural Sciences Managers | 可挂 | 研究方向判断; 发表记录 |
| `R-AI-LLM-023` | 具身智能 / VLA 研究员<br><small>Embodied AI Research Scientist</small> | IC2–IC5 | Embodied AI RS; Robot Foundation Model; 具身大模型算法 | 2511.10 | 15-1221.00 | 弱挂 | VLA 模型; 遥操作数据采集; sim2real |

### Engineering

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-AI-LLM-007` | 训练基建工程师<br><small>Training Infrastructure Engineer</small> | IC2–IC5 | Training Infra; 分布式训练工程师 | 2522 (group) · systems administrators | 15-1244.00 · Network and Computer Systems Administrators | 弱挂 | 万卡集群; 通信优化; 容错 |
| `R-AI-LLM-008` | 推理优化工程师<br><small>Inference Engineer</small> | IC2–IC5 | Inference Engineer; 推理加速 | 2512 (group) · software developers | 15-1252.00 | 弱挂 | vLLM/TensorRT-LLM; 量化; KV cache |
| `R-AI-LLM-009` | 预训练数据工程师<br><small>Pretraining Data Engineer</small> | IC2–IC4 | Data Engineer; 数据管线 | 2511.3 · data scientist (alt: data engineer) | 15-2051.00 | 可挂 | 去重; 质量过滤; 多语种 |
| `R-AI-LLM-010` | 数据标注运营<br><small>Data Annotation Operations</small> | IC1–M2 | Data Ops; 标注体系负责人 | — | — | 自建 | 标注规范; 众包管理; 质量审核 |
| `R-AI-LLM-011` | AI 平台 / MLOps 工程师<br><small>ML Platform Engineer</small> | IC2–IC4 | ML Platform; MLOps | 2511.10 | 15-2051.00 | 弱挂 | 实验追踪; 模型注册; CI/CD |
| `R-AI-LLM-012` | 应用工程师（Agent / RAG）<br><small>AI Application Engineer</small> | IC1–IC4 | AI Application Eng; AI Agent Engineer; Agent 工程师; 智能体开发员（人社部第八批新工种，2026-09） | 2529.8 · knowledge engineer | 15-1252.00 | 可挂 | 检索; 工具调用; 多智能体编排; 评测闭环 |
| `R-AI-LLM-013` | SRE / GPU 集群运维<br><small>SRE (GPU Cluster)</small> | IC2–IC4 | SRE; 集群运维 | 2522 (group) | 15-1244.00 | 弱挂 | K8s; GPU 调度; 成本控制 |
| `R-AI-LLM-014` | 工程负责人<br><small>Head of Engineering</small> | M2–M4 | Head of Engineering; VP Eng | 1330 (group) | 11-3021.00 · Computer and Information Systems Managers | 可挂 | 训推一体架构; 算力预算 |

### Product

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-AI-LLM-015` | 模型产品经理<br><small>Model Product Manager</small> | IC2–M3 | Model PM; API 产品负责人 | 1330.6 · ICT product manager | 11-2021.00 · Marketing Managers | 可挂 | 能力 roadmap; 定价; 开发者体验 |
| `R-AI-LLM-016` | C 端 AI 产品经理<br><small>Consumer AI Product Manager</small> | IC2–M3 | Consumer PM | 1223.1 · product manager | 11-2021.00 | 可挂 | 增长; 留存; 多模态交互 |
| `R-AI-LLM-017` | 开发者关系<br><small>Developer Relations</small> | IC2–M2 | DevRel; Developer Advocate | — | — | 自建 | 技术内容; 社区; SDK 反馈 |

### Go-to-Market

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-AI-LLM-018` | 企业解决方案架构师<br><small>Solutions Architect</small> | IC2–IC4 | Solutions Architect; 售前架构师 | 2434.3 · ICT presales engineer | 15-1299.08 · Computer Systems Engineers/Architects | 可挂 | 私有化部署; 微调交付 |
| `R-AI-LLM-019` | 企业销售<br><small>Enterprise Account Executive</small> | IC2–M3 | Enterprise AE; 大客户销售 | 2434 (group) | 41-4011.00 · Sales Representatives, Technical and Scientific | 可挂 | 算力/Token 计费模式 |
| `R-AI-LLM-024` | 前线部署工程师 FDE<br><small>Forward Deployed Engineer</small> | IC2–IC5 | Forward Deployed Engineer; Forward Deployed AI Engineer; Applied AI Engineer; Deployment Engineer; 驻场 AI 工程师 | 2512 (group) | 15-1252.00 | 弱挂 | 客户现场交付; 智能体落地; 业务流程改造 |

### Safety & Policy

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-AI-LLM-020` | AI 安全 / 红队<br><small>AI Safety & Red Team</small> | IC2–IC4 | Red Team; Safety Researcher | 2529 (group) · database and network professionals n.e.c. (ESCO 将 ICT 安全类职业置于此组) | 15-1299.05 · Information Security Engineers | 弱挂 | 越狱测试; 有害内容评测 |
| `R-AI-LLM-021` | 政策与合规<br><small>AI Policy & Compliance</small> | IC3–M3 | Policy Lead; AI 合规 | 2619.10 · regulatory affairs manager | 13-1041.00 · Compliance Officers | 可挂 | 生成式 AI 备案; AI 生成内容标识; 数据出境; EU AI Act（Omnibus 后时间表） |

### Corporate

| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\*NET 锚点 | 覆盖 | 差异化技能（ext） |
|---|---|---|---|---|---|---|---|
| `R-AI-LLM-022` | 算力采购<br><small>Compute Procurement</small> | IC3–M2 | Compute Procurement | 3323 (group) · buyers | 13-1023.00 · Purchasing Agents | 可挂 | GPU 供应链; 云合同谈判 |

## 需自建的技能节点（L3 ext）

| skill_id | 技能 | 类型 | 可挂靠上位节点 |
|---|---|---|---|
| `ext:ai/001` | 大规模分布式训练<br><small>Large-scale distributed training</small> | specialized | ICT system architecture |
| `ext:ai/002` | RLHF / 偏好优化<br><small>RLHF & preference optimisation</small> | specialized | machine learning |
| `ext:ai/003` | 模型评测与 benchmark 设计<br><small>Model evaluation & benchmark design</small> | specialized | data analysis |
| `ext:ai/004` | 推理优化 / 量化<br><small>Inference optimisation & quantisation</small> | specialized | software optimisation |
| `ext:ai/005` | Prompt / Agent 工程<br><small>Prompt & agent engineering</small> | specialized | — |
| `ext:ai/006` | 预训练数据治理<br><small>Pretraining data governance</small> | specialized | data quality |
| `ext:ai/007` | AI 安全红队<br><small>AI red teaming</small> | specialized | ICT security testing |
| `ext:ai/008` | 生成式 AI 合规（中国备案 / 生成内容标识 / EU AI Act）<br><small>Generative AI compliance</small> | knowledge | regulatory compliance |
| `ext:ai/048` | 多智能体编排与工具调用<br><small>Multi-agent orchestration & tool use</small> | specialized | software development |
| `ext:ai/049` | 客户现场 AI 交付（FDE）<br><small>Forward-deployed AI delivery</small> | specialized | ICT consulting |
| `ext:ai/050` | 具身智能 VLA 与遥操作数据<br><small>Embodied AI: VLA models & teleoperation data</small> | specialized | robotics |
