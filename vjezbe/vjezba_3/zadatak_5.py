import asyncio
import time

TIMEOUT = 0.3        
MAX_POKUSAJA = 3
POCETNA_ODGODA = 0.5   


TRAJANJA = [0.8, 0.6, 0.1]

async def dohvati_brzinu(pokusaj):
    await asyncio.sleep(TRAJANJA[pokusaj - 1])
    return 54

async def dohvati_s_ponavljanjem():
    odgoda = POCETNA_ODGODA
    for pokusaj in range(1, MAX_POKUSAJA + 1):
        print(f"Saljem {pokusaj}. zahtjev kameri...")
        try:
            brzina = await asyncio.wait_for(dohvati_brzinu(pokusaj), timeout=TIMEOUT)
            print(f"Kamera se javila iz {pokusaj}. pokusaja, brzina je {brzina} km/h")
            return brzina
        except asyncio.TimeoutError:
            print(f"Kamera se nije javila na vrijeme ({pokusaj}. pokusaj)")
            if pokusaj < MAX_POKUSAJA:
                print(f"Pricekat cu {odgoda} s pa probam opet\n")
                await asyncio.sleep(odgoda)
                odgoda *= 2
    print("Odustajem, kamera se nije javila ni nakon 3 pokusaja")
    return None

async def main():
    global TRAJANJA

    print("=== Prvi slucaj: kamera se javi iz treceg puta ===\n")
    TRAJANJA = [0.8, 0.6, 0.1]
    pocetak = time.perf_counter()
    await dohvati_s_ponavljanjem()
    print(f"Sve skupa je trajalo {time.perf_counter() - pocetak:.2f} s\n")

    print("=== Drugi slucaj: kamera se uopce ne javi ===\n")
    TRAJANJA = [0.8, 0.6, 0.8]
    pocetak = time.perf_counter()
    await dohvati_s_ponavljanjem()
    print(f"Sve skupa je trajalo {time.perf_counter() - pocetak:.2f} s")

asyncio.run(main())


"""
Prva dva pokusaja istekla su nakon 0.3s, a treci je uspio i vratio 54km/h.

Sva tri pokusaja su istekla, a nakon treceg isteka je klijent je odmah javio neuspjeh i to bez dodatnog cekanja.

Poslata su 3 zahtjeva, a
izmedu pokusaja je cekao 2 puta, i to 0.5s prije drugoga i 1.0s prije trecega
"""