"""Тесты модели Client и валидации полей (пункты 3–4 ЛР1)."""

import unittest

from pis_tourism.domain import Client


class TestClient(unittest.TestCase):
    def setUp(self) -> None:
        self.client = Client(
            client_id=14,
            surname="Мазур",
            first_name="Владимир",
            patronymic="Александрович",
            address="Москва, ул. Примерная, д. 1",
            phone="+7 (999) 000-00-00",
        )

    def test_constructor_initializes_validated_fields(self) -> None:
        self.assertEqual(self.client.id, 14)
        self.assertEqual(self.client.surname, "Мазур")
        self.assertEqual(self.client.first_name, "Владимир")
        self.assertEqual(self.client.patronymic, "Александрович")
        self.assertEqual(self.client.address, "Москва, ул. Примерная, д. 1")
        self.assertEqual(self.client.phone, "+79990000000")

    def test_patronymic_is_optional(self) -> None:
        client = Client(
            client_id=20,
            surname="Петров",
            first_name="Пётр",
            address="Казань, ул. Центральная, д. 5",
            phone="89990000000",
        )
        self.assertIsNone(client.patronymic)
        self.assertEqual(client.phone, "+79990000000")

    def test_static_validators_are_available(self) -> None:
        self.assertEqual(Client.validate_id(3), 3)
        self.assertEqual(Client.validate_surname(" Иванов "), "Иванов")
        self.assertEqual(Client.validate_first_name("Анна"), "Анна")
        self.assertIsNone(Client.validate_patronymic(None))
        self.assertEqual(Client.validate_address(" Москва "), "Москва")
        self.assertEqual(Client.validate_phone("8 (999) 123-45-67"), "+79991234567")

    def test_constructor_rejects_invalid_values(self) -> None:
        valid = {
            "client_id": 14,
            "surname": "Мазур",
            "first_name": "Владимир",
            "patronymic": "Александрович",
            "address": "Москва, ул. Примерная, д. 1",
            "phone": "+79990000000",
        }
        invalid_cases = [
            ("client_id", 0, ValueError),
            ("client_id", True, TypeError),
            ("surname", "   ", ValueError),
            ("surname", "Иванов2", ValueError),
            ("first_name", "", ValueError),
            ("first_name", 123, TypeError),
            ("patronymic", " ", ValueError),
            ("patronymic", 123, TypeError),
            ("address", "", ValueError),
            ("address", None, TypeError),
            ("phone", "не телефон", ValueError),
            ("phone", 79990000000, TypeError),
        ]
        for field, value, error in invalid_cases:
            with self.subTest(field=field, value=value):
                arguments = valid.copy()
                arguments[field] = value
                with self.assertRaises(error):
                    Client(**arguments)

    def test_setters_reject_invalid_values_without_changing_state(self) -> None:
        invalid_updates = [
            ("id", 0, ValueError),
            ("surname", "", ValueError),
            ("first_name", "Иван3", ValueError),
            ("patronymic", "", ValueError),
            ("address", "   ", ValueError),
            ("phone", "abc", ValueError),
        ]
        original = {
            "id": self.client.id,
            "surname": self.client.surname,
            "first_name": self.client.first_name,
            "patronymic": self.client.patronymic,
            "address": self.client.address,
            "phone": self.client.phone,
        }
        for field, value, error in invalid_updates:
            with self.subTest(field=field):
                with self.assertRaises(error):
                    setattr(self.client, field, value)
                self.assertEqual(getattr(self.client, field), original[field])

    def test_setters_accept_valid_values(self) -> None:
        self.client.id = 15
        self.client.surname = " Иванов "
        self.client.first_name = "Иван"
        self.client.patronymic = None
        self.client.address = " Санкт-Петербург, Невский проспект, д. 10 "
        self.client.phone = "8-888-000-00-00"

        self.assertEqual(self.client.id, 15)
        self.assertEqual(self.client.surname, "Иванов")
        self.assertEqual(self.client.first_name, "Иван")
        self.assertIsNone(self.client.patronymic)
        self.assertEqual(self.client.address, "Санкт-Петербург, Невский проспект, д. 10")
        self.assertEqual(self.client.phone, "+78880000000")


if __name__ == "__main__":
    unittest.main()
