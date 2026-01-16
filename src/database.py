from importlib.metadata import pass_none

impor sqlite3
from .modelos import Tarea, Proyecto
import os

DATABASE_NAME = 'tareas.db'


def get_connetion(): #establece la conexion con la DB
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def crear_tablas():
    conn = get_connection()
    cursor = conn.cursor()

    # Tabla proyectos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS proyectos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            fecha_inicio TEXT,
            estado TEXT
        )
    """)

    # Tabla tareas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tareas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descripcion TEXT,
            fecha_creacion TEXT,
            fecha_limite TEXT,
            prioridad TEXT,
            estado TEXT,
            proyecto_id INTEGER,
            FOREIGN KEY (proyecto_id) REFERENCES proyectos(id)
        )
    """)

    try:
        cursor.execute(
            "INSERT INTO proyectos (id, nombre, descripcion, estado) VALUES (0, 'Tareas Generales', 'Tareas sin clasificar', 'Activo')")
    except sqlite3.IntegrityError: # si ya existe la fila
        pass

    conn.commit()
    conn.close() # IMPORTANTISIMO CERRAR LA CONEXION CON LA DB



class DBManager:
    def __init__(self): #crea las tablas
        crear_tablas()

    def crear_tarea(self, tarea: Tarea) -> Tarea: #importante especificar que tarea es un objeto de la clase Tarea para que siga la estructura
        conn = get_connetion()
        cursor = conn.cursor() # nos sirve para ejecutar comandos SQL

        cursor.excute('''
            INSERT INTO tareas(titulo, descripcion, fecha_creacion, fecha_limite, prioridad, estado, proyecto_id)
            VALUES(?, ?, ?, ?, ?, ?, ?) 
        ''') (tarea._titulo, tarea._descripcion, tarea._fecha_creacion, tarea._fecha_limite, tarea._prioridad, tarea._estado, tarea._proyecto_id))
            # los signos de "?" son (place holders) para que se puedan pasar valores se usa para prevenir ataques SQL injections, un place holder por atributo
            # y se pasan los valores como una tupla separada, osea (tarea._titulo, tarea._descripcion, t...

        tarea.id = cursor.lastrowid # el id de la tarea es el id de la ultima fila insertada en la tabla
        conn.commit()
        conn.close()
        return tarea

    def obtener_proyectos(self):
        conn = get_connetion()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM proyectos")
        filas = cursor.fetchall() # rellena
        conn.close()
