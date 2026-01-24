from datetime import datetime


class Proyecto:
    """
    Clase que representa un proyecto.
    Aplica Programación Orientada a Objetos (POO).
    """

    def __init__(self, nombre: str, descripcion: str = "", id: int = None, estado: str = "Activo"):
        # Atributos encapsulados
        self._id = id
        self._nombre = nombre
        self._descripcion = descripcion
        self._estado = estado

        # Fecha de inicio generada automáticamente
        self._fecha_inicio = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Getter y setter para el ID (se asigna después desde la DB)
    @property
    def id(self):
        """Devuelve el ID del proyecto."""
        return self._id

    @id.setter
    def id(self, valor):
        """Asigna el ID al proyecto."""
        self._id = valor

    def to_dict(self):
        """
        Convierte el objeto Proyecto a un diccionario.
        Útil para bases de datos o frameworks como Flask.
        """
        return {
            'id': self._id,
            'nombre': self._nombre,
            'descripcion': self._descripcion,
            'fecha_inicio': self._fecha_inicio,
            'estado': self._estado
        }


class Tarea:
    """
    Clase que representa una tarea individual.
    Modela datos y comportamiento.
    """

    def __init__(
        self,
        titulo: str,
        fecha_limite: str,
        prioridad: str,
        proyecto_id: int,
        descripcion: str = "",
        estado: str = "Pendiente",
        id: int = None,
        fecha_creacion: str = None
    ):
        self._id = id
        self._titulo = titulo
        self._descripcion = descripcion

        # Si no hay fecha de creación, se genera automáticamente
        self._fecha_creacion = (
            fecha_creacion
            if fecha_creacion
            else datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )

        self._fecha_limite = fecha_limite
        self._prioridad = prioridad
        self._estado = estado
        self._proyecto_id = proyecto_id

    # Getter y setter del ID
    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, valor):
        self._id = valor

    # Métodos de comportamiento (lógica del dominio)
    def marcar_como_completada(self):
        if self._estado != "Completada":
            self._estado = "Completada"
            return True
        return False

    def marcar_como_pendiente(self):
        if self._estado != "Pendiente":
            self._estado = "Pendiente"
            return True
        return False

    def marcar_en_progreso(self):
        if self._estado != "En progreso":
            self._estado = "En progreso"
            return True
        return False

    def to_dict(self):
        """
        Convierte el objeto Tarea a un diccionario.
        Facilita su almacenamiento y serialización.
        """
        return {
            'id': self._id,
            'titulo': self._titulo,
            'descripcion': self._descripcion,
            'fecha_creacion': self._fecha_creacion,
            'fecha_limite': self._fecha_limite,
            'prioridad': self._prioridad,
            'estado': self._estado,
            'proyecto_id': self._proyecto_id
        }
