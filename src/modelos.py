from datetime import datetime


class Proyecto:
    ''' Clase que representa un proyecto. Usa POO'''
    def __init__(self, nombre, descripcion: str = "", id: int= None, estado: str = "Activo"):
        #Atributos internos (encapsulados)
        self._id = id
        self._nombre = nombre
        self._descripcion = descripcion
        self._fecha_inicio = datetime.now().strftime("%Y-%M-%D %H:%M:%S") # 26-01-18 03:38:22

    @property '''decorador / getter # Se crea la clase del proyecto -> va a la base de datos y ella le da su ID
                -> return self._id le da a pycharm el id -> self.id = valor adjunta el id al proyecto en el codigo '''
    def id(self):
        return self._id
    @id.setter
    def id(self, valor):
        self._id = valor

    def to_dict(self):
        """Convierte el objeto (el proyecto) a un diccionario, útil para Flask y la DB. es mas facil de procesar"""
        return {
            'id': self._id,
            'nombre': self._nombre,
            'descripcion': self._descripcion,
            'fecha_inicio': self._fecha_inicio,
            'estado': self._estado
        }

class Tarea:
    """ Clase que representa una tarea individual.
        Aplica POO: Encapsulamiento y un método que modela un comportamiento."""
    def __init__(self,titulo: str, fecha_limite: str, prioridad: str, proyecto_id: int, descripcion: str, id: int = None, fecha_creacion: str = none):
        self._id = id
        self._titulo = titulo
        self._descripcion = descripcion
        # Si no se proporciona fecha_creacion, se genera una nueva (para tareas nuevas)
        # Si se proporciona, se usa esa (para tareas cargadas de la DB)
        self._fecha_creacion = fecha_creacion if fecha_creacion else datetime.now(
        ).strftime("%Y-%m-%d %H:%M:%S") # fecha creacion es fecha creacion si tiene contenido(true), si no, creala ahora
        self._fecha_limite = fecha_limite
        self._prioridad = prioridad
        self._estado = estado
        self._proyecto_id = proyecto_id

    @property
    def id(self):
        return self._id
    @id.setter
    def id(self, valor):
        self._id = valor

    #Algoritmo de comportamiento de la clase Tarea
    def marcar_como_completada(self):
        if self._estado != "Completada":
            self._estado = "Completada"
            return True
        return False
    def marcar_como_pendiente(self):
        if self._estado != "Pendiente":
            self._estado = "Pendiente"
        return True
    def marcar_en_progreso(self):
        if self._estado != "En progreso":
            self._estado = "En progreso"

    def to_dict(self):
        """Convierte el objeto (el proyecto) a un diccionario, útil para Flask y la DB. es mas facil de procesar"""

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