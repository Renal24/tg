import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
from database import ROUTES

load_dotenv()
bot = Bot(token=os.getenv("7909234577:AAFq9CMjzlEgnhO_Uz2bKYbCGudbqhAWoX8"))
dp = Dispatcher()

# Главное меню
@dp.message(Command("start"))
async def start_menu(message: types.Message):
    builder = InlineKeyboardBuilder()
    for r_id in ROUTES.keys():
        builder.button(text=f"Маршрут-{r_id}", callback_data=f"route_{r_id}")
    builder.adjust(2)
    await message.answer("🚛 Выберите ваш маршрут:", reply_markup=builder.as_markup())

# Показ информации о маршруте
@dp.callback_query(F.data.startswith("route_"))
async def show_route(callback: types.CallbackQuery):
    r_id = callback.data.split("_")[1]
    route = ROUTES[r_id]
    
    text = f"🛣 **{route['name']}**\n\n{route['info']}\n\n🔗 [Открыть навигатор]({route['nav_link']})"
    
    builder = InlineKeyboardBuilder()
    builder.button(text="🔑 Фото ключей", callback_data=f"keys_{r_id}")
    builder.button(text="⬅️ В меню", callback_data="to_main")
    
    await callback.message.edit_text(text, parse_mode="Markdown", reply_markup=builder.as_markup())

# Возврат в меню
@dp.callback_query(F.data == "to_main")
async def back_to_main(callback: types.CallbackQuery):
    await start_menu(callback.message)
    await callback.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())