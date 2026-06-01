from fastapi import APIRouter


router = APIRouter(prefix="/counter-bets", tags=["counter-bets"])

# TODO: Place a counter-bet.
# TODO: Retrieve available base bets for counter-bets.
# TODO: Retrieve open counter-bets.
# TODO: Retrieve completed counter-bets.