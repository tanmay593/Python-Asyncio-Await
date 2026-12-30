import asyncio

async def task_a():
    print("A1")
    await asyncio.sleep(2)
    print("A2")

async def task_b():
    print("B1")
    await asyncio.sleep(1)
    print("B2")

async def main():
    t1 = asyncio.create_task(task_a())
    t2 = asyncio.create_task(task_b())

    await asyncio.gather(
        t1,
        t2
    )

asyncio.run(main())