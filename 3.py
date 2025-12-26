import sys
from PyQt5.QtWidgets import QApplication, QWidget, QCheckBox, QLabel, QVBoxLayout

class HideShowWidgets(QWidget):
    def __init__(self):
        super().__init__()
        self.widgets = []
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Hide/Show Widgets")
        self.layout = QVBoxLayout()

        # Создаем несколько виджетов и чекбоксов
        for i in range(3):
            label = QLabel(f"Виджет {i+1}")
            checkbox = QCheckBox(f"Показать виджет {i+1}")
            checkbox.setChecked(True)  # По умолчанию виджет виден
            checkbox.stateChanged.connect(self.toggleWidget)  # Один обработчик для всех

            self.layout.addWidget(checkbox)
            self.layout.addWidget(label)

            self.widgets.append((checkbox, label))

        self.setLayout(self.layout)

    def toggleWidget(self, state):
        # Определяем, какой чекбокс изменил состояние
        sender = self.sender()
        for checkbox, widget in self.widgets:
            if checkbox == sender:
                widget.setVisible(state)  # Показываем или скрываем

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HideShowWidgets()
    window.show()
    sys.exit(app.exec_())