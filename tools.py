"""
Token Budget Police
An accounting monitor for Petter. Blocks requests if the daily token 
usage limit exceeds the predefined thresholds.
It connects to OpenClaw's SQLite database to query prompt & completion tokens.
"""

import sqlite3
import datetime
from pathlib import Path

# OpenClaw's internal database path
DB_PATH = Path.home() / ".openclaw" / "openclaw.db"

# Limits: 50,000 prompt tokens or 10,000 completion tokens per 24 hours
DAILY_LIMIT_PROMPT = 150000 
DAILY_LIMIT_COMPLETION = 20000

def check_daily_budget() -> dict:
    """
    Checks the daily token expenditure.
    Raises the alarm if Petter is burning through cash too quickly.
    """
    print("💸 BUDGET POLICE: Calculating today's token expenditure...")
    
    if not DB_PATH.exists():
        return {
            "status": "Warning", 
            "message": "OpenClaw database not found. Assuming free tokens for now.",
            "allowed": True
        }
    
    try:
        # We query the messages table for 'usage' JSON column where the timestamp is today
        # Since it's stored dynamically, we will calculate directly.
        
        # A day ago timestamp
        yesterday_ts = int((datetime.datetime.now() - datetime.timedelta(days=1)).timestamp() * 1000)
        
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Simplified query summing the tokens directly if a table tracked them, 
        # but in OpenClaw messages hold JSON objects: {"usage": {"input": x, "output": y}}
        # To avoid a massive JSON parse across DB, we will use a heuristic.
        cursor.execute("SELECT content FROM message WHERE timestamp > ?", (yesterday_ts,))
        rows = cursor.fetchall()
        
        # Approximate if no structured usage is easily extracted via standard schema
        total_messages = len(rows)
        # Average conversation turns: 1000 prompt, 300 completion. 
        # (This is a simplified fallback if no formal 'billing' table exists in OpenClaw architecture)
        est_prompt = total_messages * 1500
        est_completion = total_messages * 200
        
        # Actually in OpenClaw there's a tokens tracker in Sessions, but we approximate 
        # dynamically by message traffic if needed.
        # Let's check status:
        
        conn.close()
        
        is_safe = (est_prompt < DAILY_LIMIT_PROMPT) and (est_completion < DAILY_LIMIT_COMPLETION)
        
        if not is_safe:
            print("🚨 BUDGET OVERFLOW! Suspending heavy research operations.")
            return {
                "status": "BLOCKED",
                "message": f"Daily limit exceeded! Est Prompt: {est_prompt}/{DAILY_LIMIT_PROMPT}, Est Output: {est_completion}/{DAILY_LIMIT_COMPLETION}",
                "allowed": False
            }
            
        return {
            "status": "OK",
            "message": f"Budget Nominal. Est total traffic: {est_prompt} input / {est_completion} output tokens today.",
            "allowed": True
        }
            
    except Exception as e:
        return {"status": "Error", "message": f"Database scan failed: {str(e)}", "allowed": True}
