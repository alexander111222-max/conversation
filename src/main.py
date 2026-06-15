import logging
import uvicorn
from fastapi import FastAPI

from src.api.auth import router as auth_router
from src.api.rooms import router as rooms_router
from src.api.bookings import router as bookings_router
from src.api.slots import router as slots_router


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

app = FastAPI()

app.include_router(auth_router)
app.include_router(rooms_router)
app.include_router(bookings_router)
app.include_router(slots_router)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)