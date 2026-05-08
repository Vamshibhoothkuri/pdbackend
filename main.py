from fastapi import FastAPI
from routes.admin import router as admin_router
from routes.upload import router as upload_router
from routes.designs import router as design_router
from routes.categories import router as category_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(
    admin_router,
    prefix="/admin",
    tags=["Admin"]
)

app.include_router(
    upload_router,
    prefix="/upload",
    tags=["Upload"]
)

app.include_router(
    design_router,
    prefix="/designs",
    tags=["Designs"]
)

app.include_router(
    category_router,
    prefix="/categories",
    tags=["Categories"]
)
@app.get("/")
async def home():
    return {"message": "Backend Running"}