import logging
import os

from dotenv import load_dotenv

from bot.dispatcher import Dispatcher
from bot.handlers import get_handlers
from bot.long_polling import start_long_polling
from bot.telegram_messenger import TelegramMessenger

logger = logging.getLogger(__name__)
load_dotenv()


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    print("Бот запущен")

    # Получеине токена из переменной окружения
    token = os.getenv("TELEGRAM_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_TOKEN не задан")

    # Получение url из переменной окружения (по умолчанию https://api.telegram.org)
    base_url = os.getenv(
        "TELEGRAM_BASE_URL",
        "https://api.telegram.org",
    )

    # Подключение к Telegram
    messenger = TelegramMessenger(
        token=token,
        base_url=base_url,
    )

    # Создание dispatcher-а и добавление handler-ов
    dispatcher = Dispatcher(messenger)
    dispatcher.add_handlers(*get_handlers())

    # Запуск long-polling
    try:
        start_long_polling(dispatcher, messenger)
    except KeyboardInterrupt:
        logger.info("Bye!")


if __name__ == "__main__":
    main()
