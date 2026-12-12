# Contributing

This is a curated map of LLM / Agent security resources. Quality beats quantity.

## What we accept

| Type | Examples | Bar |
|---|---|---|
| Threat models & frameworks | OWASP, MITRE ATLAS, NIST, SAIF | Public, citable, maintained |
| Offensive tools | prompt injection, jailbreak, agent red teaming | Authorized testing only; no weaponized payloads |
| Defensive tools | guardrails, sandboxing, DLP, model scanning | Real adoption, docs, active maintenance |
| Benchmarks & labs | AgentDojo, InjecAgent, HarmBench, CTF | Reproducible; explain setup and limits |
| Papers | prompt injection, agent security, privacy | arXiv/peer-reviewed; explain the threat model |
| AI for security | SOC, pentest agents, security copilots | Clear scope and human oversight |

## Quality bar

- **Relevance:** does it help someone design, attack or defend an LLM/Agent system?
- **Substance:** docs, code, examples, evaluation — not just a landing page.
- **Safety:** no ready-to-use malware, credential theft, or instructions against systems without authorization.
- **Freshness:** maintained within the last 18 months, or clearly marked as historical.

## Add a repository

1. Add an entry to [`data/curation.psv`](data/curation.psv):

```text
owner/name|injection|core|en|一句话说明|为什么值得看
```

2. Run:

```bash
python scripts/build_data.py
python scripts/validate_data.py
python scripts/check_links.py
```

3. Open a PR. One repository per PR.

## Add a paper / lab

- Papers go in [`docs/papers.md`](docs/papers.md) with arXiv/DOI and a one-line “why read”.
- Labs go in the README or [`docs/repo-index.md`](docs/repo-index.md); include authorization and safety notes.

## Disclosure

If you find a vulnerability in a listed project, report it to that project's maintainers. Do not open a public issue with exploit details.

## Language

English is the default for metadata; Chinese notes are welcome and preferred for the main table. Japanese summaries are welcome in `README.ja.md`.

## Code of conduct

By participating you agree to follow our [Code of Conduct](CODE_OF_CONDUCT.md).
