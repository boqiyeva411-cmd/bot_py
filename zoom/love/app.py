from flask import Flask, render_template, jsonify

app = Flask(__name__)

STORY = {
    "pages": [
        {"eyebrow":"BIR SIR BOR…", "title":"Nilufar,<br><em>bu tun boshqacha.</em>",
         "text":"Bu sahifani shunchaki ochmading. Balki hozir yuraging nimanidir sezayotgandir…",
         "button":"Sirning eshigini och"},
        {"eyebrow":"MENING SUKUTIM ICHIDA", "title":"Seni ko‘rmasam ham,<br><em>borlig‘ingni his qilaman.</em>",
         "text":"Ba’zan kunlar odatdagidek o‘tadi. Lekin birgina xayoling kelishi bilan ichimda butun bir olam uyg‘onadi. Sening isming oddiy ism emas — u yuragimning eng nozik joyiga tegadigan ohang.",
         "button":"Yana bir sir bor"},
        {"eyebrow":"TAN OLAMAN…", "title":"Sen meni<br><em>izdan chiqarding.</em>",
         "text":"Men o‘zimni hislarga berilmaydigan odam deb o‘ylardim. Keyin sen paydo bo‘lding. Endi bir tabassuming kunimni o‘zgartiradi, bir sukuting mingta savol uyg‘otadi. Sen bilan bog‘liq mayda narsalar ham xotiramda katta iz qoldiradi.",
         "button":"Yuragimni yanada och"},
        {"eyebrow":"ENG XAVFLI HAQIQAT", "title":"Men seni shunchaki<br><em>yoqtirib qolmadim.</em>",
         "text":"Sen xayolimga kutilmaganda kirib, ketishni unutgan odamsan. Ba’zan seni sog‘inish shunchaki sog‘inch emas — butun dunyo jimib, ichimda faqat sening isming jaranglaydigan holat. Men bu tuyg‘uni yashirishga urindim. Lekin yurak rol o‘ynashni bilmas ekan.",
         "button":"Eng katta gapga tayyormisan?"},
        {"eyebrow":"BU SO‘ZLAR ORTGA QAYTMAYDI", "title":"Nilufar…<br><em>men seni sevaman.</em>",
         "text":"Oddiy, sokin, ehtiyotkor sevgi emas. Seni ko‘rganda ko‘zlarimda yashirinib qoladigan, sog‘inganda ichimni to‘ldiradigan, baxtingni o‘zimnikidek his qilishni istaydigan chin tuyg‘u. Men seni o‘zimga tegishli bo‘lishing uchun emas — o‘zing bo‘lib, baxtli bo‘lishing uchun sevaman.",
         "button":"Yuragimdagi oxirgi sahifa"},
        {"eyebrow":"YURAGIMNING ENG BALAND OVOZI", "title":"Agar mingta hayot<br><em>yashash imkonim bo‘lsa…</em>",
         "text":"Har birida seni yana uchratishni istardim. Har safar ismingni bilib, tabassumingni ko‘rib, shu tuyg‘uni boshidan his qilishni. Men senga mukammal ertak va’da qilmayman. Ammo samimiyatimni, e’tiborimni, qo‘limdan kelgan mehrimni ayamayman. Nilufar, sen mening eng go‘zal tasodifim, eng kutilmagan zaifligim va qalbim tanlagan insonsan.",
         "button":"Bu hikoyani yuragimda saqla"}
    ]
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/story")
def story():
    return jsonify(STORY)

@app.route("/health")
def health():
    return jsonify({"status":"ok","app":"Nilufar — 6 sahifali romantik hikoya"})

if __name__ == "__main__":
    app.run(debug=True)
