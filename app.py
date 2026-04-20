from flask import Flask, request, session
import random
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = "secret123"

LIMIT = 6
AD_REWARD = 3

# ---------------- AI ----------------
def generate_post(product, lang, audience, style):
    base = {
        "ar": {
            "hook": f"🔥 إعلان احترافي جاهز لـ: {product}",
            "features": ["جودة عالية", "سهل الاستخدام", "سعر مناسب", "نتائج قوية", "تصميم احترافي"],
            "cta": "🚀 اطلب الآن قبل نفاد العرض!"
        },
        "en": {
            "hook": f"🔥 High converting ad for: {product}",
            "features": ["High quality", "Easy to use", "Affordable", "Strong results", "Modern design"],
            "cta": "🚀 Order now before it's gone!"
        },
        "fr": {
            "hook": f"🔥 Publicité optimisée pour: {product}",
            "features": ["Haute qualité", "Facile à utiliser", "Prix abordable", "Résultats puissants", "Design moderne"],
            "cta": "🚀 Commandez maintenant!"
        }
    }

    d = base[lang]
    f1, f2, f3 = random.sample(d["features"], 3)

    return f"""
{d['hook']}
💎 {product}
✔ {f1}
✔ {f2}
✔ {f3}
🔥 {d['cta']}
"""

# ---------------- TEXTS ----------------
def texts(lang):
    return {
        "ar": {"title": "🔥 AI Generator Pro", "btn": "توليد احترافي", "input": "اكتب المنتج"},
        "en": {"title": "🔥 AI Generator Pro", "btn": "Generate Pro", "input": "Product name"},
        "fr": {"title": "🔥 AI Generator Pro", "btn": "Générer", "input": "Nom du produit"}
    }[lang]

# ---------------- APP ----------------
@app.route("/", methods=["GET", "POST"])
def home():

    if "lang" not in session:
        session["lang"] = "ar"

    lang = session["lang"]
    t = texts(lang)

    if "count" not in session:
        session["count"] = 0
        session["date"] = str(datetime.today().date())

    if session["date"] != str(datetime.today().date()):
        session["count"] = 0
        session["date"] = str(datetime.today().date())

    posts = []
    message = ""

    # language
    if request.method == "POST" and "lang_select" in request.form:
        session["lang"] = request.form["lang_select"]

    lang = session["lang"]
    t = texts(lang)

    # generate
    if request.method == "POST" and "product" in request.form:
        if session["count"] >= LIMIT:
            message = "🚫 Limit reached"
        else:
            product = request.form.get("product")

            posts = [
                generate_post(product, lang, "general", "marketing")
                for _ in range(5)
            ]

            session["count"] += 1

    # ad reward
    if request.method == "POST" and "watch_ad" in request.form:
        session["count"] = max(0, session["count"] - AD_REWARD)
        message = "🎁 +3 uses added!"

    # ---------------- UI ----------------
    return f"""
<html>
<head>
<title>{t['title']}</title>

<style>
body {{
    margin:0;
    font-family:Arial;
    background: linear-gradient(135deg,#000428,#004e92);
    color:white;
    text-align:center;
}}

.container {{
    width:600px;
    margin:auto;
    padding:20px;
}}

.card {{
    background:rgba(255,255,255,0.08);
    padding:20px;
    border-radius:15px;
    margin-top:15px;
}}

input,button,select {{
    padding:12px;
    border:none;
    border-radius:10px;
    margin:5px;
}}

button {{
    background:#ff2d55;
    color:white;
    cursor:pointer;
    font-weight:bold;
}}

.post {{
    background:rgba(255,255,255,0.15);
    padding:10px;
    margin:10px;
    border-radius:10px;
    white-space:pre-line;
}}
</style>

</head>

<body>

<div class="container">

<h1>🔥 AI Generator Pro</h1>

<p>💰 Uses: {session.get("count",0)}/{LIMIT}</p>

<!-- TOP AD -->
<script src="https://www.highperformanceformat.com/5e194dff40876fa46d957a8e9ca0b355/invoke.js"></script>

<div class="card">

<form method="post">
<select name="lang_select" onchange="this.form.submit()">
<option value="ar">🇩🇿 عربي</option>
<option value="en">🇬🇧 English</option>
<option value="fr">🇫🇷 Français</option>
</select>
</form>

<form method="post">
<input name="product" placeholder="{t['input']}" required>
<button type="submit">🚀 {t['btn']}</button>
</form>

<p style="color:red;">{message}</p>

<form method="post">
<button name="watch_ad">🎥 Watch Ad = +3 Uses</button>
</form>

</div>

<!-- MID AD -->
<div style="margin:15px;">
<script src="https://pl29205614.profitablecpmratenetwork.com/5e/0b/eb/5e0bebcb7f79f7d2c3d6e0b81b6d3a68.js"></script>
</div>

<div class="card">

{"".join([f"<div class='post'>{p}</div>" for p in posts])}

</div>

<!-- AD BREAK -->
<div style="margin:10px;color:gold;">
🔥 Advertisement
</div>

<!-- BOTTOM AD -->
<script src="https://pl29205613.profitablecpmratenetwork.com/fa/5c/d6/fa5cd61926606653900ae3cc8d43203f.js"></script>

</div>

</body>
</html>
"""

# ---------------- RUN ----------------
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)