import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit, QGridLayout

class MorseCodeApp(QWidget):
    def __init__(self):
        super().__init__()
        self.morse_dict = {
            'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
            'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
            'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
            'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
            'Y': '-.--', 'Z': '--..'
        }
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Morse Code Generator")
        layout = QGridLayout()

        # Поле для вывода кода Морзе
        self.output_field = QLineEdit()
        self.output_field.setReadOnly(True)
        layout.addWidget(self.output_field, 0, 0, 1, 5)  # растягиваем на 5 колонок

        # Создаем кнопки для букв A-Z в цикле
        row, col = 1, 0
        for letter in self.morse_dict.keys():
            button = QPushButton(letter)
            button.clicked.connect(lambda checked, l=letter: self.addMorse(l))
            layout.addWidget(button, row, col)
            col += 1
            if col > 4:  # по 5 кнопок в строке
                col = 0
                row += 1

        # Кнопка очистки
        clear_btn = QPushButton("Очистить")
        clear_btn.clicked.connect(self.output_field.clear)
        layout.addWidget(clear_btn, row+1, 0, 1, 5)

        self.setLayout(layout)

    def addMorse(self, letter):
        current_text = self.output_field.text()
        self.output_field.setText(current_text + self.morse_dict[letter] + " ")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MorseCodeApp()
    window.show()
    sys.exit(app.exec_())