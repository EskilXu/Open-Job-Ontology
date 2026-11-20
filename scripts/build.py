#!/usr/bin/env python3
"""
Open Job Ontology — build script
Single source of truth: the Python literals below.
Outputs: data/*.csv, data/ontology.json, docs/industries/*.md, index.html (from site/index.template.html)
Run: python3 scripts/build.py
"""
import csv, json, os, io
from collections import OrderedDict, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION = "0.3.0"
BUILD_DATE = "2026-11-20"

# ---------------------------------------------------------------- levels
LEVELS = [
    ("IC1", "初级个人贡献者", "Junior IC", 1),
    ("IC2", "中级个人贡献者", "Mid IC", 2),
    ("IC3", "高级个人贡献者", "Senior IC", 3),
    ("IC4", "资深 / Staff", "Staff IC", 4),
    ("IC5", "首席 / Principal", "Principal IC", 5),
    ("M1", "组长 / Lead", "Team Lead", 3),
    ("M2", "经理", "Manager", 4),
    ("M3", "总监", "Director", 5),
    ("M4", "副总裁", "VP", 6),
    ("C", "高管 / CxO", "C-level", 7),
]

# ---------------------------------------------------------------- industries (L0)
INDUSTRIES = OrderedDict([
    ("AI-LLM",     dict(zh="AI 大模型公司",        en="AI / LLM Labs",                 nace="J62/J63", gbt="I65", group="AI · 数据 · 软件")),
    ("BIGDATA",    dict(zh="大数据 / 数据平台公司", en="Big Data & Data Platforms",     nace="J62/J63", gbt="I65", group="AI · 数据 · 软件")),
    ("SAAS",       dict(zh="软件服务 SaaS 公司",    en="SaaS Software",                 nace="J62",     gbt="I65", group="AI · 数据 · 软件")),
    ("WEB3-EX",    dict(zh="Web3 交易所",           en="Crypto Exchanges",              nace="K66",     gbt="J69", group="Web3 · 金融 · 投资")),
    ("WEB3-INFRA", dict(zh="Web3 基础设施 / 协议",  en="Web3 Infrastructure & Protocols", nace="J62", gbt="I65", group="Web3 · 金融 · 投资")),
    ("QUANT",      dict(zh="量化金融机构",          en="Quantitative Finance",          nace="K66",     gbt="J67", group="Web3 · 金融 · 投资")),
    ("INVEST",     dict(zh="投资机构（VC / PE / 资管 / 投行）", en="Investment Firms",  nace="K64/K66", gbt="J67", group="Web3 · 金融 · 投资")),
])

# ---------------------------------------------------------------- coverage codes
COVERAGE = {
    "A": ("可挂", "anchored", "ESCO 或 O*NET 有直接对应节点"),
    "W": ("弱挂", "weak",     "只能挂到上位节点或近似节点，L4 需自定义"),
    "X": ("自建", "extension","公开体系无节点，用 ext: 命名空间自建"),
}

# ---------------------------------------------------------------- roles (L4)
# (industry, function, name_zh, name_en, lvl_min, lvl_max, title_variants, esco, onet, coverage, ext_skills)
# esco/onet: "code · title" ; group-level ISCO codes are 4 digits with no unit suffix and are marked (group)
R = []
def add(ind, fn, zh, en, lo, hi, variants, esco, onet, cov, skills):
    R.append(dict(industry=ind, function=fn, name_zh=zh, name_en=en, level_min=lo, level_max=hi,
                  title_variants=variants, esco=esco, onet=onet, coverage=cov, ext_skills=skills))

# ======== AI-LLM ========
I="AI-LLM"
add(I,"Research","预训练研究员","Pretraining Research Scientist","IC2","IC5","Research Scientist (Pretraining); 预训练算法研究员","2511.10 · ICT intelligent systems designer","15-1221.00 · Computer and Information Research Scientists","W","分布式训练; 数据配比; scaling law")
add(I,"Research","后训练 / RLHF 研究员","Post-training Research Scientist","IC2","IC5","Post-training RS; 对齐算法工程师","2511.10 · ICT intelligent systems designer","15-1221.00","W","RLHF/DPO/GRPO; 奖励建模; 偏好数据")
add(I,"Research","多模态研究员","Multimodal Research Scientist","IC2","IC5","Multimodal RS; 视觉语言模型研究员","2511.10","15-1221.00","W","扩散模型; 跨模态对齐")
add(I,"Research","评测 / Benchmark 研究员","Evaluation Researcher","IC2","IC4","Eval Lead; 模型评测负责人; Evals Engineer; AI 评测工程师","2511.3 · data scientist","15-2051.00 · Data Scientists","W","评测集设计; 污染检测")
add(I,"Research","研究工程师","Research Engineer","IC1","IC4","Research Engineer; 算法工程师","2511.10","15-1252.00 · Software Developers","A","训练框架; 实验平台")
add(I,"Research","研究负责人","Head of Research","M2","M4","Head of Research; 研究院院长","1223.2 · research and development manager","11-9121.00 · Natural Sciences Managers","A","研究方向判断; 发表记录")
add(I,"Engineering","训练基建工程师","Training Infrastructure Engineer","IC2","IC5","Training Infra; 分布式训练工程师","2522 (group) · systems administrators","15-1244.00 · Network and Computer Systems Administrators","W","万卡集群; 通信优化; 容错")
add(I,"Engineering","推理优化工程师","Inference Engineer","IC2","IC5","Inference Engineer; 推理加速","2512 (group) · software developers","15-1252.00","W","vLLM/TensorRT-LLM; 量化; KV cache")
add(I,"Engineering","预训练数据工程师","Pretraining Data Engineer","IC2","IC4","Data Engineer; 数据管线","2511.3 · data scientist (alt: data engineer)","15-2051.00","A","去重; 质量过滤; 多语种")
add(I,"Engineering","数据标注运营","Data Annotation Operations","IC1","M2","Data Ops; 标注体系负责人","—","—","X","标注规范; 众包管理; 质量审核")
add(I,"Engineering","AI 平台 / MLOps 工程师","ML Platform Engineer","IC2","IC4","ML Platform; MLOps","2511.10","15-2051.00","W","实验追踪; 模型注册; CI/CD")
add(I,"Engineering","应用工程师（Agent / RAG）","AI Application Engineer","IC1","IC4","AI Application Eng; AI Agent Engineer; Agent 工程师; 智能体开发员（人社部第八批新工种，2026-09）","2529.8 · knowledge engineer","15-1252.00","A","检索; 工具调用; 多智能体编排; 评测闭环")
add(I,"Engineering","SRE / GPU 集群运维","SRE (GPU Cluster)","IC2","IC4","SRE; 集群运维","2522 (group)","15-1244.00","W","K8s; GPU 调度; 成本控制")
add(I,"Engineering","工程负责人","Head of Engineering","M2","M4","Head of Engineering; VP Eng","1330 (group)","11-3021.00 · Computer and Information Systems Managers","A","训推一体架构; 算力预算")
add(I,"Product","模型产品经理","Model Product Manager","IC2","M3","Model PM; API 产品负责人","1330.6 · ICT product manager","11-2021.00 · Marketing Managers","A","能力 roadmap; 定价; 开发者体验")
add(I,"Product","C 端 AI 产品经理","Consumer AI Product Manager","IC2","M3","Consumer PM","1223.1 · product manager","11-2021.00","A","增长; 留存; 多模态交互")
add(I,"Product","开发者关系","Developer Relations","IC2","M2","DevRel; Developer Advocate","—","—","X","技术内容; 社区; SDK 反馈")
add(I,"Go-to-Market","企业解决方案架构师","Solutions Architect","IC2","IC4","Solutions Architect; 售前架构师","2434.3 · ICT presales engineer","15-1299.08 · Computer Systems Engineers/Architects","A","私有化部署; 微调交付")
add(I,"Go-to-Market","企业销售","Enterprise Account Executive","IC2","M3","Enterprise AE; 大客户销售","2434 (group)","41-4011.00 · Sales Representatives, Technical and Scientific","A","算力/Token 计费模式")
add(I,"Safety & Policy","AI 安全 / 红队","AI Safety & Red Team","IC2","IC4","Red Team; Safety Researcher","2529 (group) · database and network professionals n.e.c. (ESCO 将 ICT 安全类职业置于此组)","15-1299.05 · Information Security Engineers","W","越狱测试; 有害内容评测")
add(I,"Safety & Policy","政策与合规","AI Policy & Compliance","IC3","M3","Policy Lead; AI 合规","2619.10 · regulatory affairs manager","13-1041.00 · Compliance Officers","A","生成式 AI 备案; AI 生成内容标识; 数据出境; EU AI Act（Omnibus 后时间表）")
add(I,"Corporate","算力采购","Compute Procurement","IC3","M2","Compute Procurement","3323 (group) · buyers","13-1023.00 · Purchasing Agents","A","GPU 供应链; 云合同谈判")
# v0.3.0 additions (appended to keep role_id stable)
add(I,"Research","具身智能 / VLA 研究员","Embodied AI Research Scientist","IC2","IC5","Embodied AI RS; Robot Foundation Model; 具身大模型算法","2511.10","15-1221.00","W","VLA 模型; 遥操作数据采集; sim2real")
add(I,"Go-to-Market","前线部署工程师 FDE","Forward Deployed Engineer","IC2","IC5","Forward Deployed Engineer; Forward Deployed AI Engineer; Applied AI Engineer; Deployment Engineer; 驻场 AI 工程师","2512 (group)","15-1252.00","W","客户现场交付; 智能体落地; 业务流程改造")

