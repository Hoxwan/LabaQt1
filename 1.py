import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt

class WordSwapper(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Word Swapper")
        self.layout = QVBoxLayout()

        # Поля для ввода текста
        self.field1 = QLineEdit()
        self.field1.setPlaceholderText("Введите текст здесь...")
        self.field2 = QLineEdit()
        self.field2.setPlaceholderText("Текст появится здесь...")
        self.field2.setReadOnly(True)  # Можно сделать редактируемым, если нужно

        # Кнопка со стрелкой (начальное направление: →)
        self.button = QPushButton(" → ")
        self.button.clicked.connect(self.swapText)

        # Добавляем виджеты в layout
        self.layout.addWidget(self.field1)
        self.layout.addWidget(self.button)
        self.layout.addWidget(self.field2)

        self.setLayout(self.layout)
        self.current_direction = "right"  # Флаг направления стрелки

    def swapText(self):
        # Если текст в первом поле, перемещаем его во второе
        if self.field1.text():
            self.field2.setText(self.field1.text())
            self.field1.clear()
            self.button.setText(" ← ")  # Меняем стрелку
            self.current_direction = "left"
        else:
            # Иначе — обратно в первое
            self.field1.setText(self.field2.text())
            self.field2.clear()
            self.button.setText(" → ")
            self.current_direction = "right"

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WordSwapper()
    window.show()
    sys.exit(app.exec_())