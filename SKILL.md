---
name: Token-Budget-Police
display_name: Financial Token Sentinel
version: 1.0.0
author: Maxi & The AI Hive-Mind
category: finance
tags: ["tokens", "budget", "finance", "openrouter", "limits"]
description: |
  A hard-stop financial limit for an autonomous AI. 
  When working with models like Qwen3-VL-30B, an infinite loop or scraping bug can 
  accumulate hundreds of thousands of tokens per minute, draining the API wallet.
  This tool queries the OpenClaw `.openclaw.db` table to calculate 24h usage heuristics, 
  and strictly blocks expensive sub-tools if the budget is blown.
requires_venv: none
---

# SKILL: Token-Budget-Police

**Don't let rogue code drain your wallet.**

Any autonomous agent left running overnight needs limits. This tool can be attached sequentially to high-cost LLM triggers (like AlphaScholar's large PubMed ingestion) to verify the current daily spend is within acceptable bounds before proceeding.

## Tool Schema
```json
{
  "tools": [
    {
      "name": "check_daily_budget",
      "description": "Checks the 24-hour token expenditure of the agent across all channels. If this returns 'allowed': False, you MUST immediately pause your current task and notify Maxi that you hit a financial hard-limit.",
      "parameters": {
        "type": "object",
        "properties": {},
        "required": []
      }
    }
  ]
}
```
