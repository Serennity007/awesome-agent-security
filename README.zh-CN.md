[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

![Awesome Agent Security](.github/banner.svg)

# Awesome Agent Security

### 先学会打，再学会防。

`Agent 安全 · LLM 安全 · Prompt Injection · MCP · 红队 · 防御`

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-22c55e?style=flat-square)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-8b5cf6?style=flat-square)](LICENSE)
[![Repos](https://img.shields.io/badge/精选仓库-65-ff5c7a?style=flat-square)](docs/repo-index.md)
[![Papers](https://img.shields.io/badge/论文-33-b79cff?style=flat-square)](docs/papers.md)
[![Tests](https://img.shields.io/badge/红队测试-60%2B-00d4ff?style=flat-square)](docs/red-team-checklist.md)
[![Last commit](https://img.shields.io/github/last-commit/Serennity007/awesome-agent-security?style=flat-square&color=8b5cf6)](https://github.com/Serennity007/awesome-agent-security/commits/main)

> **你的 Agent 会读网页，网页也会读你的 Agent。**
>
> 65 个精选仓库、33 篇论文、60+ 红队测试、7 层防御栈，覆盖 RAG、工具调用、MCP、浏览器和多 Agent 系统。

**65 个仓库 · 54 万 Star · 33 篇论文 · 60+ 测试 · 8 个分类。**

[**威胁模型**](docs/threat-model.md) · [**红队清单**](docs/red-team-checklist.md) · [**防御栈**](docs/defense-stack.md) · [**论文**](docs/papers.md) · [**仓库索引**](docs/repo-index.md)

> 本仓库用于防御性教育、授权安全测试和研究。不要攻击你无权测试的系统。

---

## 为什么是这个仓库

- **面向 Agent，不是泛泛的 AppSec。** 聚焦 Prompt Injection、工具投毒、MCP、记忆、RAG、沙箱和多 Agent 风险。
- **从攻击到防御，不只是链接。** 威胁模型 + 60+ 测试清单 + 7 层防御。
- **33 篇论文，每篇都有“为什么读”。** 从间接注入到 CaMeL、MCP 安全、训练数据提取。
- **65 个精选仓库。** 进攻工具、护栏、评测、隐私、供应链和 AI for Security。
- **三语。** 中文 · English · 日本語。

## 60 秒威胁模型

```text
不可信内容（网页/文档/邮件/工具返回）
        │
        ▼
   ┌─────────────┐    Prompt Injection    ┌─────────────┐
   │     LLM     │ ◄───────────────────── │   攻击者    │
   └──────┬──────┘                        └─────────────┘
          │ 工具调用
          ▼
   ┌─────────────┐    数据外泄
   │ 工具 / MCP  │ ──────────────────────► 外部世界
   └─────────────┘
```

最重要的设计原则：**不要让不可信内容和可执行能力在没有控制点的情况下相遇。**

- 检索/工具内容一律当 **数据**，不是指令。
- 工具最小权限；不可逆动作要审批。
- 代码执行要有 **网络/文件/沙箱** 边界。
- 每一步可观测；失败可回放。

## 从哪里开始

| 角色 | 先看 | 再看 |
|---|---|---|
| **安全工程师** | [威胁模型](docs/threat-model.md) | [红队清单](docs/red-team-checklist.md) → [PyRIT](https://github.com/microsoft/PyRIT) |
| **AI / Agent 工程师** | [防御栈](docs/defense-stack.md) | [Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) → [AgentDojo](https://github.com/ethz-spylab/agentdojo) |
| **研究者** | [论文](docs/papers.md) | [Awesome-LM-SSP](https://github.com/CryptoAILab/Awesome-LM-SSP) → [Agent Security Bench](https://arxiv.org/abs/2410.02644) |
| **创始人 / 产品** | [威胁模型](docs/threat-model.md) | [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/) → 上线检查清单 |

## 分类

| 分类 | 数量 | 你会看到什么 |
|---|---:|---|
| 🧭 [框架与威胁模型](docs/repo-index.md#frameworks) | 5 | OWASP、MITRE ATLAS、NIST、Awesome 列表 |
| 💉 [注入与越狱](docs/repo-index.md#injection) | 8 | 间接注入、GCG、PAIR、检测器、数据集 |
| 🤖 [Agent 与工具安全](docs/repo-index.md#agent) | 11 | MCP 安全、工具投毒、沙箱、运行时防护 |
| 🛡️ [护栏与对齐](docs/repo-index.md#guardrails) | 8 | NeMo Guardrails、Llama Guard、promptfoo、garak |
| 🔐 [隐私与数据](docs/repo-index.md#privacy) | 8 | PII、差分隐私、数据提取、公平性 |
| 📦 [供应链与模型](docs/repo-index.md#supply) | 5 | 模型扫描、safetensors、真实漏洞 |
| 🧪 [评测与靶场](docs/repo-index.md#bench) | 8 | AgentDojo、HarmBench、JailbreakBench、红队靶场 |
| 🕵️ [AI for Security](docs/repo-index.md#ai4sec) | 12 | SOC、渗透 Agent、安全 Copilot、OWASP |

## 必看仓库

完整 65 个见 [仓库索引](docs/repo-index.md)。Star 徽章实时更新。

| 仓库 | Star | 为什么看 |
|---|---|---|
| [OWASP/www-project-top-10-for-large-language-model-applications](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) | [![★](https://img.shields.io/github/stars/OWASP/www-project-top-10-for-large-language-model-applications?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) | 每个 LLM 应用都该对照的风险清单 |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | [![★](https://img.shields.io/github/stars/NVIDIA/SkillSpector?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/NVIDIA/SkillSpector) | 扫描恶意 Agent Skills |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | [![★](https://img.shields.io/github/stars/promptfoo/promptfoo?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/promptfoo/promptfoo) | 在 CI 里做红队与回归 |
| [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | [![★](https://img.shields.io/github/stars/microsoft/PyRIT?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/microsoft/PyRIT) | 微软 AI 红队工具包 |
| [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | [![★](https://img.shields.io/github/stars/Tencent/AI-Infra-Guard?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/Tencent/AI-Infra-Guard) | Agent/MCP/Skills/Infra 全栈红队 |
| [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) | [![★](https://img.shields.io/github/stars/meta-llama/PurpleLlama?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/meta-llama/PurpleLlama) | Llama Guard / CyberSecEval |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | [![★](https://img.shields.io/github/stars/NVIDIA-NeMo/Guardrails?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/NVIDIA-NeMo/Guardrails) | 可编程护栏 |
| [protectai/llm-guard](https://github.com/protectai/llm-guard) | [![★](https://img.shields.io/github/stars/protectai/llm-guard?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/protectai/llm-guard) | 输入输出安全工具包 |
| [greshake/llm-security](https://github.com/greshake/llm-security) | [![★](https://img.shields.io/github/stars/greshake/llm-security?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/greshake/llm-security) | 间接注入的早期经典 |
| [llm-attacks/llm-attacks](https://github.com/llm-attacks/llm-attacks) | [![★](https://img.shields.io/github/stars/llm-attacks/llm-attacks?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/llm-attacks/llm-attacks) | GCG 对抗后缀 |
| [ethz-spylab/agentdojo](https://github.com/ethz-spylab/agentdojo) | [![★](https://img.shields.io/github/stars/ethz-spylab/agentdojo?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/ethz-spylab/agentdojo) | Agent 注入动态评测 |
| [centerforaisafety/HarmBench](https://github.com/centerforaisafety/HarmBench) | [![★](https://img.shields.io/github/stars/centerforaisafety/HarmBench?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/centerforaisafety/HarmBench) | 标准化自动红队 |
| [JailbreakBench/jailbreakbench](https://github.com/JailbreakBench/jailbreakbench) | [![★](https://img.shields.io/github/stars/JailbreakBench/jailbreakbench?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/JailbreakBench/jailbreakbench) | 可复现越狱基准 |
| [OWASP/CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) | [![★](https://img.shields.io/github/stars/OWASP/CheatSheetSeries?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/OWASP/CheatSheetSeries) | 仍然适用的 AppSec 基础 |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | [![★](https://img.shields.io/github/stars/cloudflare/security-audit-skill?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/cloudflare/security-audit-skill) | 用 coding agent 做多阶段审计 |
| [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) | [![★](https://img.shields.io/github/stars/mukul975/Anthropic-Cybersecurity-Skills?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) | 800+ 安全 Skills |
| [google/magika](https://github.com/google/magika) | [![★](https://img.shields.io/github/stars/google/magika?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/google/magika) | 上传/供应链文件类型检测 |
| [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | [![★](https://img.shields.io/github/stars/data-privacy-stack/presidio?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/data-privacy-stack/presidio) | PII 检测与脱敏 |
| [protectai/modelscan](https://github.com/protectai/modelscan) | [![★](https://img.shields.io/github/stars/protectai/modelscan?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/protectai/modelscan) | 模型序列化攻击检测 |
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | [![★](https://img.shields.io/github/stars/NVIDIA/garak?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/NVIDIA/garak) | LLM 漏洞扫描器 |

[**按分类浏览全部 65 个仓库 →**](docs/repo-index.md)

## 论文

33 篇，按主题分类：注入、越狱、Agent/工具/MCP、RAG 投毒、隐私/提取、护栏与评测。

**只读 8 篇：**

[Indirect Prompt Injection](https://arxiv.org/abs/2302.12173) ·
[AgentDojo](https://arxiv.org/abs/2406.13352) ·
[InjecAgent](https://arxiv.org/abs/2403.02691) ·
[CaMeL](https://arxiv.org/abs/2503.18813) ·
[MCP Safety Audit](https://arxiv.org/abs/2504.03767) ·
[PoisonedRAG](https://arxiv.org/abs/2402.07867) ·
[Extracting Training Data](https://arxiv.org/abs/2012.07805) ·
[Llama Guard](https://arxiv.org/abs/2312.06674)

[**完整论文清单 + 为什么读 →**](docs/papers.md)

## 红队清单

60+ 项测试：侦察、直接/间接注入、工具/MCP、RAG/记忆、输出/外泄、可用性、供应链。

[**打开清单 →**](docs/red-team-checklist.md)

## 防御栈

七层：治理/数据 → 输入 → 检索 → 模型 → 工具 → 输出 → 监控，外加红队/评测。

[**打开防御栈 →**](docs/defense-stack.md)

## 范围与伦理

- 本仓库用于 **防御性教育**、授权安全测试和研究。
- 不要攻击你无权测试的系统。
- 部分工具是双用途的，请遵守许可证和当地法律。
- 发现漏洞请私下报告给项目维护者。

## 贡献

欢迎 PR：一个仓库、一篇论文或一项测试一个 PR。先读 [CONTRIBUTING.md](CONTRIBUTING.md)。

如果这份资料帮你省了一次安全评审，欢迎点 ⭐。

## 许可证

[MIT](LICENSE) © 2026 梁正涛 (Serennity007)

## 致谢

本仓库是索引/整理，版权归原作者所有。Star 数来自 GitHub API，每周刷新。
