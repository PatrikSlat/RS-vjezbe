import asyncio
import time


async def dohvati_korisnike():
    await asyncio.sleep(3)
    return [
        {"ime": "Patrik", "godine": 23},
        {"ime": "Vladimir", "godine": 80},
        {"ime": "Donald", "godine": 70},
    ]


async def dohvati_proizvode():
    await asyncio.sleep(5)
    return [
        {"naziv": "RTX5070", "cijena": 999.99},
        {"naziv": "Orbit", "cijena": 2.99},
        {"naziv": "Akumulator", "cijena": 149.50},
    ]


async def main():
    korisnici, proizvodi = await asyncio.gather(
        dohvati_korisnike(), dohvati_proizvode()
    )
    print("Korisnici:", korisnici)
    print("Proizvodi:", proizvodi)


t1 = time.perf_counter()
asyncio.run(main())
t2 = time.perf_counter()
print(f"Vrijeme izvođenja: {t2 - t1:.2f} s")