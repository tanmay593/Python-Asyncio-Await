import asyncio

async def even_numbers(limit):
    for i in range(1, limit+1):
        if i % 2 == 0:
            await asyncio.sleep(1)
            yield i

async def main():
    async for numbers in even_numbers(10):
        print(numbers)

asyncio.run(main())