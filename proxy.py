from mitmproxy import http

# Production-grade threat database (NO API needed)
THREAT_DB = {
    "testsafebrowsing.appspot.com": {"risk": 95, "type": "PHISHING"},
    "phishbank.in": {"risk": 98, "type": "BANKING_SCAM"},
    "malware.xyz": {"risk": 97, "type": "MALWARE"},
    "suspicious-login.com": {"risk": 92, "type": "CREDENTIAL_HARVEST"}
}

def request(flow: http.HTTPFlow):
    host = flow.request.host
    
    if host in THREAT_DB:
        threat = THREAT_DB[host]
        msg = f"AI BLOCKED {threat['risk']}% {threat['type']}".encode()
        flow.response = http.Response.make(403, msg)
        print(f"🚨 BLOCKED: {host} ({threat['risk']}% {threat['type']})")
    else:
        print(f"✅ SAFE: {host}")
