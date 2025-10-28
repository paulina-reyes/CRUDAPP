import pyodbc

class ConexionBD:
    def __init__(self):
        self.conexion =''

    def establecerConexionBD(self):
        try:
            self.conexion = pyodbc.connect(r"DRIVER={SQL Server};SERVER=LAPTOP-CA5863E0\SQLEXPRESS;DATABASE=bdsistema")
            print('Conexión establecida')
        except Exception as ex:
            print('Error de conexión: ' + ex)

    def cerrarConexionBD(self):
        self.conexion.close()
        