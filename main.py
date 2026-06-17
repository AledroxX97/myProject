
# Daniel Alejandro Henriquez Navas


from contextlib import contextmanager, asynccontextmanager
from fastapi import FastAPI
from config.database import Base, engine
from controllers.auth_controller import router as auth_router
from controllers.task_controller import router as task_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base. metadata.create_all(engine)
    yield




# Creamos una instancia de la aplicación FastAPI
app = FastAPI(
    title="My Project",
    version="0.1",
    lifespan=lifespan,
)

app.include_router(auth_router)
app.include_router(task_router)   




@app.get("/api/info")
async def info_proyecto():
    data = {
        'nombre_proyecto': 'myProject',
        'version': '0.1',
        'autor': 'Daniel Henriquez',
        'framework': 'FastAPI'
    }
    return data 