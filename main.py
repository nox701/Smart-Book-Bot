import asyncio
import aiohttp
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# 🔴 BotFather bergan tokeningiz
API_TOKEN = "8964378303:AAEU_NgUEnJ5VI_MRIt0gboTlVaeUiRQw54"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_command(message: types.Message):
    await message.answer(
        "🇺🇿 Salom! Men aqlli kitob qidiruvchi botman.\n"
        "Menga o'qmoqchi bo'lgan kitobingiz nomini inglizcha yoki ruscha yozib yuboring (Masalan: Harry Potter, Sherlock Holmes)! 📚\n\n"
        "🇷🇺 Привет! Я умный бот для поиска книг.\n"
        "Напишите мне название любой книги на английском или русском языке (Например: Harry Potter)! 📚"
    )

@dp.message()
async def search_books(message: types.Message):
    book_name = message.text
    await message.answer("🔍 Kutubxonadan qidiryapman, iltimos kuting... / Ищу в базе данных...")
    
    # 🌟 TEKIN SERVERLAR UCHUN MAXSUS RUXSAT ETILGAN ULKAN BAZA:
    url = f"https://wikipedia.org{book_name}+book&format=json"
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                result = await response.json()
                search_results = result.get("query", {}).get("search", [])
        
        if not search_results:
            await message.answer("❌ Afsuski, bunday kitob topilmadi. / К сожалению, книга не найдена.")
            return
            
        # Eng to'g'ri kelgan kitob ma'lumotini olish
        top_book = search_results[0]
        title = top_book.get("title", "Noma'lum")
        snippet = top_book.get("snippet", "").replace("<span class=\"searchmatch\">", "").replace("</span>", "")
        page_id = top_book.get("pageid")
        
        read_link = f"https://wikipedia.org{page_id}"
        
        await message.answer(
            f"📚 Topildi! / Найдено!\n\n"
            f"📌 Nom / Название: {title}\n"
            f"📖 Ma'lumot / Инфо: {snippet[:150]}...\n\n"
            f"🔗 O'qish va Yuklab olish / Читать и Скачать:\n{read_link}"
        )
        
    except Exception as e:
        await message.answer(f"❌ Xatolik yuz berdi / Ошибка: {str(e)}")

async def main():
    while True:
        try:
            print("Bot muvaffaqiyatli ishga tushdi...")
            await bot.delete_webhook(drop_pending_updates=True)
            await dp.start_polling(bot)
        except Exception as e:
            await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(main())
