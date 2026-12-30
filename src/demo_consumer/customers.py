import httpx


def _customer_name(data: dict) -> str:
    if "display_name" in data:
        return data["display_name"]
    return data["full_name"]


def greeting(client: httpx.Client, customer_id: str) -> str:
    response = client.get(f"/customers/{customer_id}")
    response.raise_for_status()
    return f"Hello, {_customer_name(response.json())}!"


def is_known(client: httpx.Client, customer_id: str) -> bool:
    response = client.get(f"/customers/{customer_id}")
    return response.status_code == 200 and response.json()["id"] == customer_id
