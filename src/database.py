import sqlite3
from modelos import Tarea, Proyecto
import os

DATABASE_NAME = 'tareas.db'


def get_connection():
    """
    Establece conexión con la base de datos SQLite
    y permite acceder a columnas por nombre.
    """
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def crear_tablas():
    """
    Crea las tablas necesarias si no existen
    e inserta el proyecto por defecto.
    """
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

    # Proyecto por defecto
    try:
        cursor.execute("""
            INSERT INTO proyectos (id, nombre, descripcion, estado)
            VALUES (0, 'Tareas Generales', 'Tareas sin clasificar', 'Activo')
        """)
    except sqlite3.IntegrityError:
        pass  # ya existe

    conn.commit()
    conn.close()


class DBManager:
    """
    Clase encargada de manejar todas las operaciones
    contra la base de datos.
    """

    def __init__(self):
        crear_tablas()

    def crear_tarea(self, tarea: Tarea) -> Tarea:
        """
        Inserta una tarea en la base de datos
        y devuelve la tarea con su ID asignado.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO tareas (
                titulo, descripcion, fecha_creacion,
                fecha_limite, prioridad, estado, proyecto_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            tarea._titulo,
            tarea._descripcion,
            tarea._fecha_creacion,
            tarea._fecha_limite,
            tarea._prioridad,
            tarea._estado,
            tarea._proyecto_id
        ))

        tarea.id = cursor.lastrowid # devuelve el ID asignado de la ultima fila
        conn.commit()
        conn.close()
        return tarea

    def obtener_proyectos(self):
        """
        Obtiene todos los proyectos de la base de datos.
        """
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM proyectos")
        filas = cursor.fetchall()
        conn.close()

        return [
            Proyecto(
                id=fila['id'],
                nombre=fila['nombre'],
                descripcion=fila['descripcion'],
                estado=fila['estado']
            )
            for fila in filas
        ]

    def obtener_tareas(self, estado=None):
        """
        Obtiene tareas, opcionalmente filtradas por estado.
        """
        conn = get_connection()
        cursor = conn.cursor()

        sql = "SELECT * FROM tareas"
        params = []

        if estado:
            sql += " WHERE estado = ?"
            params.append(estado)

        sql += " ORDER BY fecha_limite ASC"

        cursor.execute(sql, params)
        filas = cursor.fetchall()
        conn.close()

        tareas = []
        for fila in filas:
            tareas.append(Tarea(
                id=fila['id'],
                titulo=fila['titulo'],
                descripcion=fila['descripcion'],
                fecha_limite=fila['fecha_limite'],
                prioridad=fila['prioridad'],
                estado=fila['estado'],
                proyecto_id=fila['proyecto_id']
            ))

        return tareas

if __name__ == '__main__':
    # Bloque de prueba para la clase
    if os.path.exists(DATABASE_NAME):
        os.remove(DATABASE_NAME)
        print(f"Base de datos {DATABASE_NAME} eliminada.")

    crear_tablas()
    print(
        f"Base de datos {DATABASE_NAME} y tablas inicializadas correctamente.")

    # Prueba del CRUD (CREATE)
    manager = DBManager()
    tarea_prueba = Tarea(
        titulo="Completar Ejercicio de CRUD",
        fecha_limite="2025-10-30",
        prioridad="Alta",
        proyecto_id=0,
        descripcion="Implementar el módulo database.py"
    )

    tarea_creada = manager.crear_tarea(tarea_prueba)
    print(f"Tarea creada y ID asignado: {tarea_creada.id}")