import sys
from PySide6.QtWidgets import QApplication
from controller.calculator_controller import CalculatorController

app = QApplication(sys.argv)

controller = CalculatorController()
controller.view.show()

sys.exit(app.exec())