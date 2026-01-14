from datetime import datetime

class Incidencia:
    def __init__(self, titulo, descripcion):
        self.titulo = titulo
        self.descripcion = descripcion
        self.estado = "Abierta"
        self.fecha_creacion = datetime.now()
        self.fecha_cierre = None

    def cerrar(self):
        self.estado = "Cerrada"
        self.fecha_cierre = datetime.now()