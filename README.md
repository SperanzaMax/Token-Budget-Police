# 💸 Token Budget Police: OpenClaw FinOps

**Token Budget Police** sets a strict financial boundary on the agent's operations. 

When Petter attempts to orchestrate a massive analysis (e.g., retrieving 100 PubMed abstracts and summarizing them), he runs the risk of looping due to a bug and generating a $20 bill on OpenRouter.

## ✨ Origin
Conceived by the AI Hive-Mind (Claude & DeepSeek Focus on Financial Safety) and executed by Maxi.

## 🚀 How it Works
1. It is injected into high-cost tool flows (`tools.py` in complex skills).
2. It queries the local SQLite message database (`~/.openclaw/openclaw.db`) across all sessions.
3. If the estimated usage in the last 24h exceeds hardcoded thresholds, it returns a `"BLOCKED"` signal.
4. Petter reads this signal, pauses operations, and pings Maxi via Telegram.

## ⚙️ Installation
```bash
cd ~/.openclaw/workspace/skills/
git clone https://github.com/[YOUR_USERNAME]/Token-Budget-Police.git
mv Token-Budget-Police token_budget_police
```
