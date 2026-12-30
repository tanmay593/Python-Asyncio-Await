import asyncio

async def task_a():
    await asyncio.sleep(2)
    print('task a complete')

async def task_b():
    await asyncio.sleep(4)
    print('task b complete')

async def task_c():
    await asyncio.sleep(6)
    print('task c complete')


async def main():
    t1 = asyncio.create_task(task_a(), name='task1')
    t2 = asyncio.create_task(task_b(), name='task2')
    t3 = asyncio.create_task(task_c(), name='task3')

    print("All tasks scheduled.")

    print(t1.done())

    await asyncio.gather(t1, t2, t3)

    print(t1.get_name())
    print(t2.get_name())
    print(t3.get_name())


asyncio.run(main())





