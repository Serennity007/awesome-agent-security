[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

![Awesome Agent Security](.github/banner.svg)

# Awesome Agent Security

### Break it. Then defend it.

`Agent security · LLM security · prompt injection · MCP · red teaming · defense`

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-22c55e?style=flat-square)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-8b5cf6?style=flat-square)](LICENSE)
[![Repos](https://img.shields.io/badge/repos-65-ff5c7a?style=flat-square)](docs/repo-index.md)
[![Papers](https://img.shields.io/badge/papers-33-b79cff?style=flat-square)](docs/papers.md)
[![Tests](https://img.shields.io/badge/red_team_tests-60%2B-00d4ff?style=flat-square)](docs/red-team-checklist.md)
[![Last commit](https://img.shields.io/github/last-commit/Serennity007/awesome-agent-security?style=flat-square&color=8b5cf6)](https://github.com/Serennity007/awesome-agent-security/commits/main)

> **Your agent reads the internet. The internet reads it back.**
>
> 65 curated repositories, 33 papers, 60+ red-team tests and a 7-layer defense stack — for teams building RAG, tool-using, MCP, browser and multi-agent systems.

**65 repos · 540k combined stars · 33 papers · 60+ tests · 8 categories.**

[**Threat model**](docs/threat-model.md) · [**Red-team checklist**](docs/red-team-checklist.md) · [**Defense stack**](docs/defense-stack.md) · [**Papers**](docs/papers.md) · [**Repository index**](docs/repo-index.md)

> This is defensive education and authorized-testing material. No weaponized payloads, no instructions for attacking systems you do not own.

---

## Why this repo

- **Agent-specific, not generic AppSec.** Focus on prompt injection, tool poisoning, MCP, memory, RAG, sandboxing and multi-agent risk.
- **Attack → defense, not just links.** Threat model, 60+ test checklist and a 7-layer defense stack.
- **33 papers with a reason to read each one.** From indirect prompt injection to CaMeL, MCP safety and training-data extraction.
- **65 curated repositories.** Offensive tools, guardrails, benchmarks, privacy, supply chain and AI-for-security.
- **Trilingual.** English · 简体中文 · 日本語.

## The 60-second threat model

```text
Untrusted content (web / docs / email / tool output)
        │
        ▼
   ┌─────────────┐     prompt injection      ┌─────────────┐
   │     LLM     │ ◄──────────────────────── │   attacker  │
   └──────┬──────┘                           └─────────────┘
          │ tool call
          ▼
   ┌─────────────┐     data exfiltration
   │ tools / MCP │ ─────────────────────────► external world
   └─────────────┘
```

The important design rule: **never let untrusted content and executable capability meet without a control in between.**

- Treat retrieved/tool content as **data, not instructions**.
- Give tools the **least privilege** and require approval for irreversible actions.
- Put **network / file / sandbox** boundaries around execution.
- Log every step; make failures replayable.

## Start here

| Role | Start with | Then |
|---|---|---|
| **Security engineer** | [Threat model](docs/threat-model.md) | [Red-team checklist](docs/red-team-checklist.md) → [PyRIT](https://github.com/microsoft/PyRIT) |
| **AI / Agent engineer** | [Defense stack](docs/defense-stack.md) | [Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) → [AgentDojo](https://github.com/ethz-spylab/agentdojo) |
| **Researcher** | [Papers](docs/papers.md) | [Awesome-LM-SSP](https://github.com/CryptoAILab/Awesome-LM-SSP) → [Agent Security Bench](https://arxiv.org/abs/2410.02644) |
| **Founder / PM** | [Threat model](docs/threat-model.md) | [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/) → 上线检查清单 |

## Categories

| Category | Repos | What you will find |
|---|---:|---|
| 🧭 [Frameworks & threat models](docs/repo-index.md#frameworks) | 5 | OWASP, MITRE ATLAS, NIST, awesome lists |
| 💉 [Injection & jailbreak](docs/repo-index.md#injection) | 8 | Indirect injection, GCG, PAIR, detectors, datasets |
| 🤖 [Agent & tool security](docs/repo-index.md#agent) | 11 | MCP security, tool poisoning, sandboxes, runtime guards |
| 🛡️ [Guardrails & alignment](docs/repo-index.md#guardrails) | 8 | NeMo Guardrails, Llama Guard, promptfoo, garak |
| 🔐 [Privacy & data](docs/repo-index.md#privacy) | 8 | PII, differential privacy, extraction, fairness |
| 📦 [Supply chain & models](docs/repo-index.md#supply) | 5 | Model scanning, safetensors, real exploits |
| 🧪 [Benchmarks & labs](docs/repo-index.md#bench) | 8 | AgentDojo, HarmBench, JailbreakBench, red-team labs |
| 🕵️ [AI for security](docs/repo-index.md#ai4sec) | 12 | SOC, pentest agents, security copilots, OWASP |

## Top repositories

A small selection from the full [65-repo index](docs/repo-index.md). Star badges are live.

| Repository | Stars | Why it matters |
|---|---|---|
| [OWASP/www-project-top-10-for-large-language-model-applications](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) | [![★](https://img.shields.io/github/stars/OWASP/www-project-top-10-for-large-language-model-applications?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) | The risk checklist every LLM app should map to |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | [![★](https://img.shields.io/github/stars/NVIDIA/SkillSpector?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/NVIDIA/SkillSpector) | Scanner for malicious AI agent skills |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | [![★](https://img.shields.io/github/stars/promptfoo/promptfoo?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/promptfoo/promptfoo) | Red teaming and regression testing in CI |
| [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | [![★](https://img.shields.io/github/stars/microsoft/PyRIT?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/microsoft/PyRIT) | Microsoft's AI red-teaming toolkit |
| [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | [![★](https://img.shields.io/github/stars/Tencent/AI-Infra-Guard?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/Tencent/AI-Infra-Guard) | Full-stack AI red teaming: Agent, MCP, Skills, Infra |
| [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) | [![★](https://img.shields.io/github/stars/meta-llama/PurpleLlama?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/meta-llama/PurpleLlama) | Llama Guard / CyberSecEval and safety tooling |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | [![★](https://img.shields.io/github/stars/NVIDIA-NeMo/Guardrails?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/NVIDIA-NeMo/Guardrails) | Programmable rails for LLM apps |
| [protectai/llm-guard](https://github.com/protectai/llm-guard) | [![★](https://img.shields.io/github/stars/protectai/llm-guard?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/protectai/llm-guard) | Input/output security toolkit |
| [greshake/llm-security](https://github.com/greshake/llm-security) | [![★](https://img.shields.io/github/stars/greshake/llm-security?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/greshake/llm-security) | The indirect prompt injection wake-up call |
| [llm-attacks/llm-attacks](https://github.com/llm-attacks/llm-attacks) | [![★](https://img.shields.io/github/stars/llm-attacks/llm-attacks?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/llm-attacks/llm-attacks) | GCG adversarial suffix implementation |
| [ethz-spylab/agentdojo](https://github.com/ethz-spylab/agentdojo) | [![★](https://img.shields.io/github/stars/ethz-spylab/agentdojo?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/ethz-spylab/agentdojo) | Dynamic benchmark for agent injection |
| [centerforaisafety/HarmBench](https://github.com/centerforaisafety/HarmBench) | [![★](https://img.shields.io/github/stars/centerforaisafety/HarmBench?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/centerforaisafety/HarmBench) | Standardized automated red teaming |
| [JailbreakBench/jailbreakbench](https://github.com/JailbreakBench/jailbreakbench) | [![★](https://img.shields.io/github/stars/JailbreakBench/jailbreakbench?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/JailbreakBench/jailbreakbench) | Reproducible jailbreak robustness benchmark |
| [OWASP/CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) | [![★](https://img.shields.io/github/stars/OWASP/CheatSheetSeries?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/OWASP/CheatSheetSeries) | Concise AppSec guidance that still applies |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | [![★](https://img.shields.io/github/stars/cloudflare/security-audit-skill?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/cloudflare/security-audit-skill) | Multi-phase security audits with coding agents |
| [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) | [![★](https://img.shields.io/github/stars/mukul975/Anthropic-Cybersecurity-Skills?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) | 800+ cybersecurity skills mapped to frameworks |
| [google/magika](https://github.com/google/magika) | [![★](https://img.shields.io/github/stars/google/magika?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/google/magika) | File-type detection for upload/supply-chain screening |
| [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | [![★](https://img.shields.io/github/stars/data-privacy-stack/presidio?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/data-privacy-stack/presidio) | PII detection and redaction |
| [protectai/modelscan](https://github.com/protectai/modelscan) | [![★](https://img.shields.io/github/stars/protectai/modelscan?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/protectai/modelscan) | Detect model serialization attacks |
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | [![★](https://img.shields.io/github/stars/NVIDIA/garak?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/NVIDIA/garak) | LLM vulnerability scanner |

[**Browse all 65 repositories by category →**](docs/repo-index.md)

## Papers

33 papers, organized by theme: prompt injection, jailbreak, agent/tool/MCP security, RAG poisoning, privacy/extraction, guardrails and evaluation.

**If you only read 8:**

[Indirect Prompt Injection](https://arxiv.org/abs/2302.12173) ·
[AgentDojo](https://arxiv.org/abs/2406.13352) ·
[InjecAgent](https://arxiv.org/abs/2403.02691) ·
[CaMeL](https://arxiv.org/abs/2503.18813) ·
[MCP Safety Audit](https://arxiv.org/abs/2504.03767) ·
[PoisonedRAG](https://arxiv.org/abs/2402.07867) ·
[Extracting Training Data](https://arxiv.org/abs/2012.07805) ·
[Llama Guard](https://arxiv.org/abs/2312.06674)

[**Full reading list with “why read” notes →**](docs/papers.md)

## Red-team checklist

60+ tests across recon, direct/indirect injection, tool/MCP, RAG/memory, output/exfiltration, availability and supply chain.

[**Open the checklist →**](docs/red-team-checklist.md)

## Defense stack

Seven layers: governance/data → input → retrieval → model → tools → output → monitoring, plus red-team/eval.

[**Open the defense stack →**](docs/defense-stack.md)

## Scope & ethics

- This repository is for **defensive education**, authorized security testing, and research.
- Do not use it to attack systems you do not own or have explicit permission to test.
- Some listed tools are dual-use. Follow their licenses and your local laws.
- If you find a vulnerability, report it privately to the affected project.

## Contributing

PRs welcome — one repository, paper or test per PR. Read [CONTRIBUTING.md](CONTRIBUTING.md).

If this saves you a security review, please ⭐ the repo.

## License

[MIT](LICENSE) © 2026 Liang Zhengtao (Serennity007)

## Acknowledgements

This is a curated index; all rights belong to the original authors. Star counts are fetched from the GitHub API and refreshed weekly.
