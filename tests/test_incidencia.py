import unittest
from datetime import datetime
from src.models.incidencia import Incidencia

class TestIncidencia(unittest.TestCase):
    
    def test_crear_incidencia_correctamente(self):
        # Arrange (Preparar datos)
        titulo = "Fallo de conexión"
        descripcion = "No puedo acceder a internet"
        
        # Act (Ejecutar la acción)
        incidencia = Incidencia(titulo, descripcion)
        
        # Assert (Comprobar resultados)
        self.assertEqual(incidencia.titulo, titulo)
        self.assertEqual(incidencia.descripcion, descripcion)
        self.assertEqual(incidencia.estado, "Abierta") # Debe nacer como 'Abierta'
        self.assertIsInstance(incidencia.fecha_creacion, datetime)
        self.assertIsNone(incidencia.fecha_cierre)

    def test_cerrar_incidencia(self):
        # Arrange
        incidencia = Incidencia("Error test", "Descripcion test")
        
        # Act
        incidencia.cerrar()
        
        # Assert
        self.assertEqual(incidencia.estado, "Cerrada")
        self.assertIsNotNone(incidencia.fecha_cierre)

if __name__ == '__main__':
    unittest.main()