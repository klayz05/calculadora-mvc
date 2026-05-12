from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLineEdit,
    QPushButton,
    QLabel
)

class CalculatorView(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calculadora MVC")
        self.resize(300, 300)

        self.layout = QVBoxLayout()

        self.label1 = QLabel("Número 1")
        self.input1 = QLineEdit()

        self.label2 = QLabel("Número 2")
        self.input2 = QLineEdit()

        self.btn_add = QPushButton("Sumar")
        self.btn_subtract = QPushButton("Restar")
        self.btn_multiply = QPushButton("Multiplicar")
        self.btn_divide = QPushButton("Dividir")

        self.result = QLabel("Resultado")

        self.layout.addWidget(self.label1)
        self.layout.addWidget(self.input1)

        self.layout.addWidget(self.label2)
        self.layout.addWidget(self.input2)

        self.layout.addWidget(self.btn_add)
        self.layout.addWidget(self.btn_subtract)
        self.layout.addWidget(self.btn_multiply)
        self.layout.addWidget(self.btn_divide)

        self.layout.addWidget(self.result)

        self.setLayout(self.layout)