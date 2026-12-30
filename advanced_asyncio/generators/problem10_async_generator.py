import asyncio

async def produce_orders():
    for i in range(1,6):
        yield i

async def process_orders(order_id):
    await asyncio.sleep(2)
    print(f"Order {order_id} processed successfully")

async def main():
    tasks = []
    async for order_id in produce_orders():
        task = asyncio.create_task(process_orders(order_id))
        tasks.append(task)

    await asyncio.gather(*tasks)
    print("All orders processed.")
asyncio.run(main())
    