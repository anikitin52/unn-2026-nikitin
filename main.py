import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.client.telegram import TelegramAPIServer
from aiogram.fsm.storage.memory import MemoryStorage, SimpleEventIsolation
from aiogram.utils.backoff import BackoffConfig
from dotenv import load_dotenv

from bot.handlers import get_routers
from bot.log_handlers import log_handlers


async def main() -> None:
    """Собрать Bot и Dispatcher и запустить long polling."""
    load_dotenv()

    session = AiohttpSession(
        api=TelegramAPIServer.from_base(os.environ["TELEGRAM_BASE_URL"]),
        timeout=60.0,
        limit=100,
    )
    bot = Bot(
        token=os.environ["TELEGRAM_TOKEN"],
        session=session,
        default=DefaultBotProperties(),
    )
    dispatcher = Dispatcher(
        storage=MemoryStorage(),
        events_isolation=SimpleEventIsolation(),
    )
    dispatcher.include_routers(*get_routers())
    log_handlers(dispatcher)
    await dispatcher.start_polling(
        bot,
        polling_timeout=10,
        handle_as_tasks=True,
        backoff_config=BackoffConfig(
            min_delay=1.0, max_delay=5.0, factor=1.3, jitter=0.1
        ),
        allowed_updates=dispatcher.resolve_used_update_types(),
        handle_signals=True,
        close_bot_session=True,
        tasks_concurrency_limit=None,
        tasks_shutdown_timeout=None,
    )


if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG)
    asyncio.run(main())
