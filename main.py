import asyncio
import aiohttp
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiohttp import web

# 🔴 BotFather bergan oxirgi yangi tokeningiz
API_TOKEN = "8964378303:AAGey4aao93EECJNPhRH7UidSz7tJhBWIU8"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_command(message: types.Message):
    await message.answer(
        "🇺🇿 Salom!\n\nKitob nomini yuboring.\nMasalan:\nHarry Potter\nSherlock Holmes 📚"
    )

@dp.message()
async def search_books(message: types.Message):
    book_name = message.text.strip()
    await message.answer("🔍 Qidiryapman...")

    # 🌟 Wikipedia API
    url = "https://en.wikipedia.org/w/api.php"
    api_params = {
        "action": "query",
        "list": "search",
        "srsearch": f"{book_name} book",
        "format": "json"
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=api_params) as response:
                if response.status != 200:
                    await message.answer("❌ Wikipedia serveriga ulanib bo'lmadi.")
                    return

                result = await response.json()
                search_results = result.get("query", {}).get("search", [])

        if not search_results:
            await message.answer("❌ Afsuski, bunday kitob topilmadi.")
            return

        top_book = search_results[0]
        title = top_book.get("title", "Noma'lum")

        snippet = (
            top_book.get("snippet", "")
            .replace("<span class=\"searchmatch\">", "")
            .replace("</span>", "")
            .replace("&quot;", "\"")
            .replace("&amp;", "&")
        )

        read_link = f"https://en.wikipedia.org/wiki/{title.replace(' ', '_')}"

        await message.answer(
            f"📚 Topildi!\n\n"
            f"📌 Nom: {title}\n"
            f"📖 Ma'lumot: {snippet[:150]}...\n\n"
            f"🔗 O'qish va Yuklab olish:\n{read_link}"
        )

    except Exception as e:
        await message.answer(f"❌ Xatolik yuz berdi: {str(e)}")

# Render portini aldaydigan mini-veb-server
async def handle(request):
    return web.Response(text="Bot Server is Live!")

async def start_web_server():
    app = web.Application()
    app.router.add_get('/', handle)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 10000))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()

async def main():
    await start_web_server()
    while True:
        try:
            await bot.delete_webhook(drop_pending_updates=True)
            await dp.start_polling(bot)
        except Exception:
            await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(main())
