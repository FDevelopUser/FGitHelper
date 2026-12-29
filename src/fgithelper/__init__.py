# Copyright 2026 FDevelopUser
# SPDX-License-Identifier: Apache-2.0

import logging

from asyncio import run
from os import environ

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.enums import ParseMode
from aiogram.exceptions import TelegramNetworkError

from fgithelper.commands import router as commands_router
from fgithelper.middlewares import setup_middlewares

__version__ = "0.1.0"
__all__ = ["__version__", "create_bot", "create_dispatcher", "main"]

def create_bot() -> Bot:
    proxy_url = environ.get("HTTPS_PROXY") or environ.get("https_proxy")
    session = AiohttpSession(proxy=proxy_url) if proxy_url else AiohttpSession()
    return Bot(
        token=environ["TOKEN"],
        session=session,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

def create_dispatcher() -> Dispatcher:
    dp = Dispatcher()

    setup_middlewares(dp)
    dp.include_router(commands_router)
    return dp

async def _start_polling() -> None:
    bot = create_bot()
    dp = create_dispatcher()
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    run(_start_polling())