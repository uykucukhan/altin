import urllib.request, ssl, re, json

ssl._create_default_https_context = ssl._create_unverified_context

def indir(url):
    istek = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(istek, timeout=30).read().decode("utf-8", "ignore")

sonuc = {}

try:
    html = indir("https://dunyakatilim.com.tr/RemoteWidget/currencies-subpage?pageId=2921&parentPageId=2921")
    m = re.search(r"\(XAU\).*?<td class=\"col\">([\d\.,]+)</td>\s*<td class=\"col\">([\d\.,]+)</td>", html, re.S)
    sonuc["dunya"] = {"alis": float(m.group(1).replace(".", "").replace(",", ".")), "satis": float(m.group(2).replace(".", "").replace(",", "."))}
except Exception as e:
    print("dunya hata:", e)
    sonuc["dunya"] = {}

try:
    veri = json.loads(indir("https://kivanckuyumculuk.com/api/api-settings/default/data"))
    sonuc["kivanc"] = {u["productType"]: {"alis": u["buyPrice"], "satis": u["sellPrice"]} for u in veri["object"]}
except Exception as e:
    print("kivanc hata:", e)
    sonuc["kivanc"] = {}

try:
    veri = json.loads(indir("https://maydagold.com/kurlar/web.json"))[0]
    sonuc["mayda"] = {u["adi"] + " " + u["aciklama"]: {"alis": float(u["alis"]), "satis": float(u["satis"])} for u in veri}
except Exception as e:
    print("mayda hata:", e)
    sonuc["mayda"] = {}

with open("veri.json", "w", encoding="utf-8") as f:
    json.dump(sonuc, f, ensure_ascii=False)

print("veri.json yazildi")
