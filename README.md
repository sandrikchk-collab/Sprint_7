# Sprint_7 — автотесты API «Яндекс Самокат»

Тестируется API учебного сервиса: https://qa-scooter.praktikum-services.ru/docs/

## Структура

- `data.py` — URL ручек, тексты ошибок, тестовые данные заказа
- `helpers.py` — генерация данных и методы для запросов к API (с шагами Allure)
- `conftest.py` — фикстуры: курьер и заказ создаются перед тестом и удаляются/отменяются после
- `tests/` — тесты, по классу на каждую ручку:
  - `test_create_courier.py` — создание курьера
  - `test_login_courier.py` — логин курьера
  - `test_create_order.py` — создание заказа (параметризация по цвету)
  - `test_orders_list.py` — список заказов
  - `test_delete_courier.py` — удаление курьера (доп. задание)
  - `test_accept_order.py` — принять заказ (доп. задание)
  - `test_get_order_by_track.py` — получить заказ по номеру (доп. задание)

## Расхождения с документацией

- `DELETE /api/v1/courier/` без id: по документации 400, фактически 404 `Not Found.`
- `PUT /api/v1/orders/accept/` без id заказа: по документации 400, фактически 404 `Not Found.`

Тесты проверяют фактическое поведение сервера.

Учебный стенд иногда отвечает с таймаутами, поэтому упавший тест перезапускается до 2 раз (pytest-rerunfailures, настройка в pytest.ini).

## Запуск

```
pip install -r requirements.txt
pytest tests --alluredir=allure_results
allure serve allure_results
```
