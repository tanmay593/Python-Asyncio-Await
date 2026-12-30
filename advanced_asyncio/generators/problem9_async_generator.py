import asyncio

async def produce_numbers():
    for i in range(1,6):
        yield i


async def process_numbers(number):
    await asyncio.sleep(2)
    print("processed number:", number)



async def main():
    tasks = []
    async for number in produce_numbers():
        task = asyncio.create_task(process_numbers(number))
        tasks.append(task)

    await asyncio.gather(task)

asyncio.run(main())
