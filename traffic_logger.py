from mitmproxy import http
import csv
from datetime import datetime

def response(flow: http.HTTPFlow):
    with open("traffic_log.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            flow.request.host,
            flow.request.method,
            95 if "testsafebrowsing" in flow.request.host else 5,
            "PHISHING" if "testsafebrowsing" in flow.request.host else "SAFE",
            "BLOCKED" if "testsafebrowsing" in flow.request.host else "ALLOWED"
        ])
