import asyncio

async def main():
    queue = asyncio.Queue()

    await asyncio.gather(
        producer(queue),
        worker("alex", queue),
        worker("Chloe", queue)
    )

    print('All orders processed.')

async def producer(queue):
    for i in range(1, 6):
        print(f"Preparing order: {i}")

        await queue.put(i)

    await queue.put(None)
    await queue.put(None)

async def worker(name, queue):
    while True:
        item = await queue.get()

        if item is None:
            queue.task_done()
            break

        print(f"{name} processing item: {item}")

        await asyncio.sleep(2)

        print(f"{name} comlpeted item : {item}")
        queue.task_done()

asyncio.run(main())