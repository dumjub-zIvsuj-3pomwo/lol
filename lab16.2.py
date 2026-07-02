import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Калькулятор')
        self.setGeometry(300, 300, 250, 300)

        # Поле для ввода
        self.display = QLineEdit(self)
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignRight)
        self.display.setGeometry(10, 10, 230, 40)

        # Кнопки
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '=', '+'
        ]

        x = 10
        y = 60
        for btn in buttons:
            b = QPushButton(btn, self)
            b.setGeometry(x, y, 50, 40)
            b.clicked.connect(self.on_click)
            x += 55
            if x > 200:
                x = 10
                y += 45

        # Кнопка очистки
        clear = QPushButton('C', self)
        clear.setGeometry(10, y + 5, 230, 40)
        clear.clicked.connect(self.clear)

    def on_click(self):
        btn = self.sender()
        if btn.text() == '=':
            try:
                result = eval(self.display.text())
                self.display.setText(str(result))
            except:
                self.display.setText('Error')
        else:
            self.display.setText(self.display.text() + btn.text())

    def clear(self):
        self.display.setText('')



app = QApplication(sys.argv)
calc = Calculator()
calc.show()
sys.exit(app.exec_())