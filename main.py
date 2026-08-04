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
    await message.answer("🔍 Internet omboridan qidiryapman, iltimos kuting... / Ищу в базе данных...")
    
    # 🌟 MANZILNI TO'LIQLIGICHA BITTA MATN ICHIGA QATTIQ YOZDURDIK:
    url = f"https://openlibrary.org/search.json?q={book_name}&limit=1"
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status != 200:
                    await message.answer("❌ Kitoblar omboriga ulanib bo'lmadi. / Ошибка подключения к базе.")
                    return
                
                # Saytdan kelgan ma'lumotni xavfsiz o'qish
                result = await response.json(content_type=None)
                docs = result.get("docs", [])
        
        if not docs:
            await message.answer("❌ Afsuski, bunday kitob topilmadi. / К сожалению, книга не найдена.")
            return
            
        book = docs[0]
        title = book.get("title", "Noma'lum / Неизвестно")
        
        authors = book.get("author_name", [])
        author = ", ".join(authors) if authors else "Noma'lum / Неизвестно"
        year = book.get("first_publish_year", "Noma'lum / Неизвестно")
        
        edition_key = None
        if book.get("cover_edition_key"):
            edition_key = book.get("cover_edition_key")
        elif book.get("edition_key") and len(book.get("edition_key")) > 0:
            edition_key = book.get("edition_key")[0]
            
        if edition_key:
            read_link = f"https://openlibrary.org/books/{edition_key}"
            download_text = f"🔗 O'qish va Yuklab olish / Читать и Скачать:\n{read_link}"
        else:
            download_text = "❌ Raqamli varianti topilmadi. / Цифровая версия недоступна."

        await message.answer(
            f"📚 Topildi! / Найдено!\n\n"
            f"📌 Nom / Название: {title}\n"
            f"✍️ Muallif / Автор: {author}\n"
            f"📅 Yil / Год: {year}\n\n"
            f"{download_text}"
        )
        
    except Exception as e:
        await message.answer(f"❌ Xatolik yuz berdi / Ошибка: {str(e)}")

async def main():
    print("Bot muvaffaqiyatli ishga tushdi...")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
