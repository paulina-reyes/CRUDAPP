import sys
from PyQt5 import QtCore
from PyQt5.QtCore import QPropertyAnimation
from PyQt5 import QtCore, QtGui, QtWidgets, uic  
from modelo.productodao import ProductoDAO

class Load_ui_productos(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ui_productos.ui", self)
        self.show()
        self.productodao = ProductoDAO()

        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)
        self.boton_salir.clicked.connect(lambda: self.close())
        self.frame_superior.mouseMoveEvent = self.mover_ventana
        self.boton_menu.clicked.connect(self.mover_menu)
        self.tabla_consulta.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        self.tabla_consulta.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        # Conectar botones a funciones

        self.boton_agregar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_agregar))
        self.boton_buscar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_buscar))
        self.boton_actualizar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_actualizar))
        self.boton_eliminar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_eliminar))
        self.boton_consultar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_consultar))

        self.accion_guardar.clicked.connect(self.guardar_producto)
        self.accion_actualizar.clicked.connect(self.actualizar_producto)
        self.accion_eliminar.clicked.connect(self.eliminar_producto)
        self.accion_limpiar.clicked.connect(self.limpiar_producto)

        self.buscar_actualizar.clicked.connect(self.buscar_producto_actualizar)
        self.buscar_eliminar.clicked.connect(self.buscar_producto_eliminar)
        self.buscar_buscar.clicked.connect(self.buscar_producto_buscar)
        self.boton_refresh.clicked.connect(self.actualizar_tabla)

    # Operaciones con el modelo de datos  
    def actualizar_tabla(self):
        datos = self.productodao.listarProductos()
        self.tabla_consulta.setRowCount(len(datos))
        fila = 0
        for item in datos:
            self.tabla_consulta.setItem(fila,0, QtWidgets.QTableWidgetItem(str(item[1])))
            self.tabla_consulta.setItem(fila,1, QtWidgets.QTableWidgetItem(str(item[2])))
            self.tabla_consulta.setItem(fila,2, QtWidgets.QTableWidgetItem(str(item[3])))
            self.tabla_consulta.setItem(fila,3, QtWidgets.QTableWidgetItem(str(item[4])))
            fila += 1

    def guardar_producto(self):
        self.productodao.producto.clave = self.SKU_agregar.text()
        self.productodao.producto.descripcion = self.descripcion_agregar.text()
        self.productodao.producto.existencia = int(self.existencia_agregar.text())
        self.productodao.producto.precio = float(self.precio_agregar.text())

        self.productodao.insertarProducto()

    def actualizar_producto(self):
        self.productodao.producto.clave = self.SKU_actualizar.text()
        self.productodao.producto.descripcion = self.descripcion_actualizar.text()
        self.productodao.producto.existencia = int(self.existencia_actualizar.text())
        self.productodao.producto.precio = float(self.precio_actualizar.text())

        self.productodao.actualizarProducto()
        
    def eliminar_producto(self):
        self.productodao.producto.clave = self.SKU_eliminar.text()
        self.productodao.producto.descripcion = self.descripcion_eliminar.text()
        self.productodao.producto.existencia = int(self.existencia_eliminar.text())
        self.productodao.producto.precio = float(self.precio_eliminar.text())

        self.productodao.eliminarProducto()

    def limpiar_producto(self):
        self.SKU_buscar.setText('')
        self.descripcion_buscar.setText('')
        self.existencia_buscar.setText('')
        self.precio_buscar.setText('')

    def buscar_producto_actualizar(self):
        self.productodao.producto.clave = self.SKU_actualizar.text()
        datos = self.productodao.buscar_producto()
        self.tabla_consulta.setRowCount(len(datos))
        if len(datos) > 0:
            self.descripcion_actualizar.setText(str(datos[0][1]))
            self.existencia_actualizar.setText(str(datos[0][2]))
            self.precio_actualizar.setText(str(datos[0][3]))
        else:
            pass

    def buscar_producto_eliminar(self):
        self.productodao.producto.clave = self.SKU_eliminar.text()
        datos = self.productodao.buscar_producto()
        self.tabla_consulta.setRowCount(len(datos))
        if len(datos) > 0:
            self.descripcion_eliminar.setText(str(datos[0][1]))
            self.existencia_eliminar.setText(str(datos[0][2]))
            self.precio_eliminar.setText(str(datos[0][3]))
        
        else:
            pass

    def buscar_producto_buscar(self):
        self.productodao.producto.clave = self.SKU_buscar.text()
        datos = self.productodao.buscar_producto()
        self.tabla_consulta.setRowCount(len(datos))
        if len(datos) > 0:
            self.descripcion_buscar.setText(str(datos[0][1]))
            self.existencia_buscar.setText(str(datos[0][2]))
            self.precio_buscar.setText(str(datos[0][3]))
            
        else:
            pass
        
       
    def mousePressEvent(self, event):
        self.clickPosition = event.globalPos()

    def mover_ventana(self, event):
        if self.isMaximized() == False:			
            if event.buttons() == QtCore.Qt.LeftButton:
                self.move(self.pos() + event.globalPos() - self.clickPosition)
                self.clickPosition = event.globalPos()
                event.accept()

        if event.globalPos().y() <=20:
            self.showMaximized()
        else:
            self.showNormal()
            
 
    def mover_menu(self):
        if True:			
            width = self.frame_lateral.width()
            widthb = self.boton_menu.width()
            normal = 0
            if width==0:
                extender = 200
                self.boton_menu.setText("Menú")
            else:
                extender = normal
                self.boton_menu.setText("")
                
            self.animacion = QPropertyAnimation(self.frame_lateral, b'minimumWidth')
            self.animacion.setDuration(300)
            self.animacion.setStartValue(width)
            self.animacion.setEndValue(extender)
            self.animacion.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacion.start()
            
            self.animacionb = QPropertyAnimation(self.boton_menu, b'minimumWidth')
        
            self.animacionb.setStartValue(width)
            self.animacionb.setEndValue(extender)
            self.animacionb.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacionb.start()