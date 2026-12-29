# Copyright 2026 FDevelopUser
# SPDX-License-Identifier: Apache-2.0

from aiogram import Dispatcher

from fgithelper.middlewares.i18n import setup_i18n

__all__ = ["setup_middlewares"]

def setup_middlewares(dp: Dispatcher) -> None:
    setup_i18n(dp)