import requests, csv, re

r = requests.get("http://IP-Adress/getter.php", timeout=10)
r.raise_for_status()

# 1. Replace <br>, <BR>, <br/>, <br /> etc. with real newlines
teksti = re.sub(r"<br\s*/?>", "\n", r.text, flags=re.IGNORECASE)

# 2. Optional cleanup: strip any remaining HTML tags and entities
teksti = re.sub(r"<[^>]+>", "", teksti)          # remove other tags like <html>, <p>
teksti = teksti.replace("&nbsp;", " ")           # common entity
teksti = teksti.strip()

# 3. Split into rows and parse each row into columns
rivit = [row.strip().split(",") for row in teksti.split("\n") if row.strip()]

# 4. Save as CSV
with open("data.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rivit)

print(f"Tallennettu {len(rivit)} riviä")
