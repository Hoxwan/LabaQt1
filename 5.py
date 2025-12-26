import sys
from PyQt5.QtWidgets import QApplication, QWidget, QCheckBox, QSpinBox, QLabel, QPlainTextEdit, QPushButton, QVBoxLayout, QHBoxLayout

class RestaurantOrder(QWidget):
    def __init__(self):
        super().__init__()
        self.dishes = {
            "Пицца": 300,
            "Паста": 250,
            "Салат": 150,
            "Суши": 400,
            "Чай": 50
        }
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Restaurant Order")
        main_layout = QVBoxLayout()

        # Верхняя часть: выбор блюд
        self.checkboxes = {}
        self.spinboxes = {}
        for dish, price in self.dishes.items():
            hbox = QHBoxLayout()
            cb = QCheckBox(f"{dish} ({price} руб.)")
            sb = QSpinBox()
            sb.setRange(0, 10)
            sb.setEnabled(False)  # По умолчанию выключено
            cb.stateChanged.connect(lambda state, s=sb: s.setEnabled(state))
            self.checkboxes[dish] = cb
            self.spinboxes[dish] = sb
            hbox.addWidget(cb)
            hbox.addWidget(sb)
            main_layout.addLayout(hbox)

        # Кнопка формирования чека
        btn = QPushButton("Сформировать чек")
        btn.clicked.connect(self.generateBill)
        main_layout.addWidget(btn)

        # Текстовое поле для чека
        self.bill_area = QPlainTextEdit()
        self.bill_area.setReadOnly(True)
        main_layout.addWidget(self.bill_area)

        self.setLayout(main_layout)

    def generateBill(self):
        bill_text = "=== ВАШ ЗАКАЗ ===\n"
        total = 0
        for dish, price in self.dishes.items():
            if self.checkboxes[dish].isChecked():
                qty = self.spinboxes[dish].value()
                if qty > 0:
                    cost = qty * price
                    bill_text += f"{dish}: {qty} x {price} = {cost} руб.\n"
                    total += cost
        bill_text += f"\nИтого: {total} руб."
        self.bill_area.setPlainText(bill_text)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RestaurantOrder()
    window.show()
    sys.exit(app.exec_())