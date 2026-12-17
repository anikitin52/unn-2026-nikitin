import asyncio
import contextlib

from aiogram.types import CallbackQuery, InlineKeyboardMarkup, Message


async def next_prompt(
    callback: CallbackQuery,
    text: str,
    reply_markup: InlineKeyboardMarkup | None = None,
) -> None:
    """Параллельно deleteMessage, answerCallbackQuery и sendMessage.

    reply_markup — готовая клавиатура следующего шага.
    None — без клавиатуры, так уходит итог заказа.
    """
    message = callback.message
    bot = callback.bot
    if not isinstance(message, Message) or bot is None:
        await callback.answer()
        return

    async def delete_message() -> None:
        with contextlib.suppress(Exception):
            await bot.delete_message(
                chat_id=message.chat.id,
                message_id=message.message_id,
            )

    async def answer_callback_query() -> None:
        with contextlib.suppress(Exception):
            await callback.answer()

    async def send_message() -> None:
        await message.answer(text, reply_markup=reply_markup)

    await asyncio.gather(delete_message(), answer_callback_query(), send_message())
