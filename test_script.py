import random
import asyncio
from datetime import datetime
from httpx import AsyncClient

client = AsyncClient(

)

NAMES = [
    "Milana",
    "Arthur",
    "Kirill",
    "Matvei",
    "Egor",
    "Alexander",
    "Alexei",
    "Pavel"
]

async def main():
    endpoint_url = input("Эндпоинт: ")

    while True:
        payload = {
            "sender_name": random.choice(NAMES) ,
            "receiver_name": random.choice(NAMES) ,
            "money_amount": random.randint(100, 10000) ,
            "time": str(datetime.today())
        }

        response = await client.post(
            url=endpoint_url,
            json=payload
        )

        print(f"CODE: {response.status_code}")

        sleep_time = random.randint(5, 15)
        print(sleep_time)
        await asyncio.sleep(sleep_time)

asyncio.run(main())



