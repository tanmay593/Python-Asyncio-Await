import asyncio

async def data_stream():
    for i in range(1,6):
        await asyncio.sleep(2)
        yield i


async def main():
    async for numbers in data_stream():
        print(numbers)

    print("Data stream completed")
        


asyncio.run(main())