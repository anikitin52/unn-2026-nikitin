from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any


# Пользователь
@dataclass(frozen=True)
class User:
    id: int
    telegram_user_id: int
    telegram_first_name: str
    telegram_last_name: str | None
    telegram_username: str | None
    created_at: int
    updated_at: int
    state: str
    order: dict[str, str]


# Интерфейс хранилища
class Storage(ABC):
    # Получение update-а
    @abstractmethod
    def add_update(self, update: dict[str, Any], created_at: int) -> None:
        pass

    # Находит пользователя по его Telegram ID
    @abstractmethod
    def get_user(self, telegram_user_id: int) -> User | None:
        pass

    # Создает запись для нового пользователя
    @abstractmethod
    def create_user(
            self,
            telegram_user_id: int,
            telegram_first_name: str,
            telegram_last_name: str | None,
            telegram_username: str | None,
            created_at: int,
            updated_at: int,
            state: str,
            order: dict[str, str],
    ) -> User:
        pass

    # Обновляет поля профиля пользователя по данным,полученным из Telegram
    @abstractmethod
    def update_profile(
            self,
            telegram_user_id: int,
            telegram_first_name: str,
            telegram_last_name: str | None,
            telegram_username: str | None,
            updated_at: int,
    ) -> None:
        pass

    # Сохраняет прогресс заказа
    @abstractmethod
    def save_order(
            self,
            telegram_user_id: int,
            state: str,
            order: dict[str, str],
            updated_at: int,
    ) -> None:
        pass
