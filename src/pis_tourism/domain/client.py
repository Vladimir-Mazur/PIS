"""Модель клиента туристической компании."""

from typing import Optional


class Client:
    """Представляет клиента туристической компании.

    Все поля инкапсулированы. Допустимость значений проверяется
    статическими методами при создании объекта и при изменении полей.
    """

    @staticmethod
    def validate_id(value: int) -> int:
        """Проверяет идентификатор клиента."""
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Идентификатор клиента должен быть целым числом.")
        if value <= 0:
            raise ValueError("Идентификатор клиента должен быть положительным.")
        return value

    @staticmethod
    def validate_surname(value: str) -> str:
        """Проверяет и очищает фамилию."""
        if not isinstance(value, str):
            raise TypeError("Фамилия должна быть строкой.")
        value = value.strip()
        if not value:
            raise ValueError("Фамилия не может быть пустой.")
        if not any(char.isalpha() for char in value):
            raise ValueError("Фамилия должна содержать буквы.")
        if any(not (char.isalpha() or char in " -'’") for char in value):
            raise ValueError("Фамилия может содержать только буквы, пробелы и дефисы.")
        return value

    @staticmethod
    def validate_first_name(value: str) -> str:
        """Проверяет и очищает имя."""
        if not isinstance(value, str):
            raise TypeError("Имя должно быть строкой.")
        value = value.strip()
        if not value:
            raise ValueError("Имя не может быть пустым.")
        if not any(char.isalpha() for char in value):
            raise ValueError("Имя должно содержать буквы.")
        if any(not (char.isalpha() or char in " -'’") for char in value):
            raise ValueError("Имя может содержать только буквы, пробелы и дефисы.")
        return value

    @staticmethod
    def validate_patronymic(value: Optional[str]) -> Optional[str]:
        """Проверяет отчество; None означает, что отчество отсутствует."""
        if value is None:
            return None
        if not isinstance(value, str):
            raise TypeError("Отчество должно быть строкой или None.")
        value = value.strip()
        if not value:
            raise ValueError("Пустое отчество следует указывать как None.")
        if not any(char.isalpha() for char in value):
            raise ValueError("Отчество должно содержать буквы.")
        if any(not (char.isalpha() or char in " -'’") for char in value):
            raise ValueError("Отчество может содержать только буквы, пробелы и дефисы.")
        return value

    @staticmethod
    def validate_address(value: str) -> str:
        """Проверяет и очищает адрес клиента."""
        if not isinstance(value, str):
            raise TypeError("Адрес должен быть строкой.")
        value = value.strip()
        if not value:
            raise ValueError("Адрес не может быть пустым.")
        if len(value) > 250:
            raise ValueError("Адрес не должен превышать 250 символов.")
        if not any(char.isalnum() for char in value):
            raise ValueError("Адрес должен содержать буквы или цифры.")
        if any(ord(char) < 32 for char in value):
            raise ValueError("Адрес не должен содержать управляющие символы.")
        return value

    @staticmethod
    def validate_phone(value: str) -> str:
        """Проверяет телефон и приводит его к международному формату.

        Поддерживаются международные номера с '+', российские номера
        из 10 цифр, а также российские номера с начальной 7 или 8.
        """
        if not isinstance(value, str):
            raise TypeError("Телефон должен быть строкой.")
        value = value.strip()
        if not value:
            raise ValueError("Телефон не может быть пустым.")
        if any(not (char.isdigit() or char in "+ ()-.") for char in value):
            raise ValueError("Телефон содержит недопустимые символы.")
        if value.count("+") > 1 or ("+" in value and not value.startswith("+")):
            raise ValueError("Знак '+' может находиться только в начале номера.")

        digits = "".join(char for char in value if char.isdigit())
        if len(digits) == 10:
            digits = "7" + digits
        elif len(digits) == 11 and digits.startswith("8"):
            digits = "7" + digits[1:]
        elif len(digits) == 11 and digits.startswith("7"):
            pass
        elif not value.startswith("+"):
            raise ValueError("Укажите российский номер или международный номер с '+'.")

        if not 8 <= len(digits) <= 15 or digits.startswith("0"):
            raise ValueError("Телефон должен содержать от 8 до 15 цифр и код страны.")
        return "+" + digits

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
        """Создаёт клиента только с допустимыми значениями всех полей."""
        self.__id = self.validate_id(client_id)
        self.__surname = self.validate_surname(surname)
        self.__first_name = self.validate_first_name(first_name)
        self.__patronymic = self.validate_patronymic(patronymic)
        self.__address = self.validate_address(address)
        self.__phone = self.validate_phone(phone)

    @property
    def id(self) -> int:
        """Уникальный идентификатор клиента."""
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = self.validate_id(value)

    @property
    def surname(self) -> str:
        """Фамилия клиента."""
        return self.__surname

    @surname.setter
    def surname(self, value: str) -> None:
        self.__surname = self.validate_surname(value)

    @property
    def first_name(self) -> str:
        """Имя клиента."""
        return self.__first_name

    @first_name.setter
    def first_name(self, value: str) -> None:
        self.__first_name = self.validate_first_name(value)

    @property
    def patronymic(self) -> Optional[str]:
        """Отчество клиента; None, если оно отсутствует."""
        return self.__patronymic

    @patronymic.setter
    def patronymic(self, value: Optional[str]) -> None:
        self.__patronymic = self.validate_patronymic(value)

    @property
    def address(self) -> str:
        """Адрес клиента."""
        return self.__address

    @address.setter
    def address(self, value: str) -> None:
        self.__address = self.validate_address(value)

    @property
    def phone(self) -> str:
        """Контактный телефон клиента."""
        return self.__phone

    @phone.setter
    def phone(self, value: str) -> None:
        self.__phone = self.validate_phone(value)
