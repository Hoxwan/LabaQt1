import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QGridLayout, QLabel

class SimpleCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.current_input = ""
        self.first_number = None
        self.operator = None
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Simple Calculator")
        layout = QGridLayout()

        # Экран калькулятора
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        layout.addWidget(self.display, 0, 0, 1, 4)

        # Кнопки цифр и операций
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
            ('C', 5, 0)
        ]

        for (text, row, col) in buttons:
            button = QPushButton(text)
            button.clicked.connect(self.onButtonClick)
            layout.addWidget(button, row, col)

        self.setLayout(layout)

    def onButtonClick(self):
        button = self.sender()
        text = button.text()

        if text == 'C':
            self.current_input = ""
            self.first_number = None
            self.operator = None
            self.display.setText("")
        elif text in '0123456789.':
            self.current_input += text
            self.display.setText(self.current_input)
        elif text in '+-*/':
            if self.current_input:
                self.first_number = float(self.current_input)
                self.operator = text
                self.current_input = ""
        elif text == '=':
            if self.first_number is not None and self.operator and self.current_input:
                second_number = float(self.current_input)
                try:
                    if self.operator == '+':
                        result = self.first_number + second_number
                    elif self.operator == '-':
                        result = self.first_number - second_number
                    elif self.operator == '*':
                        result = self.first_number * second_number
                    elif self.operator == '/':
                        if second_number == 0:
                            raise ZeroDivisionError
                        result = self.first_number / second_number
                    self.display.setText(str(result))
                    self.current_input = str(result)
                except ZeroDivisionError:
                    self.display.setText("Ошибка: деление на 0")
                    self.current_input = ""
                self.first_number = None
                self.operator = None

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SimpleCalculator()
    window.show()
    sys.exit(app.exec_())