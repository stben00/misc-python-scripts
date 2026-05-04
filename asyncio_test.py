import asyncio
from telegram import Bot

async def get_telegram_gifts(bot_token):
    bot = Bot(token=bot_token)
    gifts = await bot.get_available_gifts()
    for gift in gifts.gifts:
        print(f"ID подарка: {gift.id}, Эмодзи: {gift.sticker.emoji}, Размер файла стикера: {gift.sticker.file_size}, Стоимость: {gift.star_count}")



# Замените на токен бота!
bot_token = "YOUR_BOT_TOKEN_HERE"
asyncio.run(get_telegram_gifts(bot_token))