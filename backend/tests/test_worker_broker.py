"""Beat and the worker give up on a Redis that stopped answering."""
from kombu.transport.redis import Transport

from app.worker import celery_app


def test_broker_sockets_time_out_but_not_during_an_idle_poll():
    options = celery_app.connection_for_write().transport_options

    assert options["socket_timeout"] > Transport.brpop_timeout
    assert options["socket_connect_timeout"] > 0
