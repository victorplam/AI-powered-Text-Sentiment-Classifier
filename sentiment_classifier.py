import os
from dotenv import load_dotenv
import telebot
from transformers import pipeline
print("Текущая рабочая директория:", os.getcwd())
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
print("TOKEN =", TOKEN)
bot = telebot.TeleBot(TOKEN)

classifier = pipeline("sentiment-analysis", model="blanchefort/rubert-base-cased-sentiment")
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    bot.reply_to(message, "Привет! Я умею работать только с текстом. Отправь, пожалуйста, текстовое сообщение.")

@bot.message_handler(func=lambda message: True)
def analyze_sentiment(message):
    text = message.text
    result = classifier(text)[0]

    label = result['label']
    score = result['score']

    if label == "POSITIVE":
        response = f"Позитивный текст (уверенность: {score:.2f})"
    elif label == "NEGATIVE":
        response = f"Негативный текст (уверенность: {score:.2f})"
    else:
        response = f"Нейтральный текст (уверенность: {score:.2f})"

    bot.reply_to(message, response)

print("Бот запущен")
bot.polling()