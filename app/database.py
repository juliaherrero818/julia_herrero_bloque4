import sqlite3

def conectar():
    """Conecta con la base de datos SQLite"""
    conexion = sqlite3.connect("peliculas.db")
    return conexion


def crear_tabla():
    """Si aún no existe, crea la tabla de películas"""
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS peliculas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        director TEXT NOT NULL,
        anio INTEGER NOT NULL,
        genero TEXT NOT NULL
        )    
    """)

    conexion.commit()
    conexion.close()