# ======== BIGDATA ========
I="BIGDATA"
add(I,"Platform Engineering","数据平台架构师","Data Platform Architect","IC4","IC5","Data Platform Architect; 数据架构师","2511 (group) · systems analysts","15-1243.00 · Database Architects","A","湖仓一体; 元数据; 多租户")
add(I,"Platform Engineering","分布式存储 / 计算内核工程师","Distributed Systems Kernel Engineer","IC2","IC5","Kernel Engineer; 存储引擎研发","2512 (group)","15-1252.00","W","一致性协议; 列存; 向量化执行")
add(I,"Platform Engineering","数据库内核研发","Database Kernel Engineer","IC2","IC5","DB Kernel; 数据库研发","2521 (group) · database designers and administrators","15-1243.00","W","查询优化器; 事务; 分布式 SQL")
add(I,"Platform Engineering","实时计算 / 流处理工程师","Streaming Engineer","IC2","IC4","Flink Engineer; 实时计算","2512 (group)","15-1252.00","W","Flink/Kafka; 状态管理; Exactly-once")
add(I,"Platform Engineering","机器学习平台工程师","ML Platform Engineer","IC2","IC4","ML Platform; 特征平台","2511.10 · ICT intelligent systems designer","15-2051.00","W","特征存储; 在线推理; A/B")
add(I,"Data Engineering","数据仓库工程师","Data Warehouse Engineer","IC1","IC4","数仓工程师; DW Engineer","2521 (group)","15-1243.00","A","维度建模; 分层; 血缘")
add(I,"Data Engineering","数据工程师 / ETL","Data Engineer","IC1","IC4","Data Engineer; ETL 工程师","2511.3 · data scientist (alt: data engineer)","15-2051.00","A","Spark; Airflow; 数据质量")
add(I,"Analytics","数据分析师","Data Analyst","IC1","IC4","Data Analyst; 业务分析师","2511.2 · data analyst","15-2051.01 · Business Intelligence Analysts","A","SQL; 归因; 实验设计")
add(I,"Analytics","BI / 商业智能","Business Intelligence","IC2","M3","BI Engineer; BI 负责人","2421.3 · business intelligence manager","15-2051.01","A","语义层; 自助分析")
add(I,"Analytics","数据科学家","Data Scientist","IC2","IC5","Data Scientist; 算法专家","2511.3 · data scientist","15-2051.00 · Data Scientists","A","因果推断; 预测建模")
add(I,"Governance","数据治理 / 数据资产","Data Governance","IC3","M3","Data Governance Lead; 数据资产管理","1330.1.1 · ICT information and knowledge manager","11-3021.00","W","主数据; 数据标准; 数据目录")
add(I,"Governance","数据安全 / 隐私合规","Data Security & Privacy","IC3","M3","Data Security; 隐私合规","2529 (group)","15-1212.00 · Information Security Analysts","A","脱敏; 分级分类; PIPL/GDPR")
add(I,"Product & GTM","数据产品经理","Data Product Manager","IC2","M3","Data PM; 数据平台产品","1330.6 · ICT product manager","11-2021.00","A","指标体系; 数据 API")
add(I,"Product & GTM","数据解决方案架构师","Data Solutions Architect","IC2","IC4","Solutions Architect; 售前架构","2434.3 · ICT presales engineer","15-1299.08","A","POC; 迁移方案")
add(I,"Leadership","数据业务负责人 / CDO","Chief Data Officer","M3","C","CDO; 数据中台负责人","1330 (group)","11-3021.00","W","数据战略; 组织数据文化")

