import asyncio
import aiohttp
import os
from aiohttp import web
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

API_TOKEN = "8964378303:AAEU_NgUEnJ5VI_MRIt0gboTlVaeUiRQw54"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start_command(message: types.Message):
    await message.answer(
        "📚 Salom!\n\n"
        "Kitob nomini yuboring.\n"
        "Masalan:\n"
        "Harry Potter\n"
        "Sherlock Holmes"
    )


@dp.message()
async def search_books(message: types.Message):
    book_name = message.text.strip()

    await message.answer("🔍 Qidiryapman...")

    url = "https://en.wikipedia.org/w/api.php"

    params = {
        "action": "query",
        "list": "search",
        "srsearch": book_name,
        "format": "json",
        "utf8": 1
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=params) as response:

                if response.status != 200:
                    await message.answer("❌ Wikipedia serveriga ulanib bo'lmadi.")
                    return

                result = await response.json()

        search_results = result.get("query", {}).get("search", [])

        if not search_results:
            await message.answer("❌ Kitob topilmadi.")
            return

        book = search_results[0]

        title = book["title"]

        snippet = (
            book["snippet"]
            .replace("<span class=\"searchmatch\">", "")
            .replace("</span>", "")
            .replace("&quot;", "\"")
            .replace("&amp;", "&")
        )

        page_link = (
            "https://en.wikipedia.org/wiki/"
            + title.replace(" ", "_")
        )

        await message.answer(
            f"📚 {title}\n\n"
            f"📖 {snippet}\n\n"
            f"🔗 {page_link}"
        )

    except Exception as e:
        await message.answer(f"❌ Xatolik:\n{e}")


# ---------- WEB SERVER (Render uchun) ----------

async def handle(request):
    return web.Response(text="Bot is running.")


async def start_web_server():
    app = web.Application()
    app.router.add_get("/", handle)

    runner = web.AppRunner(app)
    await runner.setup()

    port = int(os.getenv("PORT", 10000))

    site = web.TCPSite(
        runner,
        host="0.0.0.0",
        port=port
    )

    await site.start()

    print(f"Web server running on {port}")


# ---------- MAIN ----------

async def main():

    await start_web_server()

    await bot.delete_webhook(drop_pending_updates=True)

    while True:
        try:
            print("Bot started...")
            await dp.start_polling(bot)

        except Exception as e:
            print(e)
            await asyncio.sleep(5)


if __name__ == "__main__":
    asyncio.run(main())
