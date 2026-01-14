import unittest
import os
from src.models.incidencia import Incidencia
from src.data.base_datos import BaseDatos
# Esta importación fallará a propósito ahora
from src.data.repositorio import IncidenciaRepository 

class TestRepositorio(unittest.TestCase):
    
    def setUp(self):
        # Usamos una base de datos temporal para el test
        self.ruta_test = "data/test_db.sqlite"
        self.bd = BaseDatos(self.ruta_test)
        self.bd.inicializar()
        self.repo = IncidenciaRepository(self.ruta_test)

    def tearDown(self):
        # Borramos la BD de prueba al terminar para no dejar basura
        if os.path.exists(self.ruta_test):
            os.remove(self.ruta_test)

    def test_guardar_y_recuperar(self):
        # 1. Crear incidencia en memoria
        incidencia = Incidencia("Internet lento", "La red va mal")
        
        # 2. Guardarla en BD (Act)
        self.repo.guardar(incidencia)
        
        # 3. Recuperarla y verificar (Assert)
        todas = self.repo.obtener_todas()
        self.assertEqual(len(todas), 1)
        self.assertEqual(todas[0].titulo, "Internet lento")
        self.assertEqual(todas[0].estado, "Abierta")

if __name__ == '__main__':
    unittest.main()