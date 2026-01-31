from fastapi import FastAPI, Depends
from fastapi.security import OAuth2PasswordBearer

from app.database import engine, Base
from app.routes import auth, users

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

app = FastAPI(
    title="HireHub API",
    description="Job Portal Backend with Authentication and PostgreSQL",
    version="1.0.0"
)


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    print("✅ Tables Created + DB Connected")


# Register routers
app.include_router(auth.router)
app.include_router(users.router)


@app.get("/")
def home():
    return {"message": "HireHub API Running"}
