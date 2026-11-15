Objasnite korak po korak kako se ponaša event loop (kako se raspoređuju, izvršavaju i dovršavaju korutine te koja su njihova stanja u različitim fazama izvođenja) na sljedećem primjeru:


import asyncio

async def timer(name, delay):
    for i in range(delay, 0, -1):
        print(f'{name}: {i} sekundi preostalo...')
        await asyncio.sleep(1)
    print(f'{name}: Vrijeme je isteklo!')

async def main():
    timers = [
        asyncio.create_task(timer('Timer 1', 3)),
        asyncio.create_task(timer('Timer 2', 5)),
        asyncio.create_task(timer('Timer 3', 7))
    ]

    await asyncio.gather(*timers)

asyncio.run(main())


Moj odgovor: 

1. Izvršava se import asyncio biblioteke
2. asyncio.run(main()) event loop se pokreće i počinje izvršenje naše async def main(): funkcije.
3. Započinje navijanje 3 timera iz liste timers = [asyncio.create_task...] 
4. Sljedeći linija/naredba koja se izvršava je await asyncio.gather(*timers) i ona nam govori da cekamo izvršenje svih timera iz liste timers = [] -> zato ne dolazi do izvršenja main()-a već počinje event loop
5. Zbog koraka 4 kreće izvršenje funkcije async def timer(name, delay):, u toj funkciji dolazi do izvodenja timera
6. Zato jer je Timer 1 prvi u listi on prvi kreće u event loop, kako bismo održali smisao programa da timer kuca 1 sekundu a da ne dode do cijelog ispisa timer-a u istoj sekundi nakon pokretanja programa koristimo await asyncio.sleep(1), na taj način dok timer 1 čeka 1 sekundu, timer 2 može krenuti s "otkucavanjem" i nakon što otkuca mora pričekati 1 sekundu i na taj način dozvoljavamo da i timer 3 uđe u event loop.
7. zbog await asyncio.sleep(1) timeri se bude i pale nakon 1 sekunde, te svaki ispisuje na kojoj je sekundi sve dok ne istekne, nakon toga dolazi ispis: Timer 1: Vrijeme je isteklo!
8. Nakon šta se svi timeri izvrše, završava i await asyncio.gather(*timers)
9. asyncio.run(main()) isto završava jer nema daljnih naredbi 


