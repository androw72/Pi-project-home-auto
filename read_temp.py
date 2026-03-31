import asyncio
from tapo import ApiClient
from config import TAPO_USERNAME, TAPO_PASSWORD, H200_IP

async def main():
    client = ApiClient(TAPO_USERNAME, TAPO_PASSWORD)
    hub = await client.h200(H200_IP)

    result = await hub.get_child_device_list()
    for device in result:
        print(f"Enhet: {device.nickname}")
        print(f"Temperatur: {device.current_temperature}°C")
        print(f"Luftfuktighet: {device.current_humidity}%")
        print("---")

asyncio.run(main())
