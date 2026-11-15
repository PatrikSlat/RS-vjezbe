import asyncio

async def secure_data(podaci):
    await asyncio.sleep(3)  
    return {
        'prezime': podaci['prezime'],
        'broj_kartice': hash(str(podaci['broj_kartice'])),
        'CVV': hash(str(podaci['CVV'])),
    }


async def main():
    osjetljivi_podaci = [
        {'prezime': 'Horvat', 'broj_kartice': '4539 1488 0343 6467', 'CVV': '123'},
        {'prezime': 'Kovač', 'broj_kartice': '5500 0000 0000 0004', 'CVV': '456'},
        {'prezime': 'Babić', 'broj_kartice': '3400 0000 0000 009', 'CVV': '789'},
    ]
    zadaci = [asyncio.create_task(secure_data(p)) for p in osjetljivi_podaci]
    rezultati = await asyncio.gather(*zadaci)  
    for rezultat in rezultati:
        print(rezultat)

asyncio.run(main())