# ======== SAAS ========
I="SAAS"
add(I,"Engineering","后端工程师","Backend Engineer","IC1","IC4","Backend Engineer; 服务端开发","2512 (group) · software developers","15-1252.00 · Software Developers","A","多租户; API 设计; 可观测性")
add(I,"Engineering","前端工程师","Frontend Engineer","IC1","IC4","Frontend Engineer; Web 前端","2513 (group) · web and multimedia developers","15-1254.00 · Web Developers","A","React/Vue; 设计系统; 性能")
add(I,"Engineering","全栈工程师","Full-stack Engineer","IC1","IC4","Full-stack","2512 (group)","15-1252.00","A","")
add(I,"Engineering","移动端工程师","Mobile Engineer","IC1","IC4","iOS/Android; 移动端开发","2512 (group)","15-1252.00","A","")
add(I,"Engineering","测试开发 / QA","QA Engineer","IC1","IC4","SDET; 测试开发","2519 (group) · software and applications developers n.e.c.","15-1253.00 · Software Quality Assurance Analysts and Testers","A","自动化测试; 质量门禁")
add(I,"Engineering","DevOps / SRE","DevOps / SRE","IC2","IC4","DevOps; SRE; 平台工程","2522 (group)","15-1244.00","W","IaC; K8s; SLO")
add(I,"Engineering","安全工程师","Security Engineer","IC2","IC4","Security Engineer; 应用安全","2529 (group)","15-1212.00","A","SOC2/ISO27001; 应用安全")
add(I,"Engineering","架构师","Software Architect","IC4","IC5","Architect; 首席架构师","2512.2 · software architect","15-1299.08 · Computer Systems Engineers/Architects","A","微服务; 演进式架构")
add(I,"Engineering","工程经理","Engineering Manager","M1","M3","EM; 研发经理","1330 (group)","11-3021.00","A","")
add(I,"Engineering","CTO / 研发负责人","CTO","M4","C","CTO; VP Engineering","1330 (group)","11-3021.00","A","技术战略; 研发效能")
add(I,"Product & Design","产品经理","Product Manager","IC2","M3","PM; 产品负责人","1330.6 · ICT product manager","11-2021.00","A","PRD; 优先级; 数据驱动")
add(I,"Product & Design","产品设计师 / UX","Product Designer","IC1","IC4","UX Designer; 交互设计","2513.3 · user interface designer","15-1255.00 · Web and Digital Interface Designers","A","设计系统; 可用性测试")
add(I,"Product & Design","用户研究员","User Researcher","IC2","IC4","UX Researcher","2511.18 · user experience analyst","13-1161.00 · Market Research Analysts","A","可用性测试; 访谈")
add(I,"Product & Design","产品运营 / 增长","Growth","IC2","M3","Growth; 产品运营; PLG","—","—","X","激活/留存; 实验; PLG")
add(I,"Customer","客户成功经理","Customer Success Manager","IC1","M3","CSM; 客户成功","—","—","X","续费; NRR; 健康度")
add(I,"Customer","实施 / 交付顾问","Implementation Consultant","IC1","M2","Implementation; 交付顾问","2511 (group) · systems analysts","15-1211.00 · Computer Systems Analysts","W","上线交付; 配置; 培训")
add(I,"Customer","技术支持","Technical Support","IC1","M2","Support Engineer; 技术支持","3512 (group) · ICT user support technicians","15-1232.00 · Computer User Support Specialists","A","")
add(I,"Sales","售前 / 解决方案","Solutions Engineer","IC2","IC4","SE; 售前顾问","2434.3 · ICT presales engineer","41-9031.00 · Sales Engineers","A","POC; 竞品对比")
add(I,"Sales","SDR / BDR","Sales Development Rep","IC1","IC2","SDR; BDR; 商机开发","2434 (group)","41-4012.00 · Sales Representatives","A","")
add(I,"Sales","客户经理 AE","Account Executive","IC2","M3","AE; 大客户经理","2434 (group)","41-4011.00","A","MEDDIC; 多线程")
add(I,"Sales","渠道 / 合作伙伴","Partnerships","IC2","M3","Channel; Partner Manager","1221 (group) · sales and marketing managers","11-2022.00 · Sales Managers","W","")
add(I,"Sales","销售负责人 / CRO","Head of Sales","M3","C","CRO; VP Sales","1221 (group)","11-2022.00","A","Pipeline; 预测; 定价")
add(I,"Marketing","产品营销","Product Marketing","IC2","M3","PMM","2431 (group)","13-1161.00","A","定位; 发布; 竞品")
add(I,"Marketing","需求增长 / 数字营销","Demand Generation","IC2","M3","Demand Gen; 数字营销","2431 (group)","13-1161.00","A","SEO/SEM; 内容; MQL")
add(I,"Operations","收入运营 RevOps","Revenue Operations","IC2","M3","RevOps; 销售运营","—","—","X","CRM; 漏斗; 佣金")
add(I,"Operations","FP&A / 财务","FP&A","IC2","M3","FP&A; 财务经理","2411 (group) · accountants","13-2051.00 · Financial and Investment Analysts","A","ARR/NRR; 单位经济")
add(I,"Operations","HRBP","HR Business Partner","IC2","M3","HRBP","2423 (group) · personnel and careers professionals","13-1071.00 · Human Resources Specialists","A","")
add(I,"Operations","法务 / 数据合规","Legal & Privacy","IC2","M3","Legal Counsel; DPO","2611 (group) · lawyers","23-1011.00 · Lawyers","A","SaaS 合同; DPA; 跨境数据")
# v0.3.0 additions (appended to keep role_id stable)
add(I,"Customer","AI 部署工程师（FDE）","Forward Deployed Engineer","IC2","IC4","FDE; AI Deployment Engineer; Applied AI Engineer","2512 (group)","15-1252.00","W","客户现场交付; 智能体落地; 集成与数据接入")

