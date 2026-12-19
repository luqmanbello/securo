"""Beat and the worker give up on a Redis that stopped answering."""
from app.worker import celery_app


def test_broker_sockets_have_timeouts():
    options = celery_app.connection_for_write().transport_options

    assert options["socket_timeout"] > 0
    assert options["socket_connect_timeout"] > 0
