from flask import Flask, render_template, request
import requests

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"


def get_mood(user_input):
    prompt = (f"Определи настроение по тексту.Ответ дай одним словом:(грустный, весёлый, страшный, романтический, спокойный, драматичный)Текст: {user_input}")

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        },
        timeout=60
    )
    data = response.json()
    return data.get("response", "").strip()



def get_movie(mood):
    prompt = (f"Ты эксперт по фильмам выбери один фильм под настроение: {mood}Ответ дай ТОЛЬКО названием фильм без обьяснениями ответь на русском")

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False,
        },
        timeout=90
    )

    data = response.json()
    return data.get("response", "").strip()


@app.route('/', methods=['GET', 'POST'])
def index():
    user_input = ""
    mood_text = ""
    movie_text = ""

    if request.method == 'POST':

        mood_input = request.form.get('mood_input', '').strip()

        user_input = request.form.get('message', '').strip()
        # не пустой ли
        if user_input:
            if mood_input:
                mood_text = mood_input
            else:
                mood_text = get_mood(user_input)

            movie_text = get_movie(mood_text)

        else:
            movie_text = "введите текст"

    return render_template(
        "index.html",
        mood=mood_text,
        result=movie_text,
        user_input=user_input
    )

if __name__ == '__main__':
    app.run(debug=True)