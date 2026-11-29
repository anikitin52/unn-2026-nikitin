
import logging
import os

from dotenv import load_dotenv

from bot.clock import SystemClock
from bot.dispatcher import Dispatcher
from bot.handlers import get_handlers
from bot.long_polling import start_long_polling
from bot.sqlite_storage import SqliteStorage
from bot.telegram_messenger import TelegramMessenger


logger = logging.getLogger(__name__)

load_dotenv()


def main() -> None:
    logging.basicConfig(level=logging.INFO)

    # Получение настроек из переменных окружения
    token = os.getenv("TELEGRAM_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_TOKEN не задан")

    base_url = os.getenv(
        "TELEGRAM_BASE_URL",
        "https://api.telegram.org",
    )

    database_path = os.getenv(
        "SQLITE_PATH",
        "data/bot.db",
    )

    migrations_dir = os.getenv(
        "MIGRATIONS_DIR",
        "migrations",
    )

    # Создание основных компонентов
    messenger = TelegramMessenger(
        token=token,
        base_url=base_url,
    )

    clock = SystemClock()

    storage = SqliteStorage(
        path=database_path,
        migrations_dir=migrations_dir,
    )

    # Создание dispatcher-а и добавление handler-ов
    dispatcher = Dispatcher(messenger)
    dispatcher.add_handlers(
        *get_handlers(
            clock=clock,
            storage=storage,
        )
    )

    logger.info("Бот запущен")

    # Запуск long-polling
    try:
        start_long_polling(dispatcher, messenger)
    except KeyboardInterrupt:
        logger.info("Bye!")


if __name__ == "__main__":
    main()
