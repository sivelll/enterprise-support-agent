# Enterprise Support Agent

An AI-generated learning example of a tool-using customer support agent. The code and recorded tests were produced by AI, not personally implemented or executed by the account owner. This repository is not evidence of the owner's hands-on Agent development experience. It uses fictional policies and synthetic tickets.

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

The model can request a policy lookup, propose a draft with cited policy IDs, or request human review. A four-step cap and at most one timeout retry per step bound the number of model calls. The agent exposes no email sending, account mutation, filesystem-reading tool or arbitrary command execution. Evidence is kept outside the model's mutable input. Drafts carry a review-required flag; the demo does not implement a human approval workflow.

## Verification

- Eleven unit tests cover successful draft and escalation, tool and argument restrictions, unread citations, bounded execution, transient and persistent timeouts, evidence mutation and raw-ticket omission in the deterministic demo.
- `evidence/test-results.txt` is the actual test run output; `evidence/demo-*.json` are actual offline CLI outputs.
- These are AI-executed offline tests, not personal hands-on testing, independent QA or production certification.

## Limitations

Source ID checks establish that a referenced policy was retrieved, not that a draft is factually entailed by it. A real model can hallucinate or echo input; no claim of comprehensive PII protection or prompt-injection immunity is made. The optional local LLM integration requires additional live evaluation. The example is not production-ready and does not send responses.

## 中文簡介

由 AI 生成的客服 Agent 學習展示範例，使用虛構資料及離線模擬。展示工具呼叫、來源檢查、有限重試及人工審核標記。AI 執行的 11 項離線測試有通過紀錄；真實 LLM 尚未實機驗證。非帳號持有人獨立開發或親自實作成果。

## Rights and use

This repository is a recruitment portfolio demonstration, not an open-source release. No additional license is granted beyond applicable law and GitHub’s Terms of Service. Use of this material is subject to any applicable rights.
