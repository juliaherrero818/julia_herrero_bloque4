from pydantic import BaseModel

class Pelicula(BaseModel):
    """Representa una película del catálogo"""

    id: int | None = None
    titulo: str
    director: str
    anio: int
    genero: str

    def conv_dict(self):
        """Convierte la película en un diccionario"""
        return self.model_dump()