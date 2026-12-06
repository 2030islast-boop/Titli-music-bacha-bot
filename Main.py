
import os
from pyrogram import Client, filters
from pyrogram.types import Message

API_ID = int(os.environ.get("API_ID", "0"))
API_HASH = os.environ.get("API_HASH", "")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "")

app = Client(
    "titli_music_bacha",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

@app.on_message(filters.command("start"))
async def start(client, message: Message):
    await message.reply_text(
        "🎵 Welcome to Titli Music Bacha!\n\n"
        "Bot is online.\n"
        "Use /help to see commands."
    )

@app.on_message(filters.command("help"))
async def help_command(client, message: Message):
    await message.reply_text(
        "🎧 Titli Music Bacha Commands:\n"
        "/play - Play music\n"
        "/pause - Pause music\n"
        "/resume - Resume music\n"
        "/skip - Skip track\n"
        "/stop - Stop music\n"
        "/queue - Show queue"
    )

if __name__ == "__main__":
    app.run()
