import asyncio

async def dohvati_brzinu(kamera_id):
    if kamera_id == 1:
        await asyncio.sleep(0.2)
        return 48
    elif kamera_id == 2:
        await asyncio.sleep(2)
        return 65
    elif kamera_id == 3:
        await asyncio.sleep(0.1)
        raise ConnectionError("veza prekinuta")
    elif kamera_id == 4:
        await asyncio.sleep(0.4)
        return 52

async def obradi_ocitanje(kamera_id):
    try:
        brzina = await asyncio.wait_for(dohvati_brzinu(kamera_id), timeout=1)
        return kamera_id, brzina, None
    except asyncio.TimeoutError:
        return kamera_id, None, "istek vremena"
    except ConnectionError:
        return kamera_id, None, "greska veze"

async def main():
    rezultati = await asyncio.gather(
        obradi_ocitanje(1),
        obradi_ocitanje(2),
        obradi_ocitanje(3),
        obradi_ocitanje(4),
    )

    uspjesne_brzine = []
    for kamera_id, brzina, razlog in rezultati:
        if razlog is None:
            print(f"Kamera {kamera_id}: {brzina} km/h")
            uspjesne_brzine.append(brzina)
        else:
            print(f"Kamera {kamera_id}: neuspjeh ({razlog})")

    if len(uspjesne_brzine) > 0:
        prosjek = sum(uspjesne_brzine) / len(uspjesne_brzine)
        print(f"Prosjecna brzina: {prosjek} km/h")
    else:
        print("Nema uspjesnih ocitanja.")

asyncio.run(main())

"""

Ispis ukoliko dodje do kasnjenja svih kameri
Kamera 1: neuspjeh (istek vremena)
Kamera 2: neuspjeh (istek vremena)
Kamera 3: neuspjeh (istek vremena)
Kamera 4: neuspjeh (istek vremena)
Nema uspjesnih ocitanja.

Prosjecna brzina = (48 + 52) / 2 = 50 km/h

"""