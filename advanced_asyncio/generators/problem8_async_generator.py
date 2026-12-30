import asyncio

async def process_sales():
    sales = [100, 250, 80, 400, 150, 500, 60]

    for i in sales:
        if i > 150:
            await asyncio.sleep(1)
            yield i*0.90

async def main():
    total = 0
    count = 0
    async for x in process_sales():
        print("Discounted Sale: ", x)
        total += x
        count += 1
    print("Total Sales: ", total)
    print("Total no. of sales: ", count)
    print("Average sale: ", total/count)

asyncio.run(main())