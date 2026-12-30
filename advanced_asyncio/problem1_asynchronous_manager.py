import asyncio
import time

class ConnectionManager():
    async def __aenter__(self):

        print("Entering the connection.")
        await asyncio.sleep(2)
        print("Connection established.")
        return self

    async def send_data(self, data):
        print(f"{data} is being sent...")
        await asyncio.sleep(1)
        print("Data sent successfully.")
        return 

    async def __aexit__(self, exc_type, exc, tb):
        print("closing connection...")
        await asyncio.sleep(2)
        print("connection closed.")

async def main():
    async with ConnectionManager() as connection:
        start = time.time()
        asyncio.gather(
            connection.send_data("data1"),
            connection.send_data("data2")
        )
        end = time.time()

    print("all data sent")
    print("time taken = ", end - start)

asyncio.run(main())