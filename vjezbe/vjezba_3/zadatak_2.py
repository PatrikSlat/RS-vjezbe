import asyncio
import aiohttp

URL = "https://catfact.ninja/fact"

async def dohvati_cinjenicu(klijent, broj_zahtjeva):
    async with klijent.get(URL) as odgovor:
        odgovor.raise_for_status()
        podaci = await odgovor.json()          
    print(f"Dohvacam fact: {broj_zahtjeva}")
    return broj_zahtjeva, podaci["fact"], podaci["length"]

async def main():
    async with aiohttp.ClientSession() as klijent:
        rezultati = await asyncio.gather(
            *(dohvati_cinjenicu(klijent, i) for i in range(1, 6))
        )

    broj, tekst, duljina = max(rezultati, key=lambda r: r[2])
    print("\nNajdulja činjenica:")
    print(tekst)
    print(f"Duljina: {duljina}")
    print(f"Odabran je zahtjev: {broj}")

asyncio.run(main())