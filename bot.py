from pyrogram import Client, filters
from pyrogram.errors import UserNotParticipant
from pyrogram.types import Message

api_id = 36897880
api_hash = "8dce511aa79800ba94eb9f327b12fc52"
bot_token = "7918626488:AAHkVqRdYI4t3dc3uh2l8nOjgo7X2ey3HAQ"

STORAGE_CHANNEL = -1002612384406
FORCE_CHANNEL = -1002673167862
FORCE_CHANNEL_LINK = "https://t.me/FilmStore99"

BOT_USERNAME = "@Film_store_Official_bot"

app = Client(
    "film_store_bot",
    api_id=api_id,
    api_hash=api_hash,
    bot_token=bot_token
)

async def is_joined(client, user_id):
    try:
        await client.get_chat_member(FORCE_CHANNEL, user_id)
        return True
    except UserNotParticipant:
        return False

@app.on_message(filters.private & (filters.document | filters.video | filters.audio))
async def save_file(client, message):
    sent = await message.copy(STORAGE_CHANNEL)
    msg_id = sent.id
    link = f"https://t.me/{BOT_USERNAME}?start={msg_id}"
    await message.reply(f"✅ Permanent Link:\n{link}")

@app.on_message(filters.command("start"))
async def start(client, message):
    user_id = message.from_user.id

    if not await is_joined(client, user_id):
        return await message.reply(
            f"📢 আগে চ্যানেলে Join করুন\n{FORCE_CHANNEL_LINK}"
        )

    if len(message.command) > 1:
        msg_id = int(message.command[1])
        await client.copy_message(
            chat_id=message.chat.id,
            from_chat_id=STORAGE_CHANNEL,
            message_id=msg_id,
            protect_content=True
        )
    else:
        await message.reply("📥 ফাইল বা ভিডিও পাঠান")

app.run()
