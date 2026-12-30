# CPU intensive tasks such as heavy mathematical calculations cannot be performed using ThreadPoolExecutor because TPE creates a single resource and memory pool which is shared among all the defined threads that run the CONCURRENT TASKS.

#Processes have seperate memory spaces and GILs, hence seperate processes can execute the parallel across CPU cores.

#ex. checking for prime numbers, requires CPU computation as it is a mathematical problem.

from concurrent.futures import ProcessPoolExecutor
import asyncio

def count_primes(limit):
    count = 0

    for number in range(2, limit):
        is_prime = True

        for divisor in range(2, int(number ** 0.5) + 1):
            if number % divisor == 0:
                is_prime = False
                break

        if is_prime:
            count += 1

    return count



async def main():
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor(max_workers=2) as executor:
        results = await asyncio.gather(
            loop.run_in_executor(executor, count_primes, 100000),
            loop.run_in_executor(executor, count_primes, 200000),
            loop.run_in_executor(executor, count_primes, 300000)
        )
    for result in results:
        print(result)

        
if __name__ == "__main__":
    asyncio.run(main())
