import asyncio, time


async def fetch_data(param):
    print(f"Nešto radim s {param}...")
    await asyncio.sleep(param)
    print(f'Dovršio sam s {param}.')
    return f"Rezultat za {param}"


async def main():
    task1 = asyncio.create_task(fetch_data(1))  # schedule
    task2 = asyncio.create_task(fetch_data(2))  # schedule
    result1 = await task1
    print("Fetch 1 uspješno završen.")

    # na taj način održavamo funkciju main() na životu 1 sekundu dulje i time dajemo tasku2 dovoljno vremena da se izvede.
    await asyncio.sleep(1)

    return [result1]


t1 = time.perf_counter()
results = asyncio.run(main())  # pokretanje event loop-a
t2 = time.perf_counter()
print(results)
print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")