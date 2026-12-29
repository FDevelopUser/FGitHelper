# Copyright 2026 FDevelopUser
# SPDX-License-Identifier: Apache-2.0

from aiogram import Router, types
from aiogram.filters import Command
from aiogram_i18n import I18nContext

router = Router(name="about_command")

@router.message(Command("about"))
async def cmd_about(message: types.Message, i18n: I18nContext) -> None:
    await message.answer(
        i18n.get("about-messages"),
        disable_web_page_preview=True,
    )