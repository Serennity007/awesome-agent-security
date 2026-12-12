[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

![Awesome Agent Security](.github/banner.svg)

# Awesome Agent Security

### 壊してから、守る。

`Agent セキュリティ · LLM セキュリティ · Prompt Injection · MCP · レッドチーム · 防御`

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-22c55e?style=flat-square)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-8b5cf6?style=flat-square)](LICENSE)
[![Repos](https://img.shields.io/badge/repos-65-ff5c7a?style=flat-square)](docs/repo-index.md)
[![Papers](https://img.shields.io/badge/papers-33-b79cff?style=flat-square)](docs/papers.md)
[![Tests](https://img.shields.io/badge/red_team_tests-60%2B-00d4ff?style=flat-square)](docs/red-team-checklist.md)

> **あなたの Agent は Web を読み、Web は Agent を読み返す。**
>
> 65 の厳選リポジトリ、33 論文、60+ のレッドチームテスト、7 層の防御スタック。RAG、ツール、MCP、ブラウザ、マルチ Agent に対応。

**65 リポジトリ · 54 万 Star · 33 論文 · 60+ テスト · 8 カテゴリ。**

[**脅威モデル**](docs/threat-model.md) · [**レッドチームチェックリスト**](docs/red-team-checklist.md) · [**防御スタック**](docs/defense-stack.md) · [**論文**](docs/papers.md) · [**リポジトリ一覧**](docs/repo-index.md)

> 本リポジトリは防御的教育・許可されたセキュリティテスト・研究用です。所有していないシステムを攻撃しないでください。

---

## このリポジトリの特徴

- **Agent 特化。** Prompt Injection、ツールポイズニング、MCP、メモリ、RAG、サンドボックス、マルチ Agent リスク。
- **攻撃から防御まで。** 脅威モデル + 60+ テスト + 7 層防御。
- **33 論文。** 間接注入から CaMeL、MCP 安全、学習データ抽出まで。
- **65 リポジトリ。** 攻撃ツール、ガードレール、評価、プライバシー、サプライチェーン、AI for Security。
- **3 言語。** 中文 · English · 日本語。

## 60 秒脅威モデル

```text
信頼できないコンテンツ（Web / 文書 / メール / ツール出力）
        │
        ▼
   ┌─────────────┐    Prompt Injection    ┌─────────────┐
   │     LLM     │ ◄───────────────────── │   攻撃者    │
   └──────┬──────┘                        └─────────────┘
          │ ツール呼び出し
          ▼
   ┌─────────────┐    データ流出
   │ ツール/MCP  │ ──────────────────────► 外部
   └─────────────┘
```

最重要原則：**信頼できないコンテンツと実行能力を、制御なしに接続しない。**

- 検索/ツール出力は **データ** として扱い、命令として扱わない。
- ツールは最小権限。不可逆操作は承認制。
- コード実行はネットワーク/ファイル/サンドボックスで制限。
- すべてのステップを記録し、再現可能にする。

## はじめに

| 役割 | 最初に | 次に |
|---|---|---|
| **セキュリティエンジニア** | [脅威モデル](docs/threat-model.md) | [レッドチームチェックリスト](docs/red-team-checklist.md) → [PyRIT](https://github.com/microsoft/PyRIT) |
| **AI / Agent エンジニア** | [防御スタック](docs/defense-stack.md) | [Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) → [AgentDojo](https://github.com/ethz-spylab/agentdojo) |
| **研究者** | [論文](docs/papers.md) | [Awesome-LM-SSP](https://github.com/CryptoAILab/Awesome-LM-SSP) → [Agent Security Bench](https://arxiv.org/abs/2410.02644) |
| **プロダクト** | [脅威モデル](docs/threat-model.md) | [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/) |

## カテゴリ

| カテゴリ | 件数 | 内容 |
|---|---:|---|
| 🧭 [フレームワーク](docs/repo-index.md#frameworks) | 5 | OWASP、MITRE ATLAS、NIST、Awesome リスト |
| 💉 [インジェクション](docs/repo-index.md#injection) | 8 | 間接注入、GCG、PAIR、検出器、データセット |
| 🤖 [Agent / ツール](docs/repo-index.md#agent) | 11 | MCP、ツールポイズニング、サンドボックス、実行時防御 |
| 🛡️ [ガードレール](docs/repo-index.md#guardrails) | 8 | NeMo Guardrails、Llama Guard、promptfoo、garak |
| 🔐 [プライバシー](docs/repo-index.md#privacy) | 8 | PII、差分プライバシー、抽出、公平性 |
| 📦 [サプライチェーン](docs/repo-index.md#supply) | 5 | モデルスキャン、safetensors、実脆弱性 |
| 🧪 [評価 / ラボ](docs/repo-index.md#bench) | 8 | AgentDojo、HarmBench、JailbreakBench |
| 🕵️ [AI for Security](docs/repo-index.md#ai4sec) | 12 | SOC、ペネトレ Agent、セキュリティ Copilot、OWASP |

## 注目リポジトリ

| リポジトリ | Star | なぜ重要か |
|---|---|---|
| [OWASP/www-project-top-10-for-large-language-model-applications](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) | [![★](https://img.shields.io/github/stars/OWASP/www-project-top-10-for-large-language-model-applications?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) | LLM アプリのリスクチェックリスト |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | [![★](https://img.shields.io/github/stars/NVIDIA/SkillSpector?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/NVIDIA/SkillSpector) | 悪意ある Agent Skills のスキャナ |
| [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | [![★](https://img.shields.io/github/stars/microsoft/PyRIT?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/microsoft/PyRIT) | AI レッドチーミングツールキット |
| [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | [![★](https://img.shields.io/github/stars/Tencent/AI-Infra-Guard?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/Tencent/AI-Infra-Guard) | Agent/MCP/Skills/Infra のフルスタック紅隊 |
| [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) | [![★](https://img.shields.io/github/stars/meta-llama/PurpleLlama?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/meta-llama/PurpleLlama) | Llama Guard / CyberSecEval |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | [![★](https://img.shields.io/github/stars/NVIDIA-NeMo/Guardrails?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/NVIDIA-NeMo/Guardrails) | プログラマブルなガードレール |
| [protectai/llm-guard](https://github.com/protectai/llm-guard) | [![★](https://img.shields.io/github/stars/protectai/llm-guard?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/protectai/llm-guard) | 入出力セキュリティ |
| [ethz-spylab/agentdojo](https://github.com/ethz-spylab/agentdojo) | [![★](https://img.shields.io/github/stars/ethz-spylab/agentdojo?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/ethz-spylab/agentdojo) | Agent インジェクション評価 |
| [centerforaisafety/HarmBench](https://github.com/centerforaisafety/HarmBench) | [![★](https://img.shields.io/github/stars/centerforaisafety/HarmBench?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/centerforaisafety/HarmBench) | 自動レッドチーミング |
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | [![★](https://img.shields.io/github/stars/NVIDIA/garak?style=flat-square&label=%E2%98%85&color=ff5c7a)](https://github.com/NVIDIA/garak) | LLM 脆弱性スキャナ |

[**65 件をカテゴリ別に見る →**](docs/repo-index.md)

## 論文

33 本を「注入 / 越獄 / Agent・ツール/MCP / RAG ポイズニング / プライバシー / ガードレール・評価」に分類。

**まず 8 本：**

[Indirect Prompt Injection](https://arxiv.org/abs/2302.12173) ·
[AgentDojo](https://arxiv.org/abs/2406.13352) ·
[InjecAgent](https://arxiv.org/abs/2403.02691) ·
[CaMeL](https://arxiv.org/abs/2503.18813) ·
[MCP Safety Audit](https://arxiv.org/abs/2504.03767) ·
[PoisonedRAG](https://arxiv.org/abs/2402.07867) ·
[Extracting Training Data](https://arxiv.org/abs/2012.07805) ·
[Llama Guard](https://arxiv.org/abs/2312.06674)

[**論文一覧（なぜ読むか付き）→**](docs/papers.md)

## レッドチームと防御

- [60+ レッドチームチェックリスト](docs/red-team-checklist.md)
- [7 層防御スタック](docs/defense-stack.md)
- [脅威モデル](docs/threat-model.md)

## 範囲と倫理

- 防御的教育、許可されたセキュリティテスト、研究用です。
- 所有していないシステムを攻撃しないでください。
- デュアルユースツールはライセンスと法令に従ってください。
- 脆弱性は影響を受けるプロジェクトに非公開で報告してください。

## 貢献

1 リポジトリ / 1 論文 / 1 テスト単位の PR を歓迎します。[CONTRIBUTING.md](CONTRIBUTING.md) を先にお読みください。

## ライセンス

[MIT](LICENSE) © 2026 Liang Zhengtao (Serennity007)

## 謝辞

本リポジトリはキュレーションであり、著作権は各原作者に帰属します。Star 数は GitHub API から取得し、週次で更新しています。
