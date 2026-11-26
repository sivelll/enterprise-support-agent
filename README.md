# Enterprise Support Agent

A small AI-assisted portfolio demonstration of tool-using customer support agents. It uses fictional policies and synthetic tickets. It is independent of any production or private project.

## Quick start

Python 3.10+; standard library only. No API keys, packages, account or paid calls are needed for the default offline simulation.

```sh
python agent.py examples/account.txt
python agent.py examples/unknown.txt
python -m unittest discover -s tests -v
```

The offline demo uses a deterministic model stand-in, not an actual LLM. An optional local LLM adapter can use an already running Ollama instance on localhost (no installation or model download is performed by this project):

```sh
python agent.py examples/account.txt --local-model YOUR_INSTALLED_MODEL
```

The local LLM path is implemented but has not been tested against a real model in the authoring environment. Use synthetic data only. Replace YOUR_INSTALLED_MODEL with the name of a model you already have. Model quality varies.

## Flow

```mermaid
flowchart TD
    A[Synthetic support ticket] --> B[Model proposes structured action]
    B --> C{Validate action and arguments}
    C -->|Lookup| D[Read fictional policy catalog]
    D --> B
    C -->|Draft with observed source IDs| E[Draft for human review]
    C -->|Review| F[Escalate to human]
    C -->|Invalid or limit exceeded| G[Stop with error]
```

The model can request a policy lookup, propose a draft with cited policy IDs, or request human review. A four-step cap and one timeout retry prevent unbounded execution. The agent exposes no email sending, account mutation, filesystem-reading tool or arbitrary command execution. Evidence is kept outside the model's mutable input. Drafts always require human review.

## Verification

- Eleven unit tests cover successful draft and escalation, tool and argument restrictions, unread citations, bounded execution, transient and persistent timeouts, evidence mutation and raw-ticket omission in the deterministic demo.
- `evidence/test-results.txt` is the actual test run output; `evidence/demo-*.json` are actual offline CLI outputs.
- These are authoring-session tests, not independent QA or a production certification.

## Limitations

Source ID checks establish that a referenced policy was retrieved, not that a draft is factually entailed by it. A real model can hallucinate or echo input; no claim of comprehensive PII protection or prompt-injection immunity is made. The optional local LLM integration requires additional live evaluation. The example is not production-ready and does not send responses.

## 中文簡介

以虛構客服工單展示 Agent 工具呼叫、結構化輸出、來源檢查、有限重試與人工審核。預設為零外部依賴的離線模擬；可選擇連線既有本機模型。此為 AI 輔助製作的求職展示範例，並非私人系統的公開版，也不代表個人已獨立完成所有實作。

## Rights and use

This repository is a recruitment portfolio demonstration, not an open-source release. No additional license is granted beyond applicable law and GitHub’s Terms of Service. Use of this material is subject to any applicable rights. No private or production source code is included.
