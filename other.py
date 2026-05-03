from flask import Flask, render_template, request
import requests
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
app = Flask(__name__)

tokenizer = AutoTokenizer.from_pretrained("sberbank-ai/rugpt3medium_based_on_gpt2")
model = AutoModelForCausalLM.from_pretrained("sberbank-ai/rugpt3medium_based_on_gpt2")

app = Flask(__name__)
@app.route('/', methods=['GET', 'POST'])
def generate_recomendation():
    prompt = (f"посоветуй один популярный фильм для человекаб у которого {mood} настроение")
    inputs = tokenizer(prompt, return_tensors="pt")

    outputs = model.generate(
        **inputs,
        max_lenght=70,
        do_sample=True,
        top_p=0.95,
        temperature=0.9,
    )
    text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return text[len(prompt):].strip()
def index():
    recommendation = ''
    user_text = ''

    if request.method == 'POST':
        user_text = request.form['message']