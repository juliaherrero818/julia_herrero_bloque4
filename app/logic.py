from app.database import conectar
from app.modelos import Pelicula


def anadir_pelicula(pelicula):
    """Añade una película a la base de datos"""
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO peliculas (titulo, director, anio, genero)
        VALUES (?, ?, ?, ?)
    """, (pelicula.titulo, pelicula.director, pelicula.anio, pelicula.genero))

    conexion.commit()
    pelicula.id = cursor.lastrowid
    conexion.close()

    return pelicula


def obtener_peliculas():
    """Obtiene todas las peliculas de la base de datos"""
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM peliculas")
    resultados = cursor.fetchall()

    conexion.close()

    peliculas = []

    for fila in resultados:
        pelicula = Pelicula(
            id = fila[0],
            titulo = fila[1],
            director = fila[2],
            anio = fila[3],
            genero = fila[4]
        )
        peliculas.append(pelicula)
    
    return peliculas


def consultar_pelicula(id):
    """Obtiene una película a partir de su identificador"""
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM peliculas WHERE id = ?", (id,))
    dato = cursor.fetchone()

    conexion.close()

    if dato:
        pelicula = Pelicula(
            id = dato[0],
            titulo = dato[1],
            director = dato[2],
            anio = dato[3],
            genero = dato[4]
        )
        return pelicula
    
    return None


def modificar_pelicula(id, pelicula):
    """Modifica los datos de una película"""
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE peliculas
        SET titulo = ?, director = ?, anio = ?, genero = ?
        WHERE id = ?   
    """, (pelicula.titulo, pelicula.director, pelicula.anio, pelicula.genero, id))

    conexion.commit()
    modificada = cursor.rowcount
    conexion.close()

    return modificada > 0


def eliminar_pelicula(id):
    """Elimina una pelicula de la base de datos"""
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM peliculas WHERE id = ?", (id,))
    
    conexion.commit()
    eliminada = cursor.rowcount
    conexion.close()

    return eliminada > 0
