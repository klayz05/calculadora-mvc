from model.calculator_model import CalculatorModel
from view.calculator_view import CalculatorView

class CalculatorController:

    def __init__(self):
        self.model = CalculatorModel()
        self.view = CalculatorView()

        self.view.btn_add.clicked.connect(self.add)
        self.view.btn_subtract.clicked.connect(self.subtract)
        self.view.btn_multiply.clicked.connect(self.multiply)
        self.view.btn_divide.clicked.connect(self.divide)

    def get_values(self):
        try:
            a = float(self.view.input1.text())
            b = float(self.view.input2.text())
            return a, b

        except:
            self.view.result.setText("Error")
            return None, None

    def add(self):
        a, b = self.get_values()

        if a is not None:
            result = self.model.add(a, b)
            self.view.result.setText(f"Resultado: {result}")

    def subtract(self):
        a, b = self.get_values()

        if a is not None:
            result = self.model.subtract(a, b)
            self.view.result.setText(f"Resultado: {result}")

    def multiply(self):
        a, b = self.get_values()

        if a is not None:
            result = self.model.multiply(a, b)
            self.view.result.setText(f"Resultado: {result}")

    def divide(self):
        a, b = self.get_values()

        if a is not None:
            result = self.model.divide(a, b)
            self.view.result.setText(f"Resultado: {result}")