# ======== WEB3-EX ========
I="WEB3-EX"
add(I,"Trading & Markets","做市策略研究员","Market Making Quant","IC2","IC5","Market Maker Quant; 做市量化","2413 (group) · financial analysts","13-2099.01 · Financial Quantitative Analysts","A","订单簿建模; 库存风险; 跨所对冲")
add(I,"Trading & Markets","衍生品交易员","Derivatives Trader","IC2","IC4","Derivatives Trader; 合约交易员","3311.3 · financial trader","41-3031.00 · Securities, Commodities, and Financial Services Sales Agents","A","永续资金费率; 期权定价")
add(I,"Trading & Markets","流动性 / 做市商关系","Liquidity Manager","IC3","M2","Liquidity Manager; MM Relations","—","—","X","做市商激励; 返佣")
add(I,"Trading & Markets","交易系统量化开发","Quant Developer","IC2","IC4","Quant Dev","2512 (group)","15-1252.00","W","低延迟; C++/Rust; 回测")
add(I,"Trading & Markets","交易业务负责人","Head of Trading","M3","C","Head of Trading; 交易 VP","1211/1346 (group) · financial managers","11-3031.00 · Financial Managers","A","多市场 P&L")
add(I,"Engineering","撮合引擎工程师","Matching Engine Engineer","IC2","IC5","Matching Engine Eng","2512 (group)","15-1252.00","W","内存撮合; 确定性回放; 微秒级延迟")
add(I,"Engineering","钱包 / 托管系统工程师","Wallet & Custody Engineer","IC2","IC5","Wallet Eng; Custody Eng","2529 (group)","15-1299.07 · Blockchain Engineers","W","冷热钱包; MPC/TSS; 多链签名")
add(I,"Engineering","区块链 / 链上工程师","Blockchain Engineer","IC1","IC4","Blockchain Eng; 链上开发","—","15-1299.07 · Blockchain Engineers","W","多链节点; 充提币; 链上监控")
add(I,"Engineering","智能合约工程师","Smart Contract Engineer","IC2","IC4","Smart Contract Eng; Solidity","—","15-1299.07","W","Solidity/Move/Rust; 审计")
add(I,"Engineering","安全工程师（链上 / 应用）","Security Engineer","IC2","IC5","Security Eng; 安全研究员","2529 (group)","15-1212.00","A","合约审计; 私钥安全; 应急响应")
add(I,"Engineering","反欺诈 / 风控系统工程师","Anti-fraud Engineer","IC2","IC4","Anti-fraud Eng; 风控平台","2512 (group)","15-1252.00","W","实时规则引擎; 图分析")
add(I,"Engineering","后端 / 平台工程师","Backend Engineer","IC1","IC4","Backend Eng","2512 (group)","15-1252.00","A","高并发; 多活; 合规隔离")
add(I,"Engineering","CTO / 工程负责人","CTO","M3","C","CTO; VP Engineering","1330 (group)","11-3021.00","A","安全事故处置; 多辖区架构")
add(I,"Risk & Compliance","市场风控","Market Risk Manager","IC2","M3","Risk Manager; 风控经理","2413 (group)","13-2054.00 · Financial Risk Specialists","A","保证金模型; 强平; 极端行情")
add(I,"Risk & Compliance","清算 / 保险基金管理","Liquidation Risk","IC2","IC4","Liquidation Risk; 清算风控","2413 (group)","13-2054.00","W","ADL; 保险基金")
add(I,"Risk & Compliance","AML / 交易监控分析师","AML Analyst","IC1","IC3","AML Analyst; TM Analyst","3411 (group) · legal and related associate professionals","13-1041.00 · Compliance Officers","A","链上溯源; 可疑交易报告")
add(I,"Risk & Compliance","KYC 运营","KYC Operations","IC1","M2","KYC Ops; 身份核验","4312 (group) · statistical, finance and insurance clerks","13-1041.00","A","多国证件; EDD; 制裁筛查")
add(I,"Risk & Compliance","合规负责人 / MLRO","Head of Compliance","M2","C","Head of Compliance; MLRO; CCO","2619.10 · regulatory affairs manager","13-1041.00","A","FATF Travel Rule; 多辖区牌照")
add(I,"Risk & Compliance","牌照与监管事务","Licensing & Regulatory Affairs","IC3","M3","Licensing Lead; Regulatory Affairs","2619.10","13-1041.00","A","MiCA CASP（过渡期 2026-07-01 结束）; 香港 VATP; MSB; 稳定币牌照")
add(I,"Risk & Compliance","法务","Legal Counsel","IC2","C","Legal Counsel; GC","2611 (group) · lawyers","23-1011.00","A","代币证券属性; 跨境执法")
add(I,"Product","合约 / 衍生品产品经理","Derivatives Product Manager","IC2","M3","Futures PM","1223.1 · product manager","11-2021.00","W","合约机制; 风险参数")
add(I,"Product","现货 / 理财产品经理","Spot & Earn Product Manager","IC2","M3","Spot PM; Earn PM","1223.1 · product manager","11-2021.00","W","收益产品结构")
add(I,"Product","Web3 钱包 / DeFi 产品经理","Wallet & DeFi Product Manager","IC2","M3","Wallet PM; DeFi PM","1223.1 · product manager","—","W","链上交互; Gas; 跨链")
add(I,"Growth","上币 / Listing 负责人","Listing Manager","IC3","M3","Listing Manager; 上币负责人","—","—","X","项目尽调; 代币经济; 法律审查")
add(I,"Growth","机构业务 BD","Institutional BD","IC2","M3","Institutional BD; VIP","2431/1221 (group)","11-2022.00","A","机构接入; OTC; 大宗")
add(I,"Growth","区域市场负责人","Country Manager","M2","M4","Country Manager; 区域负责人","1221 (group)","11-2022.00","W","本地牌照; 本地渠道")
add(I,"Growth","社区 / KOL 运营","Community & KOL","IC1","M2","Community Lead; KOL Manager","2432 (group) · public relations professionals","27-3031.00 · Public Relations Specialists","W","Telegram/X; 多语言社区")
add(I,"Finance","资金 / Treasury","Treasury Manager","IC3","M3","Treasury Manager","1211 (group) · finance managers","11-3031.00","W","储备金证明 PoR; 链上资金调度; 稳定币储备与赎回")
add(I,"Finance","财务负责人","CFO","M3","C","CFO; VP Finance","1211 (group)","11-3031.00","A","加密资产会计; 审计; 多实体")

# ======== WEB3-INFRA ========
I="WEB3-INFRA"
add(I,"Research","协议研究员","Protocol Researcher","IC3","IC5","Protocol Researcher; 共识研究员","—","15-1221.00 · Computer and Information Research Scientists","W","共识机制; 博弈论; 密码经济学")
add(I,"Research","密码学研究员 / 工程师","Cryptography Engineer","IC3","IC5","Cryptographer; ZK Researcher","2529 (group)","15-1221.00","W","椭圆曲线; 门限签名; 零知识")
add(I,"Research","代币经济设计","Tokenomics Designer","IC3","IC5","Tokenomics; 经济模型设计","—","—","X","发行与激励; 通胀模型; 治理")
add(I,"Engineering","核心协议 / 共识工程师","Core Protocol Engineer","IC2","IC5","Core Dev; Consensus Eng","—","15-1299.07 · Blockchain Engineers","W","Rust/Go; P2P; 状态机")
add(I,"Engineering","ZK 电路 / 证明系统工程师","ZK Engineer","IC2","IC5","ZK Engineer; Circuit Dev","—","15-1299.07","X","Circom/Halo2; 证明系统; 递归证明")
add(I,"Engineering","智能合约工程师","Smart Contract Engineer","IC2","IC4","Solidity Dev; 合约开发","—","15-1299.07","W","Solidity/Move/Rust; 升级模式; Gas 优化")
add(I,"Engineering","智能合约审计师","Smart Contract Auditor","IC2","IC5","Auditor; 安全研究员","2529 (group) · database and network professionals n.e.c. (ESCO 将 ICT 安全类职业置于此组)","15-1212.00","W","形式化验证; 漏洞模式; 审计报告")
add(I,"Engineering","DeFi 协议工程师","DeFi Protocol Engineer","IC2","IC4","DeFi Dev","—","15-1299.07","X","AMM; 借贷; 清算机制")
add(I,"Engineering","跨链 / 桥工程师","Cross-chain Engineer","IC2","IC4","Bridge Eng; 跨链开发","—","15-1299.07","X","轻客户端; 消息传递; 桥安全")
add(I,"Engineering","节点 / 验证者运维","Node & Validator Ops","IC1","IC4","Node Ops; Validator; DevOps","2522 (group)","15-1244.00","W","多链节点; 监控; 密钥管理")
add(I,"Engineering","钱包客户端工程师","Wallet Client Engineer","IC1","IC4","Wallet Dev; 钱包开发","2512 (group)","15-1252.00","W","密钥派生; 签名; 多链适配")
add(I,"Engineering","链上数据 / 索引工程师","Indexing Engineer","IC1","IC4","Indexer; 数据工程","2511.3 · data scientist (alt: data engineer)","15-2051.00","W","The Graph; 事件解析")
add(I,"Ecosystem","开发者关系","Developer Relations","IC2","M2","DevRel","—","—","X","文档; SDK; 黑客松")
add(I,"Ecosystem","生态 / BD","Ecosystem BD","IC2","M3","Ecosystem Lead; BD","1221 (group)","11-2022.00","W","项目扶持; 集成; 资助计划")
add(I,"Ecosystem","治理 / DAO 运营","Governance & DAO Ops","IC2","M2","Governance Lead; DAO Ops","—","—","X","提案流程; 投票; 金库")
add(I,"Ecosystem","社区 / 增长","Community & Growth","IC1","M2","Community; Growth","2432 (group)","27-3031.00","W","Discord/X; 空投; 内容")
add(I,"Ecosystem","研究分析师（链上 / 行业）","Research Analyst","IC1","IC4","Research Analyst; 链上数据分析","2413 (group) · financial analysts","13-2051.00","W","链上数据; 赛道研究")
add(I,"Leadership","基金会 / 协议负责人","Foundation Lead","M3","C","Foundation Director; Protocol Lead","—","—","X","路线图; 资金; 生态治理")
add(I,"Leadership","合规 / 法务","Compliance & Legal","IC3","C","GC; Compliance Lead","2619.10 · regulatory affairs manager","13-1041.00","A","代币发行合规; 多辖区")
# v0.3.0 additions (appended to keep role_id stable)
add(I,"Product","RWA 代币化产品经理","RWA Tokenization Product Manager","IC3","M3","RWA PM; Tokenization PM; 代币化产品负责人","1223.1 · product manager","—","W","资产上链结构; 托管与清结算; 证券合规")
add(I,"Product","稳定币业务负责人","Stablecoin Business Lead","M2","C","Head of Stablecoin; Stablecoin GM; 稳定币发行负责人","1211 (group) · finance managers","11-3031.00 · Financial Managers","W","储备资产管理; 赎回运营; 发行牌照")

