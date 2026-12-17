from config import (
    TEXT_WELCOME, TEXT_ABOUT, TEXT_ADDRESSES, TEXT_PAID_SERVICES,
    TEXT_ABOUT_FOK, TEXT_CONTACTS, SITE_URL,
    TEXT_AVANGARD_MENU, TEXT_AVANGARD_ABOUT, TEXT_AVANGARD_CONTACTS
)
from keyboards import (
    main_menu_kb, back_to_menu_kb,
    avangard_menu_kb, back_to_avangard_kb
)
from maxbot.types import InlineKeyboardMarkup, InlineKeyboardButton


def register(dp, bot):

    @dp.callback()
    async def on_callback(cb):
        print(f"CALLBACK: payload={cb.payload} user={getattr(cb, 'user', None)}")

        user_id = None
        if hasattr(cb, "user") and cb.user is not None:
            user_id = getattr(cb.user, "id", None) or (
                cb.user.get("user_id") if isinstance(cb.user, dict) else None
            )
        if user_id is None:
            user_id = getattr(cb, "user_id", None)

        print(f"CALLBACK: resolved user_id={user_id}")

        payload = cb.payload

        if payload == "about":
            kb = InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="🌐 Перейти на сайт", url=SITE_URL)],
                [InlineKeyboardButton(text="🏠 На главную", callback_data="back_to_menu")],
            ])
            await bot.send_message(user_id=user_id, text=TEXT_ABOUT,
                                   reply_markup=kb, format="markdown")

        elif payload == "addresses":
            await bot.send_message(user_id=user_id, text=TEXT_ADDRESSES,
                                   reply_markup=back_to_menu_kb, format="markdown")

        elif payload == "paid_services":
            kb = InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="🌐 Перейти на сайт", url=SITE_URL)],
                [InlineKeyboardButton(text="🏠 На главную", callback_data="back_to_menu")],
            ])
            await bot.send_message(user_id=user_id, text=TEXT_PAID_SERVICES,
                                   reply_markup=kb, format="markdown")

        elif payload == "about_fok":
            await bot.send_message(user_id=user_id, text=TEXT_ABOUT_FOK,
                                   reply_markup=back_to_menu_kb, format="markdown")

        elif payload == "contacts":
            await bot.send_message(user_id=user_id, text=TEXT_CONTACTS,
                                   reply_markup=back_to_menu_kb, format="markdown")

        # --- АВАНГАРД ---
        elif payload == "avangard_menu":
            await bot.send_message(
                user_id=user_id,
                text=TEXT_AVANGARD_MENU,
                reply_markup=avangard_menu_kb,
                format="markdown"
            )

        elif payload == "avangard_about":
            await bot.send_message(
                user_id=user_id,
                text=TEXT_AVANGARD_ABOUT,
                reply_markup=back_to_avangard_kb,
                format="markdown"
            )

        elif payload == "avangard_contacts":
            await bot.send_message(
                user_id=user_id,
                text=TEXT_AVANGARD_CONTACTS,
                reply_markup=back_to_avangard_kb,
                format="markdown"
            )

        elif payload == "back_to_menu":
            await bot.send_message(user_id=user_id, text=TEXT_WELCOME,
                                   reply_markup=main_menu_kb, format="markdown")
