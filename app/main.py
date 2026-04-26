from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

# Import routers from modules
from app.modules.auth.router import router as auth_router
from app.modules.users.router import router as users_router
from app.modules.loans.router import router as loans_router
from app.modules.income.router import router as income_router
from app.modules.expenses.router import router as expenses_router
from app.modules.dashboard.router import router as dashboard_router
from app.modules.analytics.router import router as analytics_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])
app.include_router(users_router, prefix=f"{settings.API_V1_STR}/users", tags=["users"])
app.include_router(loans_router, prefix=f"{settings.API_V1_STR}/loans", tags=["loans"])
app.include_router(income_router, prefix=f"{settings.API_V1_STR}/income", tags=["income"])
app.include_router(expenses_router, prefix=f"{settings.API_V1_STR}/expenses", tags=["expenses"])
app.include_router(dashboard_router, prefix=f"{settings.API_V1_STR}/dashboard", tags=["dashboard"])
app.include_router(analytics_router, prefix=f"{settings.API_V1_STR}/analytics", tags=["analytics"])

@app.get("/")
def root():
    return {"message": "Welcome to FinanceIQ API"}
