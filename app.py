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
button:active { background: #376ca5; }
#result {
    margin-top: 20px;
    padding: 18px;
    background: #19263a;
    border-radius: 12px;
}
input {
    width: 90%;
    padding: 12px;
    margin: 8px;
    border-radius: 8px;
}
</style>
</head>
<body>

<h1>🦈 CPM AKULA</h1>
<p>CAR PARKING MULTIPLAYER</p>

<button onclick="show('game')">🚗 CPM1</button>
<button onclick="show('profile')">👤 Мой профиль</button>
<button onclick="show('services')">💎 Игровые услуги</button>
<button onclick="show('subscription')">⭐ Подписка</button>
<button onclick="show('support')">🛠 Поддержка</button>

<div id="result">Добро пожаловать в CPM AKULA!</div>

<script>
function show(page) {
    let result = document.getElementById("result");

    if(page === "game") {
        result.innerHTML = `
        <h3>🚗 Car Parking Multiplayer</h3>
        <p>Выбери нужный раздел.</p>
        <button onclick="show('services')">Игровые услуги</button>
        <button onclick="show('profile')">Мой профиль</button>
        <button onclick="show('home')">Назад</button>`;
    }

    else if(page === "profile") {
        result.innerHTML = `
        <h3>👤 Мой профиль</h3>
        <p>Для отображения игровых данных потребуется официальное подключение к игре.</p>
        <button onclick="show('home')">Назад</button>`;
    }

    else if(page === "services") {
        result.innerHTML = `
        <h3>💎 Игровые услуги</h3>
        <button onclick="service('King Rank')">👑 King Rank</button>
        <button onclick="service('Автомобили')">🚘 Автомобили</button>
        <button onclick="service('Игровые деньги')">💰 Игровые деньги</button>
        <button onclick="service('Одежда')">👕 Одежда</button>
        <button onclick="service('Эмоции')">😀 Эмоции</button>
        <button onclick="show('home')">Назад</button>`;
    }

    else if(page === "subscription") {
        result.innerHTML = `
        <h3>⭐ Подписка CPM AKULA</h3>
        <p>1 день — 60 Stars</p>
        <p>1 неделя — 300 Stars</p>
        <p>1 месяц — 1200 Stars</p>
        <p>1 год — 5000 Stars</p>
        <p>Оплата доступна через Telegram-бота.</p>
        <button onclick="show('home')">Назад</button>`;
    }

    else if(page === "support") {
        result.innerHTML = `
        <h3>🛠 Поддержка</h3>
        <p>Напиши владельцу через Telegram-бота CPM AKULA.</p>
        <button onclick="show('home')">Назад</button>`;
    }

    else {
        result.innerHTML = "Добро пожаловать в CPM AKULA!";
    }
}

function service(name) {
    document.getElementById("result").innerHTML = `
    <h3>💎 ${name}</h3>
    <p>Услуга выбрана.</p>
    <p>Для оформления заявки перейди в Telegram-бота.</p>
    <button onclick="show('services')">Назад</button>`;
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
