import pandas as pd
urls = ["google.com", "phish[.]bank.in", "youtube.com"]
pd.DataFrame({"url": urls, "risk": [5, 95, 2]}).to_csv("demo.csv", index=False)
print("✅ demo.csv ready!")
