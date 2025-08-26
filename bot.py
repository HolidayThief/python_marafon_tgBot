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
        "start": "головне меню",
        "option2": "Option 2",
        "gpt": "Запитати GPT"
    })

async def gpt(update, context):
    dialog.mode = "gpt"
    await send_photo(update, context, "gpt")
    msg = load_message("gpt")
    await send_text(update, context, msg)

async def gptDialog(update, context):
    text = update.message.text
    prompt = load_prompt("gpt")
    answer = await chatGPT.send_question(prompt, text)
    await send_text(update, context, answer)
    
async def hello(update, context):
    if dialog.mode == "gpt":
        await gptDialog(update, context)
dialog = Dialog()
dialog.mode = None

chatGPT = ChatGptService(token=openai_api_key)
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("gpt", gpt))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, hello))
#app.add_handler(CallbackQueryHandler(buttons_handler))

app.run_polling()