import httpx


def greeting(client: httpx.Client, customer_id: str) -> str:
    response = client.get(f"/customers/{customer_id}")
    response.raise_for_status()
    return f"Hello, {response.json()['display_name']}!"


def is_known(client: httpx.Client, customer_id: str) -> bool:
    response = client.get(f"/customers/{customer_id}")
    return response.status_code == 200 and response.json()["id"] == customer_id
