import sqlite3
from src.models.incidencia import Incidencia

class IncidenciaRepository:
    def __init__(self, db_path="data/sistema.sqlite"):
        self.db_path = db_path

    def _conectar(self):
        return sqlite3.connect(self.db_path)

    def guardar(self, incidencia):
        conn = self._conectar()
        cursor = conn.cursor()
        
        sql = """
        INSERT INTO incidencias (titulo, descripcion, estado, fecha_creacion, fecha_cierre)
        VALUES (?, ?, ?, ?, ?)
        """
        
        # Convertimos las fechas a string (texto) para que SQLite las acepte
        valores = (
            incidencia.titulo,
            incidencia.descripcion,
            incidencia.estado,
            str(incidencia.fecha_creacion),
            str(incidencia.fecha_cierre)
        )
        
        cursor.execute(sql, valores)
        conn.commit()
        conn.close()

    def obtener_todas(self):
        conn = self._conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM incidencias")
        filas = cursor.fetchall()
        conn.close()

        lista_incidencias = []
        for fila in filas:
            # fila trae: (id, titulo, descripcion, estado, fecha_creacion, fecha_cierre)
            # Reconstruimos el objeto Incidencia
            nuevo_obj = Incidencia(fila[1], fila[2]) 
            nuevo_obj.estado = fila[3]
            nuevo_obj.fecha_creacion = fila[4]
            nuevo_obj.fecha_cierre = fila[5]
            
            lista_incidencias.append(nuevo_obj)
            
        return lista_incidencias