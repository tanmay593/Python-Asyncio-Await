import asyncio

async def countdown(start):

    for i in range(start, 0, -1):
        if i <= 0:
            raise StopAsyncIteration()

        await asyncio.sleep(1)
        yield i

async def main():
    async for number in countdown(5):
        print(number)


asyncio.run(main())
