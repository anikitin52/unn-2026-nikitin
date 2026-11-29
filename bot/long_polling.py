import logging
import time

from bot.dispatcher import Dispatcher
from bot.messenger import Messenger

# Время паузы в случае ошибки
RETRY_DELAY = 5

# Создание logger
logger = logging.getLogger(__name__)


#
def poll_once(dispatcher: Dispatcher, messenger: Messenger, offset: int) -> int:
    """
    Берет обновления, начиная с offset из messenger-а, отдает их в dispatcher
    :param dispatcher: Сюда отправляет обновления
    :param messenger: Отсюда берет обновления
    :param offset: текцщая позиция, с которой берем update
    :return: новый offset
    """
    # Запрос update-ов
    updates = messenger.get_updates(
        offset=offset,
        limit=10,
        timeout=30,
        allowed_updates=["message", "callback_query"],
    )
    # Обработка каждого update-а, потравка в dispatcher
    for update in updates:
        offset = max(offset, update["update_id"] + 1)
        dispatcher.dispatch(update)
    return offset


def start_long_polling(dispatcher: Dispatcher, messenger: Messenger) -> None:
    """
    Бесконечный цикл, работает до остановки процесса вручную
    :param dispatcher:
    :param messenger:
    :return:
    """
    offset = 0
    while True:
        try:
            # Отправка одного запроса. Новый offset сохраняется в локальную переменную
            offset = poll_once(dispatcher, messenger, offset)
        except Exception:
            logger.exception("Polling failed, retrying in %s s", RETRY_DELAY)
            time.sleep(RETRY_DELAY)
