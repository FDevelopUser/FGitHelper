# Copyright 2026 FDevelopUser
# SPDX-License-Identifier: Apache-2.0

from pathlib import Path
from typing import Final, cast

from aiogram import Dispatcher
from aiogram.types import User
from aiogram_i18n import I18nMiddleware
from aiogram_i18n.cores.fluent_compile_core import FluentCompileCore
from aiogram_i18n.managers import BaseManager

LOCALES_DIR: Final[Path] = Path(__file__).resolve().parent.parent / "locales" / "{locale}.ftl"
SUPPORTED_LOCALES: Final[tuple[str, ...]] = ("en", "ru")
DEFAULT_LOCALE: Final[str] = "en"

class LanguageCodeManager(BaseManager):
    """Define locale directly from user.language_code."""
    async def get_locale(self, event_from_user: User | None = None) -> str:
        if event_from_user and event_from_user.language_code:
            lang = event_from_user.language_code.split("-")[0].lower()
            if lang in SUPPORTED_LOCALES:
                return lang
        return cast(str, self.default_locale)

    async def set_locale(self, locale: str, event_from_user: User | None = None) -> None:
        pass

def setup_i18n(dp: Dispatcher) -> I18nMiddleware:
    middleware = I18nMiddleware(
        core=FluentCompileCore(path=LOCALES_DIR),
        manager=LanguageCodeManager(),
        default_locale=DEFAULT_LOCALE,
    )
    middleware.setup(dispatcher=dp)
    return middleware