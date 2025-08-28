from telegram.ext import ApplicationBuilder, MessageHandler, filters, CallbackQueryHandler, CommandHandler
import os
from dotenv import load_dotenv
from gpt import *
from util import *
# імпорт токена з .env
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
# імпорт ключа з Api_keys.JSON
import json
with open("Api_keys.JSON", "r", encoding="utf-8") as f:
    keys = json.load(f)
openai_api_key = keys.get("openai_api_key")

async def start(update, context):
    msg = load_message("main")
    await send_photo(update, context, "main")
    await send_text(update, context, msg)
    await show_main_menu(update, context, commands={
        "start": "головне меню❤️",
        "date": "Date",
        "gpt": "Запитати GPT"
    })
# GPT
async def gpt(update, context):
    dialog.mode = "gpt"
    await send_photo(update, context, "gpt")
    msg = load_message("gpt")
    await send_text(update, context, msg)

async def gptDialog(update, context):
    text = update.message.text
    prompt = load_prompt("gpt")
    answer = await chatGPT.send_question(prompt, text)
    await send_text(update, context, answer,)
# Date
async def date(update, context):
    dialog.mode = "date"
    msg = load_message("date")
    await send_photo(update, context, "date")
    await send_text_buttons(update, context, msg, {
        "date_grande": "Аріана Гранде 🔥",
        "date_robbie": "Марго Роббі 🔥🔥",
        "date_zendaya": "Зендея 🔥🔥🔥",
        "date_gosling": "Райан Гослінг 😎",
        "date_hardy": "Том Харді 😎😎"
    })

async def dateButton(update, context):
    query = update.callback_query.data
    print(query)
    await update.callback_query.answer()
    await send_photo(update, context, query)
    await send_text(update, context, "Гарний вибір. Тут далі текст")
    prompt = load_prompt(query)
    chatGPT.set_prompt(prompt)



async def dateDialog(update, context):
    text = update.message.text
    my_message = await send_text(update, context, "обробляю ваш запит...")
    answer = await chatGPT.add_message(text)
    await my_message.edit_text(answer)


async def message(update, context):
    dialog.mode = "message"
    msg = load_message("message")
    await send_photo(update, context, "message")
    await send_text_buttons(update, context, msg, {
        "message_next": "Написати повідомлення",
        "message_date": "запросити на побачення",
    })
    dialog.list.clear()

async def messageDialog(update, context):
    text = update.message.text
    dialog.list.append(text)

async def message_button(update, context):
        query = update.callback_query.data
        await update.callback_query.answer()

        prompt = load_prompt(query)
        user_chat_history = "/n/n".join(dialog.list)
        my_message = await send_text(update, context, "Зачекайте, будь ласка, я обробляю ваш запит...")
        answer = await chatGPT.send_question(prompt, user_chat_history)
        await my_message.edit_text(answer)
# User Profile dialog
async def profile(update, context):
    dialog.mode = "profile"
    msg = load_message("profile")
    await send_photo(update, context, "profile")
    await send_text(update, context, msg)
    dialog.user.clear()
    dialog.counter = 0
    await send_text(update, context, "скільки вам років?")

async def profileDialog(update, context):
    text = update.message.text
    dialog.counter += 1

    if dialog.counter == 1:
        dialog.user["age"] = text
        await send_text(update, context, "Ким ви працюєте?")
    if dialog.counter == 2:
        dialog.user["occupation"] = text
        await send_text(update, context, "яке ваше хобі?")
        dialog.counter += 1
    if dialog.counter == 3:
        dialog.user["hobby"] = text
        await send_text(update, context, "що вас дратує?")
        dialog.counter += 1
    if dialog.counter == 4:
       dialog.user["anoys"] = text
       await send_text(update, context, "мета?")
       dialog.counter += 1
    if dialog.counter == 5:
        dialog.user["goals"] = text
        prompt = load_prompt("profile")
        user_info = dialog_user_info_to_str(dialog.user)
        my_message = await send_text(update, context, "Дякую за інформацію! Зачекайте на профіль...")
        answer = await chatGPT.send_question(prompt, user_info)
        await my_message.edit_text(answer)

# Opener
async def opener(update, context):
    dialog.mode = "opener"
    msg = load_message("opener")
    await send_photo(update, context, "opener")
    await send_text(update, context, msg)
    dialog.user.clear()
    dialog.counter = 0
    await send_text(update, context, "girl name?")

async def opener_dialog(update, context):
    text = update.message.text
    dialog.counter += 1

    if dialog.counter == 1:
        dialog.user["name"] = text
        await send_text(update, context, "Скільки років партнеру?")
    if dialog.counter == 2:
        dialog.user["age"] = text
        await send_text(update, context, "Оцініть зовнішність партнера від 1 до 10")
        dialog.counter += 1
    if dialog.counter == 3:
        dialog.user["handsome"] = text
        await send_text(update, context, "Ким працює партнер?")
        dialog.counter += 1
    if dialog.counter == 4:
       dialog.user["occupation"] = text
       await send_text(update, context, "Яка мета знайомства?")
       dialog.counter += 1
    if dialog.counter == 5:
        dialog.user["goals"] = text
        prompt = load_prompt("opener")
        user_info = dialog_user_info_to_str(dialog.user)
        my_message = await send_text(update, context, "Дякую за інформацію! Зачекайте на меседж...")
        answer = await chatGPT.send_question(prompt, user_info)
        await my_message.edit_text(answer)


async def hello(update, context):
    if dialog.mode == "gpt":
        await gptDialog(update, context)
    elif dialog.mode == "date":
        await dateDialog(update, context)
    elif dialog.mode == "message":
        await message(update, context)
    elif dialog.mode == "profile":
        await profileDialog(update, context)
    elif dialog.mode == "opener":
        await opener_dialog(update, context)

dialog = Dialog()
dialog.mode = None
dialog.list = []
dialog.user = {}
dialog.counter = 0

chatGPT = ChatGptService(token=openai_api_key)
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("gpt", gpt))
app.add_handler(CommandHandler("date", date))
app.add_handler(CommandHandler("message", message))
app.add_handler(CommandHandler("profile", profile))
app.add_handler(CommandHandler("opener", opener))

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, hello))
app.add_handler(CallbackQueryHandler(dateButton, pattern="^date_.*"))
app.add_handler(CallbackQueryHandler(message_button, pattern="^message_.*"))
 
app.run_polling()