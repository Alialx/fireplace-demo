import httpx

from demo_consumer.customers import greeting, is_known


def client() -> httpx.Client:
    def respond(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/customers/c1"
        return httpx.Response(200, json={"id": "c1", "display_name": "Sam Example"})

    transport = httpx.MockTransport(respond)
    return httpx.Client(transport=transport, base_url="https://api.example.com")


def test_greeting_uses_the_customer_name() -> None:
    assert greeting(client(), "c1") == "Hello, Sam Example!"


def test_known_customer() -> None:
    assert is_known(client(), "c1")
