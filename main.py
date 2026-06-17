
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

# Definimos una ruta para la raíz de nuestra API
@app.get("/")
async def welcome():
    # Con FastAPI, las funciones de ruta pueden ser asíncronas (async def)
    # aunque para este ejemplo simple no es estrictamente necesario.
    return {"mensaje": "¡Welcome a my Project!"}

# Definimos una ruta para obtener información (ejemplo de JSON)
@app.get("/api/info")
async def info_proyecto():
    data = {
        'nombre_proyecto': 'MiProyectoFastAPI',
        'version': '0.1',
        'autor': 'Tu Nombre Aqui',
        'framework': 'FastAPI'
    }
    return data # FastAPI automáticamente convierte diccionarios y modelos Pydantic a JSON

# Uvicorn se encargará de ejecutar la aplicación.