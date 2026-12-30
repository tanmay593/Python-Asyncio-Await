import asyncio


async def main():
    queue = asyncio.Queue()

    await asyncio.gather(
        producer(queue),
        consumer("consumer1", queue),
        consumer("consumer2", queue)
    )

    print("All tasks completed")

async def producer(queue):
    for i in range(1, 6):
        print("producing item: ", i)

    await queue.put(i)

    await asyncio.sleep(2)

    await queue.put(None)
    await queue.put(None)



async def consumer(name, queue):
    while True:
        item = await queue.get()

        if item is None:
            queue.task_done()
            break

        print(f"{name} processing item {item}")

        await asyncio.sleep(2)

        print(f"{name} completed item {item}")

        queue.task_done()


asyncio.run(main())