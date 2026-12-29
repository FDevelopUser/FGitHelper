# Copyright 2026 FDevelopUser
# SPDX-License-Identifier: Apache-2.0

from asyncio import run
from os import environ

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.enums import ParseMode

__version__ = "0.1.0"
__all__ = ["__version__", "create_bot", "create_dispatcher", "main"]

def create_bot() -> Bot:
    proxy_url = environ.get("HTTPS_PROXY")
    session = AiohttpSession(proxy=proxy_url) if proxy_url else AiohttpSession()
    return Bot(
        token=environ["TOKEN"],
        session=session,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

def create_dispatcher() -> Dispatcher:
    dp = Dispatcher()
    return dp

async def _start_polling() -> None:
    bot = create_bot()
    dp = create_dispatcher()
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

def main() -> None:
    run(_start_polling())