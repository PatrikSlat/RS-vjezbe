import asyncio
import time

async def posalji_zahtjev(kamera_id, trajanje):
    print(f"Simuliram odgovor Kamere ID-a: {kamera_id}")
    await asyncio.sleep(trajanje)          # simulacija čekanja odgovora
    print(f"Odgovor od kamere {kamera_id}: Aktivna sam !")
    return kamera_id

async def main():
    kamere = [(1, 3), (2, 1), (3, 2)]    

    print("Sekvencijalno izvođenje")
    pocetak = time.perf_counter()
    rezultati = []
    for kamera_id, trajanje in kamere:
        rezultati.append(await posalji_zahtjev(kamera_id, trajanje))
    print(f"Rezultati: {rezultati}")
    print(f"Trajanje: {time.perf_counter() - pocetak:.2f} s\n")

    print("Konkurentno izvođenje")
    pocetak = time.perf_counter()
    rezultati = await asyncio.gather(
        *(posalji_zahtjev(kamera_id, trajanje) for kamera_id, trajanje in kamere)
    )
    print(f"Rezultati: {rezultati}")
    print(f"Trajanje: {time.perf_counter() - pocetak:.2f} s")

asyncio.run(main())


"""
Predviđanje trajanja: 

Sekvencijalno uvijek čeka da se trenutni zahtjev završi prije nego se pokrene sljedeći to je i ujedno razlog zašto 
on traje dulje i to 6s (3+1+2), dok je kod konkurentnog izvođenja izvršenje odjednom tj. gather pokreće sve 3 korutine
odjednom i zato traje onoliko koliko i najdljulji u ovom slucaju 3s
"""