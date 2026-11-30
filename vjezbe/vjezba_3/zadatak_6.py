import asyncio
import aiohttp

URL = "https://catfact.ninja/fact"
SIMULACIJA = True      # True = simulacija, False = pravi API
MAX_POKUSAJA = 3
TIMEOUT = 2            # najdulje trajanje jednog pokusaja (s)
ODGODE = [0.5, 1]      # cekanje prije 2. i 3. pokusaja (s)

sim_pokusaji = {}      # samo za simulaciju: koliko je puta koji zahtjev pokusan

async def dohvati_cinjenicu(klijent, broj_zahtjeva):
    if SIMULACIJA:
        sim_pokusaji[broj_zahtjeva] = sim_pokusaji.get(broj_zahtjeva, 0) + 1
        pokusaj = sim_pokusaji[broj_zahtjeva]
        if broj_zahtjeva == 2 and pokusaj == 1:
            await asyncio.sleep(3)         
        await asyncio.sleep(0.2)
        if broj_zahtjeva == 5:
            raise aiohttp.ClientResponseError(
                request_info=None, history=(), status=503, message="Service Unavailable"
            )
        return f"Ovo je simulirana cinjenica broj {broj_zahtjeva}", 40

    async with klijent.get(URL) as odgovor:
        odgovor.raise_for_status()
        podaci = await odgovor.json()
    return podaci["fact"], podaci["length"]

async def dohvati_s_ponavljanjem(klijent, broj_zahtjeva, semafor):
    for pokusaj in range(1, MAX_POKUSAJA + 1):
        async with semafor:                    
            print(f"Zahtjev {broj_zahtjeva} krece, {pokusaj}. pokusaj")
            try:
                cinjenica, duljina = await asyncio.wait_for(
                    dohvati_cinjenicu(klijent, broj_zahtjeva), timeout=TIMEOUT
                )
                return broj_zahtjeva, pokusaj, cinjenica, None
            except asyncio.TimeoutError:
                razlog = "nije stigao odgovor na vrijeme"
            except aiohttp.ClientResponseError as e:
                if e.status != 503:
                    return broj_zahtjeva, pokusaj, None, f"server je vratio gresku {e.status}"
                razlog = "server je zauzet (503)"
            except aiohttp.ClientError:
                return broj_zahtjeva, pokusaj, None, "problem s vezom"

        if pokusaj < MAX_POKUSAJA:
            odgoda = ODGODE[pokusaj - 1]
            print(f"Zahtjev {broj_zahtjeva}: {razlog}, probam opet za {odgoda} s")
            await asyncio.sleep(odgoda)

    return broj_zahtjeva, MAX_POKUSAJA, None, f"{razlog}, odustajem nakon {MAX_POKUSAJA} pokusaja"

async def main():
    semafor = asyncio.Semaphore(3)
    async with aiohttp.ClientSession() as klijent:
        rezultati = await asyncio.gather(
            *(dohvati_s_ponavljanjem(klijent, i, semafor) for i in range(1, 9))
        )

    print("\n=== Rezultati ===")
    dohvaceno = 0
    neuspjesno = 0
    ukupno_pokusaja = 0
    for broj, pokusaji, cinjenica, razlog in rezultati:
        ukupno_pokusaja += pokusaji
        if razlog is None:
            dohvaceno += 1
            print(f"Zahtjev {broj} (pokusaja: {pokusaji}): {cinjenica}")
        else:
            neuspjesno += 1
            print(f"Zahtjev {broj} (pokusaja: {pokusaji}): nije uspio, {razlog}")

    print(f"\nDohvatio sam {dohvaceno} cinjenica")
    print(f"Nije uspjelo: {neuspjesno}")
    print(f"Ukupno pokusaja: {ukupno_pokusaja}")

asyncio.run(main())