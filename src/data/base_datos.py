import sqlite3
import os

class BaseDatos:
    def __init__(self, nombre_bd="data/sistema.sqlite"):
        # Aseguramos que la carpeta data exista
        os.makedirs(os.path.dirname(nombre_bd), exist_ok=True)
        self.nombre_bd = nombre_bd

    def _conectar(self):
        return sqlite3.connect(self.nombre_bd)

    def inicializar(self):
        """Crea las tablas necesarias si no existen"""
        conexion = self._conectar()
        cursor = conexion.cursor()
        
        # SQL para crear la tabla de incidencias
        sql_tabla_incidencias = """
        CREATE TABLE IF NOT EXISTS incidencias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descripcion TEXT,
            estado TEXT NOT NULL,
            fecha_creacion TEXT NOT NULL,
            fecha_cierre TEXT
        )
        """
        
        cursor.execute(sql_tabla_incidencias)
        conexion.commit()
        conexion.close()
        print("Base de datos inicializada correctamente.")