import os
import subprocess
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

def check_server_online(ip: str) -> bool:
    """Check if a server is online by pinging its IP address."""
    try:
        result = subprocess.run(
            ["ping", "-n", "1", "-w", "1000", ip],
            capture_output=True,
            text=True,
            timeout=5
        )
        return result.returncode == 0
    except Exception:
        return False

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    destination = route(user_text)

    if destination == "inventory":
        # Extract server name from message
        server_name = user_text.lower().replace("check server", "").strip()
        if not server_name:
            # List all servers
            servers = []
            import json
            with open("data/server.json", "r") as f:
                servers = json.load(f)
            server_list = "\n".join([f"• {s['name']} ({s['ip']}) - {s['role']}" for s in servers])
            await update.message.reply_text(f"Available servers:\n{server_list}")
            return

        server = get_server(server_name)
        if server:
            is_online = check_server_online(server["ip"])
            status = "🟢 Online" if is_online else "🔴 Offline"
            await update.message.reply_text(
                f"Server: {server['name']}\n"
                f"IP: {server['ip']}\n"
                f"Role: {server['role']}\n"
                f"Status: {status}"
            )
        else:
            await update.message.reply_text(f"Server '{server_name}' not found. Use 'check server' to list all servers.")
    else:
        # Default to GPT response
        response = client.chat.completions.create(
            model="poolside/laguna-m.1:free",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful IT assistant."
                },
                {
                    "role": "user",
                    "content": user_text
                },
            ],
        )

        reply = response.choices[0].message.content
        await update.message.reply_text(reply)


app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
)

print("Bot is running...")
app.run_polling()