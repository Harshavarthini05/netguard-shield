# app.py - FastAPI Backend (Controls mitmproxy + DB)
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sqlite3, subprocess, os, pandas as pd  # ← ADD THIS pandas import!
from datetime import datetime

app = FastAPI()
app.add_middleware(
    CORSMiddleware, 
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"],
)

# SQLite DB (replaces CSV)
def init_db():
    conn = sqlite3.connect("traffic.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS traffic (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            host TEXT,
            method TEXT,
            risk INTEGER,
            threat_type TEXT,
            status TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.on_event("startup")
async def startup():
    init_db()

@app.get("/status")
async def status():
    return {"proxy": "🟢 8084 LIVE", "backend": "🚀 ACTIVE", "records": get_record_count()}

@app.post("/proxy/start")
async def start_proxy():
    # Start mitmproxy as subprocess
    subprocess.Popen(["mitmproxy", "-s", "proxy.py", "--listen-port", "8084", "--set", "console_focus=false"])
    return {"status": "Proxy started on 8084"}

@app.get("/traffic")
async def get_traffic():
    conn = sqlite3.connect("traffic.db")
    df = pd.read_sql("SELECT * FROM traffic ORDER BY id DESC LIMIT 50", conn)
    conn.close()
    return df.to_dict('records')

def get_record_count():
    conn = sqlite3.connect("traffic.db")
    count = conn.execute("SELECT COUNT(*) FROM traffic").fetchone()[0]
    conn.close()
    return count

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
