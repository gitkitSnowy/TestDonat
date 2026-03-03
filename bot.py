import os
import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import LabeledPrice, PreCheckoutQuery

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Токен бота (твой)
BOT_TOKEN = "8616039761:AAGdSD0h9iOkT99Kk9MlH8J-kFFrrk88U_s"

# Для Telegram Stars провайдер токен не нужен
PAYMENT_PROVIDER_TOKEN = ""

# Валюта Stars
CURRENCY = "XTR"

# Инициализация
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "👋 Привет! Я бот для приема Telegram Stars.\n\n"
        "Просто напиши сумму от 1 до 1000 и я пришлю счет для оплаты."
    )

@dp.message(F.text)
async def process_amount(message: types.Message):
    try:
        amount = int(message.text.strip())
    except ValueError:
        await message.answer("❌ Напиши число, например: 50")
        return

    if amount < 1 or amount > 1000:
        await message.answer("❌ Сумма должна быть от 1 до 1000")
        return

    prices = [LabeledPrice(label="Stars", amount=amount)]
    
    await message.answer_invoice(
        title="Пожертвование Stars",
        description=f"Ты жертвуешь {amount} Stars",
        payload=f"donation_{message.from_user.id}",
        provider_token=PAYMENT_PROVIDER_TOKEN,
        currency=CURRENCY,
        prices=prices,
    )

@dp.pre_checkout_query()
async def pre_checkout_handler(pre_checkout_query: PreCheckoutQuery):
    await pre_checkout_query.answer(ok=True)

@dp.message(F.successful_payment)
async def successful_payment_handler(message: types.Message):
    amount = message.successful_payment.total_amount
    await message.answer(f"✅ Спасибо за {amount} Stars! Они уже у владельца бота.")

async def main():
    logger.info("Бот запущен")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
