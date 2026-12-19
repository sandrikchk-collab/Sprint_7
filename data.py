class Urls:
    BASE_URL = 'https://qa-scooter.praktikum-services.ru'
    COURIER = f'{BASE_URL}/api/v1/courier'
    COURIER_LOGIN = f'{BASE_URL}/api/v1/courier/login'
    ORDERS = f'{BASE_URL}/api/v1/orders'
    ORDER_ACCEPT = f'{BASE_URL}/api/v1/orders/accept'
    ORDER_TRACK = f'{BASE_URL}/api/v1/orders/track'
    ORDER_CANCEL = f'{BASE_URL}/api/v1/orders/cancel'


class Messages:
    CREATE_COURIER_NOT_ENOUGH_DATA = 'Недостаточно данных для создания учетной записи'
    CREATE_COURIER_LOGIN_EXISTS = 'Этот логин уже используется'
    LOGIN_NOT_ENOUGH_DATA = 'Недостаточно данных для входа'
    LOGIN_ACCOUNT_NOT_FOUND = 'Учетная запись не найдена'
    DELETE_COURIER_NOT_FOUND = 'Курьера с таким id нет'
    SEARCH_NOT_ENOUGH_DATA = 'Недостаточно данных для поиска'
    ACCEPT_COURIER_NOT_FOUND = 'Курьера с таким id не существует'
    ACCEPT_ORDER_NOT_FOUND = 'Заказа с таким id не существует'
    ORDER_NOT_FOUND = 'Заказ не найден'
    ROUTE_NOT_FOUND = 'Not Found.'


class OrderData:
    BASE_ORDER = {
        'firstName': 'Иван',
        'lastName': 'Петров',
        'address': 'Москва, ул. Ленина, 10',
        'metroStation': 4,
        'phone': '+79991234567',
        'rentTime': 5,
        'deliveryDate': '2026-12-30',
        'comment': 'Позвонить за час',
    }

    COLORS = [
        ['BLACK'],
        ['GREY'],
        ['BLACK', 'GREY'],
        [],
    ]


NON_EXISTENT_ID = 999999999
