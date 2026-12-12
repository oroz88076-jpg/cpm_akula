import os
import requests
from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
OWNER_ID = os.environ.get("OWNER_ID", "5780682278")

STYLE = """
<style>
* { box-sizing: border-box; }
body {
    background: #101827;
    color: white;
    font-family: Arial;
    text-align: center;
    padding: 20px;
}
.container {
    max-width: 450px;
    margin: 35px auto;
    background: #19263a;
    padding: 25px;
    border-radius: 18px;
}
h1 { color: #54aaff; }
p { color: #cbd5e1; }
button {
    width: 100%;
    padding: 16px;
    margin: 9px 0;
    border: 0;
    border-radius: 12px;
    background: #263b59;
    color: white;
    font-size: 17px;
}
input, textarea {
    width: 100%;
    padding: 13px;
    margin: 9px 0;
    border-radius: 9px;
    border: 0;
}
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
        <meta name="viewport" content="width=device-width, initial-scale=1">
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

SERVICES = {
    "king": "King Rank",
    "cars": "Автомобили",
    "money": "Игровые деньги",
    "clothes": "Одежда",
    "emotions": "Эмоции"
}

@app.route("/services")
def services():
    content = "<p>Выбери услугу:</p>"
    for key, name in SERVICES.items():
        content += f'<a href="/service/{key}"><button>{name}</button></a>'
    content += '<a href="/"><button class="back">⬅️ Назад</button></a>'
    return page("Игровые услуги", content)

@app.route("/service/<name>")
def service(name):
    title = SERVICES.get(name)
    if not title:
        return "Услуга не найдена", 404

    content = f"""
    <p>Услуга: {title}</p>
    <form method="POST" action="/send-request">
        <input type="hidden" name="service" value="{title}">
        <input name="nickname" placeholder="Игровой ник" required maxlength="40">
        <input name="game_id" placeholder="ID игрока" required maxlength="40">
        <textarea name="comment" placeholder="Дополнительная информация" maxlength="500"></textarea>
        <button type="submit">📩 Отправить заявку</button>
    </form>
    <a href="/services"><button class="back">⬅️ Назад</button></a>
    """
    return page(title, content)

@app.route("/send-request", methods=["POST"])
def send_request():
    service = request.form.get("service", "").strip()
    nickname = request.form.get("nickname", "").strip()
    game_id = request.form.get("game_id", "").strip()
    comment = request.form.get("comment", "").strip()

    if service not in SERVICES.values() or not nickname or not game_id:
        return page("Ошибка", """
        <p>Проверь заполнение заявки.</p>
        <a href="/services"><button>Назад</button></a>
        """)

    if not BOT_TOKEN:
        return page("Ошибка", """
        <p>Отправка временно недоступна. Попробуй позже.</p>
        <a href="/services"><button>Назад</button></a>
        """)

    message = (
        "📩 НОВАЯ ЗАЯВКА CPM AKULA\n\n"
        f"Услуга: {service}\n"
        f"Игровой ник: {nickname}\n"
        f"ID игрока: {game_id}\n"
        f"Комментарий: {comment or 'Нет'}"
    )

    try:
        response = requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            json={"chat_id": OWNER_ID, "text": message},
            timeout=15
        )
        response.raise_for_status()
        result = response.json()
        if not result.get("ok"):
            raise RuntimeError("Telegram не принял сообщение")
    except Exception:
        return page("Ошибка", """
        <p>Не удалось отправить заявку. Попробуй позже.</p>
        <a href="/services"><button>Назад</button></a>
        """)

    return page("Заявка отправлена", """
    <p>✅ Твоя заявка отправлена!</p>
    <p>Ожидай ответа.</p>
    <a href="/"><button>На главную</button></a>
    """)

@app.route("/subscription")
def subscription():
    content = """
    <p>⭐ Подписка CPM AKULA</p>
    <p>1 день — 60 Stars</p>
    <p>1 неделя — 300 Stars</p>
    <p>1 месяц — 1200 Stars</p>
    <p>1 год — 5000 Stars</p>
    <p>Оплата через Telegram-бота.</p>
    <a href="/"><button class="back">⬅️ Назад</button></a>
    """
    return page("Подписка", content)

@app.route("/support")
def support():
    content = """
    <p>🛠 Поддержка CPM AKULA</p>
    <p>Обратись к владельцу через Telegram-бота.</p>
    <a href="/"><button class="back">⬅️ Назад</button></a>
    """
    return page("Поддержка", content)

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
