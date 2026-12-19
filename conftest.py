import pytest

from helpers import CourierApi, OrderApi, generate_courier_payload


@pytest.fixture
def courier_payload():
    """Данные для нового курьера. После теста курьер удаляется, если был создан."""
    payload = generate_courier_payload()
    yield payload
    CourierApi.delete_by_credentials(payload['login'], payload['password'])


@pytest.fixture
def registered_courier(courier_payload):
    """Зарегистрированный курьер: данные для входа и его id."""
    CourierApi.create(courier_payload)
    courier_id = CourierApi.get_id(courier_payload['login'], courier_payload['password'])
    return {**courier_payload, 'id': courier_id}


@pytest.fixture
def created_order():
    """Созданный заказ: трек и id. После теста заказ отменяется."""
    track = OrderApi.create(['BLACK']).json()['track']
    order_id = OrderApi.get_by_track(track).json()['order']['id']
    yield {'track': track, 'id': order_id}
    OrderApi.cancel(track)
