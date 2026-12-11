from fastapi.routing import APIRoute

from app.main import custom_generate_unique_id


def ping() -> str:
    return "pong"


def test_untagged_route_is_named_by_itself() -> None:
    untagged = APIRoute("/ping", ping)
    tagged = APIRoute("/items/ping", ping, tags=["items"])

    assert custom_generate_unique_id(untagged) == "ping"
    assert custom_generate_unique_id(tagged) == "items-ping"
