import httpx

from demo_consumer.customers import greeting


def welcome_email(client: httpx.Client, customer_id: str) -> str:
    return f"{greeting(client, customer_id)}\n\nThanks for joining us."


def goodbye_email() -> str:
    return "Sorry to see you go."