# ======== QUANT ========
I="QUANT"
add(I,"Research","量化研究员（Alpha / 中低频）","Quant Researcher (Alpha)","IC2","IC5","Quant Researcher; 策略研究员","2413 (group) · financial analysts","13-2099.01 · Financial Quantitative Analysts","A","因子挖掘; 统计套利; 组合优化")
add(I,"Research","量化研究员（中高频 / 做市）","Quant Researcher (HFT / MM)","IC2","IC5","HFT Researcher; 做市研究员","2413 (group)","13-2099.01","A","微观结构; 订单流; 延迟套利")
add(I,"Research","机器学习研究员（金融）","ML Researcher (Finance)","IC2","IC5","ML Quant; AI 研究员","2511.10 · ICT intelligent systems designer","15-2051.00","W","时序建模; 另类数据; 过拟合控制")
add(I,"Portfolio","基金经理 / 组合经理","Portfolio Manager","IC4","M3","PM; 基金经理","2412.6 · investment fund manager","11-3031.03 · Investment Fund Managers","A","仓位管理; 风险预算; 业绩归因")
add(I,"Portfolio","交易员（执行 / 算法交易）","Execution Trader","IC1","IC4","Trader; 算法交易员","3311.3 · financial trader","41-3031.00","A","TCA; 算法执行; 冲击成本")
add(I,"Technology","量化开发（策略平台 / 回测）","Quant Developer","IC2","IC4","Quant Dev; 策略平台开发","2512 (group)","15-1252.00","W","回测框架; 数据管线; Python/C++")
add(I,"Technology","低延迟系统工程师","Low-latency Systems Engineer","IC2","IC5","Low-latency Eng; C++ 开发","2512 (group)","15-1252.00","W","内核旁路; 网络栈; 纳秒级优化")
add(I,"Technology","FPGA / 硬件加速工程师","FPGA Engineer","IC2","IC5","FPGA Eng; 硬件加速","2152 (group) · electronics engineers","17-2061.00 · Computer Hardware Engineers","W","Verilog; 行情解码; 硬件下单")
add(I,"Technology","行情 / 另类数据工程师","Market Data Engineer","IC1","IC4","Data Engineer; 行情数据","2511.3 · data scientist","15-2051.00","A","Tick 数据; 清洗; 另类数据接入")
add(I,"Technology","交易系统运维 / SRE","Trading SRE","IC2","IC4","SRE; 交易运维","2522 (group)","15-1244.00","W","盘中稳定性; 灾备; 交易所连通")
add(I,"Risk & Ops","风控（组合风险 / 模型验证）","Risk Manager","IC2","M3","Risk Manager; 模型验证","2413 (group)","13-2054.00 · Financial Risk Specialists","A","VaR; 压力测试; 模型验证")
add(I,"Risk & Ops","中后台运营（清算 / 估值）","Middle & Back Office","IC1","M2","Operations; 清算交收; 估值","4312 (group) · finance clerks","43-4011.00 · Brokerage Clerks","A","PB 对账; 估值; 交收")
add(I,"Risk & Ops","合规 / 法务","Compliance & Legal","IC2","M3","Compliance Officer; 法务","2619.10 · regulatory affairs manager","13-1041.00","A","私募备案; 程序化交易报告; 交易合规; 信息隔离")
add(I,"Business","IR / 募资","Investor Relations","IC2","M3","IR; 募资; 渠道","2412.5 · investment adviser","13-2051.00","W","机构募资; 路演; 尽调应答")
add(I,"Leadership","首席投资官 / 研究总监","CIO / Head of Research","M4","C","CIO; 研究总监","2412.6","11-3031.00","A","策略配置; 团队搭建")

# ======== INVEST ========
I="INVEST"
add(I,"Investment","投资分析师","Investment Analyst","IC1","IC2","Analyst; 投资分析师","2413 (group) · financial analysts","13-2051.00 · Financial and Investment Analysts","A","财务建模; 行业研究; 尽调")
add(I,"Investment","投资经理","Investment Associate","IC2","IC3","Associate; 投资经理","2413 (group)","13-2051.00","A","项目源; 估值; 交易执行")
add(I,"Investment","投资副总裁","Investment VP","IC4","IC4","VP; 投资副总裁","2412.11 · venture capitalist","13-2051.00","A","主导交易; 条款谈判")
add(I,"Investment","投资总监 / 执行董事","Principal / Executive Director","M2","M3","Principal; ED; 投资总监","2412.11 · venture capitalist","11-3031.00","A","赛道判断; 投后; 退出")
add(I,"Investment","合伙人 / 董事总经理","Partner / Managing Director","M4","C","Partner; MD; 合伙人","2412.11 · venture capitalist","11-3031.00","A","募资; 投资决策; LP 关系")
add(I,"Investment","行业研究员","Industry Researcher","IC2","IC4","Sector Analyst; 行业研究","2413 (group)","13-2051.00","A","赛道图谱; 专家访谈")
add(I,"Investment","并购 / M&A","M&A","IC2","M4","M&A Director; 并购","2412 (group) · financial and investment advisers","13-2051.00","W","交易结构; 整合")
add(I,"Investment","投行 IBD","Investment Banking","IC1","M3","IBD Analyst/Associate/VP; 保荐","2412 (group)","13-2051.00","W","IPO/再融资; 承销; 材料")
add(I,"Portfolio Ops","投后管理 / 价值创造","Portfolio Operations","IC3","M3","Portfolio Ops; 投后; Value Creation","1219 (group) · business services managers","11-1021.00 · General and Operations Managers","W","经营改善; 高管招聘; 退出准备")
add(I,"Portfolio Ops","被投企业 CFO（输送岗）","Portfolio Company CFO","M4","C","CFO; 财务负责人","1211 (group) · finance managers","11-3031.00","A","上市准备; 融资; 内控")
add(I,"Fundraising & IR","募资 / IR","Fundraising & Investor Relations","IC2","M3","IR; 募资负责人","2412.5 · investment adviser","13-2051.00","W","LP 关系; 基金条款; 路演")
add(I,"Fundraising & IR","资管 / 财富产品经理","Asset & Wealth Product Manager","IC2","M3","资管产品; 财富管理","2412.5 · investment adviser","13-2052.00 · Personal Financial Advisors","W","产品设计; 渠道; 合规")
add(I,"Fundraising & IR","家族办公室投资总监","Family Office CIO","M2","M4","FO Investment Director","2412.6 · investment fund manager","11-3031.03","W","资产配置; 另类投资")
add(I,"Control","基金风控 / 合规","Fund Risk & Compliance","IC2","M3","Compliance; 风控","2619.10 · regulatory affairs manager","13-1041.00","A","基金备案; 利益冲突; 信披")
add(I,"Control","基金财务 / 法务","Fund Finance & Counsel","IC2","M3","Fund Accountant; Fund Counsel","2411 (group) · accountants / 2611 lawyers","13-2011.00 · Accountants and Auditors","A","基金核算; SPA/SHA; 架构")

