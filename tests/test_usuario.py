import unittest
from src.models.usuario import Usuario

class TestUsuario(unittest.TestCase):
    
    def test_crear_usuario(self):
        # Arrange
        nombre = "Juan Perez"
        email = "juan@empresa.com"
        rol = "admin"
        
        # Act
        usuario = Usuario(nombre, email, rol)
        
        # Assert
        self.assertEqual(usuario.nombre, nombre)
        self.assertEqual(usuario.email, email)
        self.assertEqual(usuario.rol, rol)

    def test_rol_invalido(self):
   
        pass

if __name__ == '__main__':
    unittest.main()