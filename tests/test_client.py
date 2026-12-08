"""Тесты базовой модели Client (пункт 3 ЛР1)."""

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
            phone="+79990000000",
        )

    def test_constructor_initializes_all_fields(self) -> None:
        self.assertEqual(self.client.id, 14)
        self.assertEqual(self.client.surname, "Мазур")
        self.assertEqual(self.client.first_name, "Владимир")
        self.assertEqual(self.client.patronymic, "Александрович")
        self.assertEqual(self.client.address, "Москва, ул. Примерная, д. 1")
        self.assertEqual(self.client.phone, "+79990000000")

    def test_properties_allow_updating_all_fields(self) -> None:
        self.client.id = 15
        self.client.surname = "Иванов"
        self.client.first_name = "Иван"
        self.client.patronymic = None
        self.client.address = "Санкт-Петербург, Невский проспект, д. 10"
        self.client.phone = "+78880000000"

        self.assertEqual(self.client.id, 15)
        self.assertEqual(self.client.surname, "Иванов")
        self.assertEqual(self.client.first_name, "Иван")
        self.assertIsNone(self.client.patronymic)
        self.assertEqual(
            self.client.address,
            "Санкт-Петербург, Невский проспект, д. 10",
        )
        self.assertEqual(self.client.phone, "+78880000000")

    def test_patronymic_is_optional(self) -> None:
        client = Client(
            client_id=20,
            surname="Петров",
            first_name="Пётр",
            address="Казань, ул. Центральная, д. 5",
            phone="+77770000000",
        )
        self.assertIsNone(client.patronymic)


if __name__ == "__main__":
    unittest.main()
