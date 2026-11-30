import asyncio
import math
import time

BROJ_ZAHTJEVA = 8
TRAJANJE_OBRADE = 1  

aktivni = 0       
najvise = 0       

async def obradi_zahtjev(broj_zahtjeva, semafor):
    global aktivni, najvise
    async with semafor:                      
        aktivni += 1
        najvise = max(najvise, aktivni)
        print(f"Zahtjev {broj_zahtjeva} u obradi (aktivnih: {aktivni})")
        await asyncio.sleep(TRAJANJE_OBRADE)
        aktivni -= 1
        print(f"Zahtjev {broj_zahtjeva} gotov")
    return broj_zahtjeva

async def main():
    global aktivni, najvise
    for ogranicenje in (3, 4):
        aktivni = 0
        najvise = 0
        semafor = asyncio.Semaphore(ogranicenje)

        print(f"\n--- Ogranicenje: {ogranicenje} ---")
        pocetak = time.perf_counter()
        await asyncio.gather(
            *(obradi_zahtjev(i, semafor) for i in range(1, BROJ_ZAHTJEVA + 1))
        )
        trajanje = time.perf_counter() - pocetak

        procjena = math.ceil(BROJ_ZAHTJEVA / ogranicenje) * TRAJANJE_OBRADE
        print(f"Najvise aktivnih istodobno: {najvise}")
        print(f"Ukupno trajanje: {trajanje:.2f} s (procjena: {procjena} s)")

asyncio.run(main())


"""
Ogranicenje 3: najvise 3 aktivna zahtjeva, a trajanje je oko 3 s
Ogranicenje 4: najvise 4 aktivna zahtjeva, a trajanje je oko 2 s

Zahtjevi se obraduju u skupinama velicine ogranicenja 
svaka skupina traje koliko jedna obrada, pa je to ukupno trajanje 
jednako broju skupina puta trajanje obrade 
"""
