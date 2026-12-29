# Copyright 2026 FDevelopUser
# SPDX-License-Identifier: Apache-2.0

from aiogram import Router

from fgithelper.commands import about

router = Router(name="commands_root")
router.include_routers(
    about.router,
)

__all__ = ["router"]