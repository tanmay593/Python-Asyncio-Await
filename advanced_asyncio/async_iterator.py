import asyncio

class AsyncCounter:

    def __aiter__(self):                #returns async iterator
        self.number = 1
        return self

    async def __anext__(self):          #asynchronously retrieves the next item
        if self.number > 3:
            raise StopAsyncIteration

        await asyncio.sleep(1)

        current = self.number
        self.number += 1

        return current


async def main():

    counter = AsyncCounter()          #creating the instance of our class

    async for number in counter:      #async loop
        print(number)


asyncio.run(main())
