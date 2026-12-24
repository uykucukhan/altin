import urllib.request, ssl, re, json
from flask import Flask, jsonify, send_file

app = Flask(__name__)
ssl._create_default_https_context = ssl._create_unverified_context

def indir(url):
    istek = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(istek).read().decode("utf-8", "ignore")

@app.route("/")
def index():
    return send_file("index.html")

@app.route("/api/dunya")
def dunya():
    html = indir("https://dunyakatilim.com.tr/RemoteWidget/currencies-subpage?pageId=2921&parentPageId=2921")
    m = re.search(r'\(XAU\).*?<td class="col">([\d,]+\.\d+)</td>\s*<td class="col">([\d,]+\.\d+)', html, re.S)
    return jsonify({"alis": float(m.group(1).replace(",", "")), "satis": float(m.group(2).replace(",", ""))})

@app.route("/api/kivanc")
def kivanc():
    veri = json.loads(indir("https://kivanckuyumculuk.com/api/api-settings/default/data"))
    return jsonify({u["productType"]: {"alis": u["buyPrice"], "satis": u["sellPrice"]} for u in veri["object"]})

@app.route("/api/mayda")
def mayda():
    veri = json.loads(indir("https://maydagold.com/kurlar/web.json"))[0]
    sonuc = {}
    for u in veri:
        anahtar = u["adi"] + " " + u["aciklama"]
        sonuc[anahtar] = {"alis": float(u["alis"]), "satis": float(u["satis"])}
    return jsonify(sonuc)
@app.route("/manifest.json")
def manifest():
    return jsonify(
        name="Altın Fiyatları",
        short_name="Altın",
        start_url="/",
        display="standalone",
        background_color="#111111",
        theme_color="#111111",
        icons=[{"src": "/icon.png", "sizes": "512x512", "type": "image/png", "purpose": "any"}],
    )

@app.route("/icon.png")
def icon():
    return send_file("icon.png", mimetype="image/png")
if __name__ == "__main__":
    app.run(debug=True)
