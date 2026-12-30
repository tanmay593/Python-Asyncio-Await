import asyncio

class AsyncCountdown():
    def __aiter__(self):
        self.number = 5
        return self

    async def __anext__(self):
        if self.number <= 0:
           raise StopAsyncIteration()

        await asyncio.sleep(1)

        current = self.number
        self.number -= 1
        return current

async def main():
    countdown = AsyncCountdown()
    async for number in countdown:
        print(number)

    print("countdown complete")

asyncio.run(main())