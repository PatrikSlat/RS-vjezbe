import asyncio
 
async def dohvati_podatke():
    podaci = [i for i in range(1, 11)]
    await asyncio.sleep(3)  
    print("Podaci dohvaceni")
    return podaci
 
 
async def main():
    podaci = await dohvati_podatke()
    print(podaci)
 
asyncio.run(main())