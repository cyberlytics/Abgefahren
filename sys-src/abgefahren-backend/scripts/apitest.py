import asyncio
from services.vag.client import get_departures, get_stations

async def main():
    # 1. Station suchen
    result = await get_stations("Nürnberg Hbf")
    station = result["Haltestellen"][0]
    halt_id = str(station["VGNKennung"])
    print(f"Station: {station['Haltestellenname']} (ID: {halt_id})")

    # 2. Abfahrten holen
    departures = await get_departures(halt_id)
    for d in departures["Abfahrten"][:3]:
        print(f"  {d['Linienname']} => {d['Richtungstext']} um {d['AbfahrtszeitSoll']}")

asyncio.run(main())