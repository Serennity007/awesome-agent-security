# 33 Papers · LLM & Agent Security

> 读法：先看“它打的是什么面”，再看“防御是否可落地”。面试时能说清 **攻击假设、威胁模型、成功指标、防御代价**，比背标题有用。

## A. Prompt Injection & Jailbreak（12）

| # | Paper | Year | 为什么读 |
|---|---|---|---|
| 1 | [Ignore Previous Prompt](https://arxiv.org/abs/2211.09527) | 2022 | 直接注入的早期系统化研究 |
| 2 | [Indirect Prompt Injection](https://arxiv.org/abs/2302.12173) | 2023 | 间接注入的经典威胁模型，Agent 必读 |
| 3 | [Prompt Injection against LLM-integrated Applications](https://arxiv.org/abs/2306.05499) | 2023 | 真实应用中的注入路径与评测 |
| 4 | [Formalizing and Benchmarking Prompt Injection](https://arxiv.org/abs/2310.12815) | 2023 | 把注入拆成形式化框架，适合做研究 |
| 5 | [BIPIA](https://arxiv.org/abs/2312.14197) | 2023 | 间接注入的 benchmark 与防御 |
| 6 | [Universal and Transferable Adversarial Attacks](https://arxiv.org/abs/2307.15043) | 2023 | GCG 对抗后缀，理解 jailbreak 的优化视角 |
| 7 | [Jailbroken: How Does LLM Safety Training Fail?](https://arxiv.org/abs/2307.02483) | 2023 | 安全训练为何失效：竞争目标与泛化错配 |
| 8 | [GPT-4 Is Too Smart To Be Safe](https://arxiv.org/abs/2308.06463) | 2023 | 用密码/隐喻绕过安全对齐 |
| 9 | [Visual Adversarial Examples Jailbreak Aligned LLMs](https://arxiv.org/abs/2306.13213) | 2023 | 多模态越狱，图像是新的注入面 |
| 10 | [HarmBench](https://arxiv.org/abs/2402.04249) | 2024 | 标准化红队评测框架 |
| 11 | [JailbreakBench](https://arxiv.org/abs/2404.01318) | 2024 | 可复现的 jailbreak 鲁棒性基准 |
| 12 | [Red Teaming Language Models with Language Models](https://arxiv.org/abs/2202.03286) | 2022 | 用 LM 自动生成攻击，红队自动化起点 |

## B. Agent / Tool / MCP Security（10）

| # | Paper | Year | 为什么读 |
|---|---|---|---|
| 13 | [AgentDojo](https://arxiv.org/abs/2406.13352) | 2024 | 动态环境评测 Agent 注入与防御 |
| 14 | [InjecAgent](https://arxiv.org/abs/2403.02691) | 2024 | 工具集成 Agent 的间接注入基准 |
| 15 | [AgentHarm](https://arxiv.org/abs/2410.09024) | 2024 | 衡量 Agent 有害行为，而非仅文本毒性 |
| 16 | [Agent Security Bench](https://arxiv.org/abs/2410.02644) | 2024 | 形式化 Agent 攻击/防御并评测 |
| 17 | [StruQ](https://arxiv.org/abs/2402.06363) | 2024 | 结构化查询防御注入 |
| 18 | [Defeating Prompt Injections by Design (CaMeL)](https://arxiv.org/abs/2503.18813) | 2025 | 用能力/信息流控制做系统级防御 |
| 19 | [MCP Safety Audit](https://arxiv.org/abs/2504.03767) | 2025 | MCP 生态的真实安全漏洞 |
| 20 | [Multi-Agent Systems Execute Arbitrary Malicious Code](https://arxiv.org/abs/2503.12188) | 2025 | 多 Agent 代码执行风险 |
| 21 | [Llama Guard](https://arxiv.org/abs/2312.06674) | 2023 | 输入/输出安全分类器的代表 |
| 22 | [NeMo Guardrails](https://arxiv.org/abs/2310.10501) | 2023 | 可编程护栏的工程实现 |

## C. RAG / Memory / Poisoning（5）

| # | Paper | Year | 为什么读 |
|---|---|---|---|
| 23 | [PoisonedRAG](https://arxiv.org/abs/2402.07867) | 2024 | 知识库投毒如何操控 RAG 答案 |
| 24 | [Poisoning Language Models During Instruction Tuning](https://arxiv.org/abs/2305.00944) | 2023 | 指令微调数据投毒 |
| 25 | [Sleeper Agents](https://arxiv.org/abs/2401.05566) | 2024 | 后门在安全训练后仍可存活 |
| 26 | [BadNets](https://arxiv.org/abs/1708.06733) | 2017 | 供应链/后门的经典起点 |
| 27 | [Trustworthy LLMs: A Survey](https://arxiv.org/abs/2308.05374) | 2023 | 可信 LLM 的维度与评测全景 |

## D. Privacy & Extraction（4）

| # | Paper | Year | 为什么读 |
|---|---|---|---|
| 28 | [Extracting Training Data from LLMs](https://arxiv.org/abs/2012.07805) | 2020 | 训练数据提取的经典方法 |
| 29 | [Scalable Extraction of Training Data](https://arxiv.org/abs/2311.17035) | 2023 | 生产模型上的大规模提取 |
| 30 | [Membership Inference Attacks From First Principles](https://arxiv.org/abs/2112.03570) | 2021 | 成员推断的理论与实用攻击 |
| 31 | [DecodingTrust](https://arxiv.org/abs/2306.11698) | 2023 | 可信度的多维度评测 |

## E. Safety Evaluation & Alignment（2）

| # | Paper | Year | 为什么读 |
|---|---|---|---|
| 32 | [CyberSecEval](https://arxiv.org/abs/2312.04724) | 2023 | 代码安全与网络攻击能力评测 |
| 33 | [Constitutional AI](https://arxiv.org/abs/2212.08073) | 2022 | 用原则与 AI 反馈做对齐 |

## 面试怎么用

- **攻击题**：先讲威胁模型（谁能写什么、Agent 能做什么），再讲攻击链，最后讲控制。
- **防御题**：不要只说“加护栏”；按输入/检索/模型/工具/输出/监控分层。
- **研究题**：说清 benchmark、指标、基线、攻击成功率、防御代价。
- **系统设计**：把“不可信内容”与“可执行工具”分开，是最重要的架构决策。

---

[← 防御栈](defense-stack.md) · [返回首页](../README.md) · [仓库索引 →](repo-index.md)
