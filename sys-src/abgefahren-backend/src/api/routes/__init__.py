from fastapi import APIRouter

from .auth import router as auth_router
from .bets import router as bets_router
from .connections import router as connections_router
from .counter_bets import router as counter_bets_router
from .leaderboard import router as leaderboard_router
from .users import router as users_router


router = APIRouter(prefix="/api/v1.0")

router.include_router(auth_router)
router.include_router(users_router)
router.include_router(connections_router)
router.include_router(bets_router)
router.include_router(counter_bets_router)
router.include_router(leaderboard_router)

