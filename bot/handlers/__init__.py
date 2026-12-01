from .start import router as start_router
from .quiz import router as quiz_router
from .careers import router as careers_router
from .tips import router as tips_router
from .profile import router as profile_router
from .fallback import router as fallback_router

__all__ = [
    "start_router",
    "quiz_router",
    "careers_router",
    "tips_router",
    "profile_router",
    "fallback_router",
]
