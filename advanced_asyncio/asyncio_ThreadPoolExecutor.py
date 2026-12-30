from concurrent.futures import ThreadPoolExecutor    #thread pool is imported through 'concurrent' module
import time
import asyncio

def process_file(file_id):
    print(f"Processing file...{file_id} ")
    time.sleep(3)
    return f"File {file_id} processed successfully."


async def main():
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor(max_workers=2) as executor:
        start = time.perf_counter()
        results = await asyncio.gather(
            loop.run_in_executor(executor, process_file, 1),
            loop.run_in_executor(executor, process_file, 2),
            loop.run_in_executor(executor, process_file, 3),
            loop.run_in_executor(executor, process_file, 4),
            loop.run_in_executor(executor, process_file, 5)
        )
        end = time.perf_counter()

    for result in results:
        print(result)


    print("All files successfully processed.")
    print(f"Time taken: {end - start:.2f} seconds")


asyncio.run(main())
