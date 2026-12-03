import logging
from fastapi import FastAPI, HTTPException
from app.modelos import Pelicula
from app.logic import anadir_pelicula, obtener_peliculas, consultar_pelicula, modificar_pelicula, eliminar_pelicula
from app.database import crear_tabla

logging.basicConfig(
    filename = "logs.txt",
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s  %(message)s"
)

app = FastAPI()
crear_tabla()


@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido al catálogo de películas"}


@app.post("/items")
def crear_pelicula(pelicula: Pelicula):
    nueva_pelicula = anadir_pelicula(pelicula)

    logging.info("Película añadida correctamente: %s", nueva_pelicula.titulo)
    return nueva_pelicula.conv_dict()


@app.get("/items")
def listar_peliculas():
    peliculas = obtener_peliculas()

    logging.info("Listado de películas consultado")
    return [pelicula.conv_dict() for pelicula in peliculas]


@app.get("/items/{id}")
def obtener_pelicula(id: int):
    pelicula = consultar_pelicula(id)

    if pelicula is None:
        logging.warning("Película no encontrada: ID %s", id)
        raise HTTPException(status_code = 404, detail = "Pelicula no encontrada")

    logging.info("Película consultada: ID %s", id)
    return pelicula.conv_dict()


@app.put("/items/{id}")
def actualizar_pelicula(id: int, pelicula: Pelicula):
    pelicula_modificada = modificar_pelicula(id, pelicula)

    if not pelicula_modificada:
        logging.warning("No se pudo modificar la película con ID %s", id)
        raise HTTPException(status_code = 404, detail = "Pelicula no encontrada")
    
    logging.info("Película modificada: ID %s", id)
    return {"mensaje": "¡La pelicula se ha actualizado correctamente!"}


@app.delete("/items/{id}")
def borrar_pelicula(id: int):
    pelicula_eliminada = eliminar_pelicula(id)

    if not pelicula_eliminada:
        logging.warning("No se pudo eliminar la película con ID %s", id)
        raise HTTPException(status_code = 404, detail = "Pelicula no encontrada")

    logging.info("Película eliminada: ID %s", id)
    return {"mensaje": "¡La pelicula se ha eliminado correctamente!"}