import asyncio

semaphore = asyncio.Semaphore(2)

async def fetch_data(number):

    async with semaphore:

        print(f"Task {number} started")

        await asyncio.sleep(2)

        print(f"Task {number} completed")


async def main():

    await asyncio.gather(
        *(fetch_data(i) for i in range(1, 8))
    )

asyncio.run(main())