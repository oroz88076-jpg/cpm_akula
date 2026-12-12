from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CPM AKULA</title>
<style>
body {
    background: #101827;
    color: white;
    font-family: Arial;
    text-align: center;
    padding: 20px;
}
h1 { color: #54aaff; }
button {
    width: 100%;
    padding: 17px;
    margin: 8px 0;
    border: 0;
    border-radius: 12px;
    background: #263b59;
    color: white;
    font-size: 17px;
}
#result {
    margin-top: 20px;
    padding: 15px;
    background: #19263a;
    border-radius: 12px;
}
</style>
</head>
<body>
<h1>🦈 CPM AKULA</h1>
<p>CAR PARKING MULTIPLAYER</p>

<button onclick="show('CPM1')">🚗 CPM1</button>
<button onclick="show('profile')">👤 Мой профиль</button>
<button onclick="show('services')">💎 Игровые услуги</button>
<button onclick="show('subscription')">⭐ Подписка</button>
<button onclick="show('support')">🛠 Поддержка</button>

<div id="result">Добро пожаловать в CPM AKULA!</div>

<script>
function show(page) {
    const pages = {
        CPM1: "🚗 Car Parking Multiplayer 1",
        profile: "👤 Профиль CPM AKULA",
        services: "💎 King Rank, автомобили, деньги, одежда и эмоции",
        subscription: "⭐ Раздел подписки",
        support: "🛠 Поддержка пользователей"
    };
    document.getElementById("result").innerText = pages[page];
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
