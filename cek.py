import urllib.request
import json
import ssl

ssl._create_default_https_context = ssl._create_unverified_context

url = "https://finans.truncgil.com/v4/today.json"
istek = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

with urllib.request.urlopen(istek) as cevap:
    veri = json.loads(cevap.read().decode("utf-8"))

sonuc = {
    "gram": veri["GRA"]["Selling"],
    "ceyrek": veri["CEYREKALTIN"]["Selling"],
    "yarim": veri["YARIMALTIN"]["Selling"],
    "tam": veri["TAMALTIN"]["Selling"],
    "tarih": veri["Update_Date"]
}

with open("veri.json", "w", encoding="utf-8") as f:
    json.dump(sonuc, f)

print("Kaydedildi:", sonuc)