import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
from openai import OpenAI
from agent.router import route
from tools.inventory import get_server

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
OPENROUTER_KEY = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_KEY,
)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text

    route_type = route(user_text)

    # CASE 1: INVENTORY TOOL
    if route_type == "inventory":
        parts = user_text.split()
        server_name = parts[-1]

        server = get_server(server_name)

        if server:
            reply = f"""
Server: {server['name']}
IP: {server['ip']}
Role: {server['role']}
"""
        else:
            reply = "Server not found."

        await update.message.reply_text(reply)
        return

    # CASE 2: GPT fallback (your original logic stays SAME)
    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful IT assistant."},
            {"role": "user", "content": user_text},
        ],
    )

    reply = response.choices[0].message.content
    await update.message.reply_text(reply)

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("Bot is running...")
app.run_polling()