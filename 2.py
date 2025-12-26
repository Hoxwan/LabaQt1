import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QVBoxLayout, QLabel

class ExpressionCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Expression Calculator")
        self.layout = QVBoxLayout()

        # Поле для ввода выражения
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Введите выражение, например: 1 + 2 * 3")

        # Кнопка вычисления
        self.calc_button = QPushButton("Вычислить")
        self.calc_button.clicked.connect(self.calculate)

        # Поле для вывода результата
        self.output_field = QLineEdit()
        self.output_field.setReadOnly(True)
        self.output_field.setPlaceholderText("Результат появится здесь")

        # Добавляем виджеты
        self.layout.addWidget(QLabel("Введите выражение:"))
        self.layout.addWidget(self.input_field)
        self.layout.addWidget(self.calc_button)
        self.layout.addWidget(QLabel("Результат:"))
        self.layout.addWidget(self.output_field)

        self.setLayout(self.layout)

    def calculate(self):
        try:
            expression = self.input_field.text()
            result = eval(expression)  # eval вычисляет строку как Python-выражение
            self.output_field.setText(str(result))
        except Exception as e:
            self.output_field.setText("Ошибка: " + str(e))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ExpressionCalculator()
    window.show()
    sys.exit(app.exec_())