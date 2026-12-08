"""Модель клиента туристической компании."""

from typing import Optional


class Client:
    """Представляет клиента туристической компании.

    Данные хранятся в закрытых атрибутах. Для чтения и изменения
    используются свойства (properties).
    """

    def __init__(
        self,
        *,
        client_id: int,
        surname: str,
        first_name: str,
        address: str,
        phone: str,
        patronymic: Optional[str] = None,
    ) -> None:
        """Создаёт клиента.

        Все параметры, кроме отчества, обязательны. Если отчество
        отсутствует, указывается None.
        """
        self.__id = client_id
        self.__surname = surname
        self.__first_name = first_name
        self.__patronymic = patronymic
        self.__address = address
        self.__phone = phone

    @property
    def id(self) -> int:
        """Уникальный идентификатор клиента."""
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value

    @property
    def surname(self) -> str:
        """Фамилия клиента."""
        return self.__surname

    @surname.setter
    def surname(self, value: str) -> None:
        self.__surname = value

    @property
    def first_name(self) -> str:
        """Имя клиента."""
        return self.__first_name

    @first_name.setter
    def first_name(self, value: str) -> None:
        self.__first_name = value

    @property
    def patronymic(self) -> Optional[str]:
        """Отчество клиента; None, если оно отсутствует."""
        return self.__patronymic

    @patronymic.setter
    def patronymic(self, value: Optional[str]) -> None:
        self.__patronymic = value

    @property
    def address(self) -> str:
        """Адрес клиента."""
        return self.__address

    @address.setter
    def address(self, value: str) -> None:
        self.__address = value

    @property
    def phone(self) -> str:
        """Контактный телефон клиента."""
        return self.__phone

    @phone.setter
    def phone(self, value: str) -> None:
        self.__phone = value
