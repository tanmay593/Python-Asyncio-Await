import asyncio
import time

def generate_report():
    print("Generating sales report")
    time.sleep(3)
    return "sales report generated successfuly"

async def check_inventory():
    print("Checking inventory...")
    await asyncio.sleep(1)
    print("Inventory check completed.")

async def main():
    start = time.time()
    report = await asyncio.gather(
        asyncio.to_thread(generate_report),
        check_inventory()
    )
    end = time.time()

    print(report)
    print(f"Time taken: {end - start:.2f} seconds")

asyncio.run(main())