# ---------------------------------------------------------------- extension skills (L3 ext namespace)
# (namespace, skill_zh, skill_en, type, industries, parent_hint)
EXT = [
 ("ext:ai","大规模分布式训练","Large-scale distributed training","specialized","AI-LLM","ICT system architecture"),
 ("ext:ai","RLHF / 偏好优化","RLHF & preference optimisation","specialized","AI-LLM","machine learning"),
 ("ext:ai","模型评测与 benchmark 设计","Model evaluation & benchmark design","specialized","AI-LLM","data analysis"),
 ("ext:ai","推理优化 / 量化","Inference optimisation & quantisation","specialized","AI-LLM","software optimisation"),
 ("ext:ai","Prompt / Agent 工程","Prompt & agent engineering","specialized","AI-LLM;SAAS","—"),
 ("ext:ai","预训练数据治理","Pretraining data governance","specialized","AI-LLM","data quality"),
 ("ext:ai","AI 安全红队","AI red teaming","specialized","AI-LLM","ICT security testing"),
 ("ext:ai","生成式 AI 合规（中国备案 / 生成内容标识 / EU AI Act）","Generative AI compliance","knowledge","AI-LLM;SAAS","regulatory compliance"),
 ("ext:data","湖仓一体架构","Lakehouse architecture","specialized","BIGDATA","database design"),
 ("ext:data","流处理与状态管理","Stream processing","specialized","BIGDATA","software development"),
 ("ext:data","数据治理与元数据管理","Data governance & metadata","knowledge","BIGDATA;SAAS","information management"),
 ("ext:data","向量化执行 / 查询优化","Vectorised execution & query optimisation","specialized","BIGDATA","database design"),
 ("ext:saas","多租户 SaaS 架构","Multi-tenant SaaS architecture","specialized","SAAS","software architecture"),
 ("ext:saas","客户成功与续费管理","Customer success & renewal management","specialized","SAAS","customer relationship management"),
 ("ext:saas","产品驱动增长 PLG","Product-led growth","knowledge","SAAS","marketing"),
 ("ext:saas","收入运营 RevOps","Revenue operations","specialized","SAAS","sales management"),
 ("ext:saas","SOC 2 / ISO 27001 合规","SOC 2 / ISO 27001 compliance","knowledge","SAAS","ICT security standards"),
 ("ext:web3","智能合约开发（Solidity / Move / Rust）","Smart contract development","specialized","WEB3-EX;WEB3-INFRA","software development"),
 ("ext:web3","智能合约审计与形式化验证","Smart contract auditing","specialized","WEB3-INFRA;WEB3-EX","ICT security testing"),
 ("ext:web3","多链节点运维与充提币","Multi-chain node operations","specialized","WEB3-EX;WEB3-INFRA","systems administration"),
 ("ext:web3","MPC / 门限签名 / 冷热钱包架构","MPC & custody architecture","specialized","WEB3-EX;WEB3-INFRA","cryptography"),
 ("ext:web3","零知识证明系统","Zero-knowledge proof systems","specialized","WEB3-INFRA","cryptography"),
 ("ext:web3","共识机制与 P2P 网络","Consensus & P2P networking","specialized","WEB3-INFRA","distributed systems"),
 ("ext:web3","撮合引擎与低延迟交易系统","Matching engine & low-latency trading","specialized","WEB3-EX;QUANT","software development"),
 ("ext:web3","永续合约机制（资金费率 / 强平 / ADL）","Perpetual futures mechanics","knowledge","WEB3-EX","financial products"),
 ("ext:web3","链上分析与交易溯源","On-chain analytics & tracing","specialized","WEB3-EX;WEB3-INFRA","AML"),
 ("ext:web3","FATF Travel Rule / VASP 合规","FATF Travel Rule & VASP compliance","knowledge","WEB3-EX","regulatory compliance"),
 ("ext:web3","多辖区加密牌照（MiCA CASP / VATP / MPI / MSB）","Multi-jurisdiction crypto licensing","knowledge","WEB3-EX;WEB3-INFRA","regulatory compliance"),
 ("ext:web3","代币经济学与项目尽调","Tokenomics & project due diligence","knowledge","WEB3-EX;WEB3-INFRA;INVEST","financial analysis"),
 ("ext:web3","储备金证明与链上资金管理","Proof of reserves & on-chain treasury","specialized","WEB3-EX","treasury management"),
 ("ext:web3","加密资产会计与审计","Crypto asset accounting","knowledge","WEB3-EX;INVEST","accounting"),
 ("ext:web3","DeFi 协议机制（AMM / 借贷 / 清算）","DeFi protocol mechanics","specialized","WEB3-INFRA;WEB3-EX","financial products"),
 ("ext:web3","跨链与桥安全","Cross-chain & bridge security","specialized","WEB3-INFRA","ICT security"),
 ("ext:web3","DAO 治理与金库管理","DAO governance & treasury","knowledge","WEB3-INFRA","corporate governance"),
 ("ext:quant","因子研究与统计套利","Factor research & statistical arbitrage","specialized","QUANT","financial analysis"),
 ("ext:quant","市场微观结构与订单流","Market microstructure","knowledge","QUANT;WEB3-EX","financial markets"),
 ("ext:quant","回测框架与过拟合控制","Backtesting & overfitting control","specialized","QUANT","statistics"),
 ("ext:quant","低延迟系统（内核旁路 / FPGA）","Low-latency systems","specialized","QUANT;WEB3-EX","software optimisation"),
 ("ext:quant","交易成本分析 TCA 与算法执行","TCA & algorithmic execution","specialized","QUANT","financial trading"),
 ("ext:quant","组合风险（VaR / 压力测试）","Portfolio risk","specialized","QUANT;INVEST","risk management"),
 ("ext:quant","私募基金备案与交易合规","Private fund compliance","knowledge","QUANT;INVEST","regulatory compliance"),
 ("ext:invest","财务建模与估值","Financial modelling & valuation","specialized","INVEST;QUANT","financial analysis"),
 ("ext:invest","投资尽职调查","Investment due diligence","specialized","INVEST","financial analysis"),
 ("ext:invest","交易条款与法律文件（SPA / SHA / TS）","Deal terms & documentation","knowledge","INVEST","corporate law"),
 ("ext:invest","LP 募资与基金条款","LP fundraising & fund terms","knowledge","INVEST;QUANT","investment"),
 ("ext:invest","投后价值创造","Portfolio value creation","specialized","INVEST","business management"),
 ("ext:invest","退出路径（IPO / 并购 / S 交易）","Exit strategies","knowledge","INVEST","corporate finance"),
 # v0.3.0 additions (appended to keep skill_id stable)
 ("ext:ai","多智能体编排与工具调用","Multi-agent orchestration & tool use","specialized","AI-LLM;SAAS","software development"),
 ("ext:ai","客户现场 AI 交付（FDE）","Forward-deployed AI delivery","specialized","AI-LLM;SAAS","ICT consulting"),
 ("ext:ai","具身智能 VLA 与遥操作数据","Embodied AI: VLA models & teleoperation data","specialized","AI-LLM","robotics"),
 ("ext:web3","稳定币发行合规（GENIUS Act / 香港《稳定币条例》/ MiCA EMT）","Stablecoin issuance compliance","knowledge","WEB3-INFRA;WEB3-EX","regulatory compliance"),
 ("ext:web3","稳定币储备管理与赎回运营","Stablecoin reserve & redemption operations","specialized","WEB3-INFRA;WEB3-EX","treasury management"),
 ("ext:web3","RWA 代币化结构设计","RWA tokenization structuring","specialized","WEB3-INFRA;INVEST","financial products"),
 ("ext:quant","程序化交易报告与高频交易合规（沪深北实施细则）","Programmatic trading reporting & HFT compliance (CN)","knowledge","QUANT","regulatory compliance"),
]

