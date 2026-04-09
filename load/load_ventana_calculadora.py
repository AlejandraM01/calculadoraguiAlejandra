from PyQt5 import QtWidgets,uic
from clases.calculadora import Calculadora

class VentanaCalculadora(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_calculadora.ui",self)
        self.show()
        
        self.boton_sumar.clicked.connect(self.botonSumarClick)
    
    def botonSumarClick(self):
        #enlazar las propiedades con los componentes 
        num1 = int(self.edit_numero1.text())
        num2 = int(self.edit_numero2.text())
        #Llamar a la clase calculadora
        #realizar suma
        cal = Calculadora(num1, num2)
        cal.calcularSuma()
        self.label_resultado.setText(str(cal.resultado))