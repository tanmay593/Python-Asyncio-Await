# import asyncio

# async def worker(condition, inventory):

#     async with condition:

#         print("Worker waiting for stock...")

#         await condition.wait_for(
#             lambda: inventory["stock"] >= 5
#         )

#         print("Stock available! Processing order.")

#         inventory["stock"] -= 5


# async def supplier(condition, inventory):

#     await asyncio.sleep(3)

#     async with condition:

#         inventory["stock"] += 10

#         print("Supplier added 10 products.")

#         condition.notify_all()


# async def main():

#     condition = asyncio.Condition()

#     inventory = {"stock": 0}

#     await asyncio.gather(
#         worker(condition, inventory),
#         supplier(condition, inventory)
#     )

#     print("Remaining stock:", inventory["stock"])


# asyncio.run(main())


import asyncio


async def worker(name, condition, inventory):
    async with condition:
        print(f"{name} waiting for stock...")

        await condition.wait_for(
            lambda : inventory['stock'] >= 5
        )

        inventory['stock'] -= 5

        print(f"{name} processed an order.")
        print("Remaining Stock: ", inventory['stock'])

async def supplier(condition, inventory):
    await asyncio.sleep(3)
    async with condition:
        inventory['stock'] += 10
        print("supplier added 10 products.")
        condition.notify_all()


async def main():

    condition = asyncio.Condition()
    inventory = {'stock' : 0}

    await asyncio.gather(
        worker("Worker 1", condition, inventory),
        worker("Worker 2", condition, inventory),
        supplier(condition, inventory)
    )

    print('Final inventory: ', inventory['stock'])

asyncio.run(main())