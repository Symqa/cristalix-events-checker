from aiogram import F, Router
from aiogram.filters.command import Command
from aiogram.types import Message
import os
import asyncio
from script import get_text

prefix = "!/."
router = Router()


# Основной обработчик
@router.message(Command("start", prefix=prefix))
async def start(message: Message):
    # Является ли пользователь администратором
    if message.from_user.id == int(os.getenv("ADMIN_ID")) or message.from_user.id == int(os.getenv("NASTENKA_ID")):
        await message.answer("Доступ жоска есть")
    else:
        await message.answer("Пошёл ты")


@router.message(Command("go_script", prefix=prefix))
async def script_func(message: Message):
    if message.from_user.id == int(os.getenv("ADMIN_ID")) or message.from_user.id == int(os.getenv("NASTENKA_ID")):
        await message.answer("Скрипт запущен")
        while True:
            await asyncio.sleep(2)
            data = await get_text()
            if data == 'Текста не обнаружено.':
                continue
            await message.answer(data.get("answer"))
    else:
        await message.answer("Нет доступа")


@router.message(F.text == "Люблю Настю")
async def love_nastya(message: Message):
    await message.answer("Все любят Настеньку!!)")