# ---------------------------------------------------------------- verified anchors (audit log)
VERIFIED = [
 ("ESCO","2511.3","data scientist (alt label: data engineer)","ESCO API search, 2026-09-08"),
 ("ESCO","2511.10","ICT intelligent systems designer (alt: artificial intelligence designer, machine learning systems designer)","ESCO API search, 2026-09-08"),
 ("ESCO","2529.8","knowledge engineer","ESCO API search, 2026-09-08"),
 ("ESCO","2421.3","business intelligence manager","ESCO API search, 2026-09-08"),
 ("ESCO","1330.1.1","ICT information and knowledge manager","ESCO API search, 2026-09-08"),
 ("ESCO","3311.3","financial trader","ESCO API search, 2026-09-08"),
 ("ESCO","3311.3.4","securities trader","ESCO API search, 2026-09-08"),
 ("ESCO","2619.10","regulatory affairs manager (alt: bank compliance officer)","ESCO API search, 2026-09-08"),
 ("ESCO","2412.5","investment adviser","ESCO API search, 2026-09-08"),
 ("ESCO","2412.6","investment fund manager","ESCO API search, 2026-09-08"),
 ("ESCO","2412.11","venture capitalist","ESCO API search, 2026-09-08"),
 ("ESCO","2511.2","data analyst","ESCO API search, 2026-09-08 (review r1)"),
 ("ESCO","2511.18","user experience analyst","ESCO API search, 2026-09-08 (review r1)"),
 ("ESCO","2512.2","software architect","ESCO API search, 2026-09-08 (review r1)"),
 ("ESCO","2513.3","user interface designer","ESCO API search, 2026-09-08 (review r1)"),
 ("ESCO","2434.3","ICT presales engineer","ESCO API search, 2026-09-08 (review r1)"),
 ("ESCO","1223.1","product manager (alt: product development manager)","ESCO API search, 2026-09-08 (review r1)"),
 ("ESCO","1223.2","research and development manager","ESCO API search, 2026-09-08 (review r1)"),
 ("ESCO","1330.6","ICT product manager","ESCO API search, 2026-09-08 (review r1)"),
 ("ESCO","—","blockchain / crypto: 0 occupations, 0 skills","ESCO API search, 2026-09-08"),
 ("ESCO","—","devops: 0 occupations","ESCO API search, 2026-09-08 (review r3)"),
 ("ESCO","—","customer success: no matching occupation","ESCO API search, 2026-09-08"),
 ("O*NET","—","1,016 occupational titles (923 data-level)","onetcenter.org/overview.html via search, 2026-09-08"),
 ("ESCO","—","v1.2: ~3,039 occupations, ~13,890 skills, 28 languages; v1.2.1 2025-12 quality update","esco.ec.europa.eu escopedia, 2026-09-08"),
 ("Lightcast","—","33,000+ skills (3-tier), 1,900+ specialized occupations (4-level), skills API free for nonprofits","lightcast.io/open-skills, our-taxonomies, 2026-09-08"),
 ("LinkedIn","—","41,000+ standardized skills in Skills Graph","linkedin.com engineering blog, 2026-09-08"),
 ("国家职业分类大典","—","2022 版 1,639 个职业，首次标识 97 个数字职业","新华网 / 中国就业网, 2026-09-08"),
 ("O*NET","15-1299.07","Blockchain Engineers","onetonline.org summary page, 2026-09-08"),
 ("O*NET","13-2099.01","Financial Quantitative Analysts","onetonline.org summary page, 2026-09-08"),
 ("O*NET","15-1299.08","Computer Systems Engineers/Architects","onetonline.org summary page, 2026-09-08 (review r2)"),
 ("O*NET","11-3031.03","Investment Fund Managers","onetonline.org summary page, 2026-09-08 (review r2)"),
 ("O*NET","15-2051.01","Business Intelligence Analysts","onetonline.org summary page, 2026-09-08 (review r2)"),
 ("O*NET","—","current production release is 31.0 (August 2026); 30.3 was May 2026","onetcenter.org/db_releases.html, 2026-09-08 (review r2)"),
 ("O*NET","—","re-check: 31.0 (August 2026) still the current production release; prior cadence 30.1 Dec 2025, 30.2 Feb 2026","onetcenter.org/db_releases.html, 2026-11-20 (v0.3.0)"),
 ("ESCO","—","re-check: current version v1.2.1 (last update 2025-12-10); no newer version announced","esco.ec.europa.eu escos-continuous-improvement, 2026-11-20 (v0.3.0)"),
 ("国家职业分类大典","—","第八批新职业 2026-09-09：11 个新职业 + 23 个新工种（含智能体开发员、具身智能机器人应用技术员）；2019 年以来累计 121 个新职业，数字职业累计 113 个","新华社 2026-09-09，经新浪科技 / 教育在线转载, 2026-11-20 (v0.3.0)"),
 ("监管","EU AI Act","Digital Omnibus：Annex III 高风险义务推迟至 2027-12-02，Annex I 推迟至 2028-08-02；第 50 条透明度义务仍为 2026-08-02","Taylor Wessing / CMS 律所解读, 2026-11-20 (v0.3.0)"),
 ("监管","MiCA","CASP 过渡期 2026-07-01 结束，此后仅获授权 CASP 可在 EU/EEA 展业","CSSF 公告 2026-07 / ESMA 2026-04-17 声明, 2026-11-20 (v0.3.0)"),
 ("监管","GENIUS Act","美国支付稳定币法生效日 2027-01-18；OCC 实施细则 2026-10-21 定稿","OCC Bulletin 2026-3 / 2026-50 及律所解读, 2026-11-20 (v0.3.0)"),
 ("监管","香港稳定币条例","首批稳定币发行人牌照 2026-04-10 发出（汇丰、碇点金融）；36 家申请","香港金管局公告，经财联社 / 中国基金报报道, 2026-11-20 (v0.3.0)"),
 ("监管","CLARITY Act","美国加密市场结构法案 2026-09-15 参议院程序性投票 49:50 未通过，截至 2026-11 仍非法律","FinTech Weekly / TokenPost, 2026-11-20 (v0.3.0)"),
 ("监管","程序化交易实施细则","沪深北交易所细则 2025-07-07 施行；单账户每秒申报撤单 ≥300 笔或单日 ≥2 万笔认定为高频交易；北向投资者报告指引 2026-01-12 施行","澎湃新闻 / 界面新闻, 2026-11-20 (v0.3.0)"),
 ("市场","FDE","含 forward-deployed engineer 的在招岗位 2022–2023 年约 300 个，2026 年初超 5,000 个","LinkUp 招聘数据, 2026-11-20 (v0.3.0)"),
]

