from flask import Flask, render_template_string, url_for

app = Flask(__name__)

STYLE = """
<style>
* { box-sizing: border-box; }
body {
    background: #101827;
    color: white;
    font-family: Arial, sans-serif;
    text-align: center;
    padding: 20px;
}
h1 { color: #54aaff; margin-top: 30px; }
p { color: #cbd5e1; }
.container {
    max-width: 450px;
    margin: 35px auto;
    background: #19263a;
    padding: 25px;
    border-radius: 18px;
}
button {
    width: 100%;
    padding: 17px;
    margin: 9px 0;
    border: 0;
    border-radius: 12px;
    background: #263b59;
    color: white;
    font-size: 17px;
}
button:active { background: #376ca5; }
a { text-decoration: none; }
.back { background: #39465a; }
</style>
"""

def page(title, content):
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport"
              content="width=device-width, initial-scale=1">
        <title>{{ title }} — CPM AKULA</title>
    """ + STYLE + """
    </head>
    <body>
        <div class="container">
            <h1>🦈 CPM AKULA</h1>
            <h2>{{ title }}</h2>
            {{ content|safe }}
        </div>
    </body>
    </html>
    """, title=title, content=content)

@app.route("/")
def home():
    content = """
    <p>CAR PARKING MULTIPLAYER</p>
    <a href="/cpm"><button>🚗 CPM1</button></a>
    <a href="/profile"><button>👤 Мой профиль</button></a>
    <a href="/services"><button>💎 Игровые услуги</button></a>
    <a href="/subscription"><button>⭐ Подписка</button></a>
    <a href="/support"><button>🛠 Поддержка</button></a>
    """
    return page("Главная", content)

@app.route("/cpm")
def cpm():
    content = """
    <p>Car Parking Multiplayer</p>
    <p>Добро пожаловать в игровой раздел!</p>
    <a href="/services"><button>💎 Игровые услуги</button></a>
    <a href="/"><button class="back">⬅️ Назад</button></a>
    """
    return page("CPM1", content)

@app.route("/profile")
def profile():
    content = """
    <p>👤 Мой профиль</p>
    <p>Игровые данные пока не подключены.</p>
    <a href="/"><button class="back">⬅️ Назад</button></a>
    """
    return page("Мой профиль", content)

@app.route("/services")
def services():
    content = """
    <p>Выбери нужную услугу:</p>
    <a href="/service/king"><button>👑 King Rank</button></a>
    <a href="/service/cars"><button>🚘 Автомобили</button></a>
    <a href="/service/money"><button>💰 Игровые деньги</button></a>
    <a href="/service/clothes"><button>👕 Одежда</button></a>
    <a href="/service/emotions"><button>😀 Эмоции</button></a>
    <a href="/"><button class="back">⬅️ Назад</button></a>
    """
    return page("Игровые услуги", content)

SERVICES = {
    "king": "👑 King Rank",
    "cars": "🚘 Автомобили",
    "money": "💰 Игровые деньги",
    "clothes": "👕 Одежда",
    "emotions": "😀 Эмоции"
}

@app.route("/service/<name>")
def service(name):
    title = SERVICES.get(name)
    if not title:
        return "Услуга не найдена", 404

    content = f"""
    <p>{title}</p>
    <p>Здесь будет оформление заявки.</p>
    <a href="/services"><button class="back">⬅️ Назад</button></a>
    """
    return page("Выбранная услуга", content)

@app.route("/subscription")
def subscription():
    content = """
    <p>⭐ Подписка CPM AKULA</p>
    <p>1 день — 60 Stars</p>
    <p>1 неделя — 300 Stars</p>
    <p>1 месяц — 1200 Stars</p>
    <p>1 год — 5000 Stars</p>
    <p>Оплата будет подключена через Telegram-бота.</p>
    <a href="/"><button class="back">⬅️ Назад</button></a>
    """
    return page("Подписка", content)

@app.route("/support")
def support():
    content = """
    <p>🛠 Поддержка CPM AKULA</p>
    <p>Связь с поддержкой пока не подключена.</p>
    <a href="/"><button class="back">⬅️ Назад</button></a>
    """
    return page("Поддержка", content)

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