# ================================================================ build
def lvl_index(code):
    return [l[0] for l in LEVELS].index(code)

def slug(ind):
    return ind.lower()

def write_csv(path, rows, fields):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows: w.writerow({k: r.get(k, "") for k in fields})

def build():
    # role ids
    counters = defaultdict(int)
    for r in R:
        counters[r["industry"]] += 1
        r["role_id"] = f"R-{r['industry']}-{counters[r['industry']]:03d}"
        r["coverage_zh"] = COVERAGE[r["coverage"]][0]
        r["coverage_en"] = COVERAGE[r["coverage"]][1]
        r["industry_zh"] = INDUSTRIES[r["industry"]]["zh"]

    write_csv(f"{ROOT}/data/roles.csv", R, ["role_id","industry","industry_zh","function","name_zh","name_en","level_min","level_max","title_variants","esco","onet","coverage","coverage_zh","ext_skills"])
    write_csv(f"{ROOT}/data/industries.csv", [dict(code=k, **v) for k,v in INDUSTRIES.items()], ["code","zh","en","group","nace","gbt"])
    write_csv(f"{ROOT}/data/levels.csv", [dict(code=a, zh=b, en=c, rank=d) for a,b,c,d in LEVELS], ["code","zh","en","rank"])
    ext_rows = [dict(skill_id=f"{ns}/{i+1:03d}", namespace=ns, skill_zh=zh, skill_en=en, skill_type=t, industries=ind, parent_hint=p) for i,(ns,zh,en,t,ind,p) in enumerate(EXT)]
    write_csv(f"{ROOT}/data/ext_skills.csv", ext_rows, ["skill_id","namespace","skill_zh","skill_en","skill_type","industries","parent_hint"])
    write_csv(f"{ROOT}/data/verified_anchors.csv", [dict(source=a, code=b, label=c, evidence=d) for a,b,c,d in VERIFIED], ["source","code","label","evidence"])

    # coverage stats
    stats = {}
    for k in INDUSTRIES:
        rs = [r for r in R if r["industry"]==k]
        stats[k] = dict(total=len(rs), A=sum(r["coverage"]=="A" for r in rs), W=sum(r["coverage"]=="W" for r in rs), X=sum(r["coverage"]=="X" for r in rs))

    onto = dict(name="Open Job Ontology", version=VERSION, build_date=BUILD_DATE, license="CC BY 4.0",
                upstream=dict(esco="v1.2.1", onet="31.0"),
                levels=[dict(code=a, zh=b, en=c, rank=d) for a,b,c,d in LEVELS],
                coverage={k: dict(zh=v[0], en=v[1], desc=v[2]) for k,v in COVERAGE.items()},
                industries=[dict(code=k, **v, **stats[k]) for k,v in INDUSTRIES.items()],
                roles=R, ext_skills=ext_rows, verified_anchors=[dict(source=a, code=b, label=c, evidence=d) for a,b,c,d in VERIFIED])
    os.makedirs(f"{ROOT}/data", exist_ok=True)
    with open(f"{ROOT}/data/ontology.json", "w", encoding="utf-8") as f:
        json.dump(onto, f, ensure_ascii=False, indent=1)

    # docs per industry
    os.makedirs(f"{ROOT}/docs/industries", exist_ok=True)
    for k, meta in INDUSTRIES.items():
        rs = [r for r in R if r["industry"]==k]
        s = stats[k]
        out = io.StringIO()
        out.write(f"# {meta['zh']}（{meta['en']}）\n\n")
        out.write(f"> 行业代码 `{k}` · 行业组：{meta['group']} · NACE {meta['nace']} · GB/T 4754 {meta['gbt']}\n>\n")
        out.write(f"> Role 数 {s['total']}：可挂 {s['A']} · 弱挂 {s['W']} · 自建 {s['X']}\n\n")
        out.write("本文件由 `scripts/build.py` 生成，修改请改脚本中的数据，不要直接改本文件。\n\n")
        fns = OrderedDict()
        for r in rs: fns.setdefault(r["function"], []).append(r)
        out.write("## 职能域（L1）\n\n")
        for fn, lst in fns.items(): out.write(f"- {fn}（{len(lst)}）\n")
        out.write("\n## Role 清单（L4）\n\n")
        for fn, lst in fns.items():
            out.write(f"### {fn}\n\n")
            out.write("| role_id | Role | 层级 | title 变体 | ESCO 锚点 | O\\*NET 锚点 | 覆盖 | 差异化技能（ext） |\n|---|---|---|---|---|---|---|---|\n")
            for r in lst:
                lv = r["level_min"] if r["level_min"]==r["level_max"] else f"{r['level_min']}–{r['level_max']}"
                out.write(f"| `{r['role_id']}` | {r['name_zh']}<br><small>{r['name_en']}</small> | {lv} | {r['title_variants']} | {r['esco']} | {r['onet']} | {r['coverage_zh']} | {r['ext_skills']} |\n")
            out.write("\n")
        ex = [e for e in ext_rows if k in e["industries"].split(";")]
        out.write("## 需自建的技能节点（L3 ext）\n\n| skill_id | 技能 | 类型 | 可挂靠上位节点 |\n|---|---|---|---|\n")
        for e in ex: out.write(f"| `{e['skill_id']}` | {e['skill_zh']}<br><small>{e['skill_en']}</small> | {e['skill_type']} | {e['parent_hint']} |\n")
        with open(f"{ROOT}/docs/industries/{slug(k)}.md", "w", encoding="utf-8") as f: f.write(out.getvalue())

    # index.html
    tpl = f"{ROOT}/site/index.template.html"
    if os.path.exists(tpl):
        body = open(tpl, encoding="utf-8").read().replace("__ONTOLOGY_JSON__", json.dumps(onto, ensure_ascii=False).replace("</", "<\\/"))
        full = ('<!DOCTYPE html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
                '<title>Open Job Ontology</title>\n'
                '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
                '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700'
                '&family=IBM+Plex+Mono:wght@400;500&family=Noto+Sans+SC:wght@400;500;700&display=swap">\n'
                '</head>\n<body>' + body + '\n</body>\n</html>\n')
        open(f"{ROOT}/index.html", "w", encoding="utf-8").write(full)
        open(f"{ROOT}/site/artifact.html", "w", encoding="utf-8").write(body)
    print(f"roles={len(R)} ext_skills={len(EXT)} industries={len(INDUSTRIES)}")
    for k,s in stats.items(): print(f"  {k:11s} total={s['total']:3d} A={s['A']:2d} W={s['W']:2d} X={s['X']:2d}")

if __name__ == "__main__":
    build()
