#1
import requests
from PyQt5.QtWidgets import *
import sys


class CurrencyConverter(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):

        self.setWindowTitle('Конвертер валют')
        self.setGeometry(300, 300, 350, 200)

        # Создаем виджеты
        self.label = QLabel('Введите сумму:', self)
        self.label.move(20, 20)

        self.amount = QLineEdit(self)
        self.amount.setPlaceholderText('Введите сумму...')
        self.amount.move(20, 50)
        self.amount.resize(150, 30)

        self.from_currency = QComboBox(self)
        self.from_currency.addItems(['USD', 'EUR', 'RUB', 'GBP', 'CNY'])
        self.from_currency.move(190, 50)
        self.from_currency.resize(70, 30)

        self.to_currency = QComboBox(self)
        self.to_currency.addItems(['USD', 'EUR', 'RUB', 'GBP', 'CNY'])
        self.to_currency.move(270, 50)
        self.to_currency.resize(70, 30)

        self.convert_btn = QPushButton('Конвертировать', self)
        self.convert_btn.move(20, 100)
        self.convert_btn.resize(150, 30)
        self.convert_btn.clicked.connect(self.convert)

        self.result_label = QLabel('Результат: ', self)
        self.result_label.move(20, 150)
        self.result_label.resize(300, 30)


        self.api_label = QLabel('Курс: exchangerate-api.com', self)
        self.api_label.move(20, 180)
        self.api_label.resize(300, 20)
        self.api_label.setStyleSheet('color: gray; font-size: 10px;')

    def convert(self):
        try:
            amount = float(self.amount.text())
            from_cur = self.from_currency.currentText()
            to_cur = self.to_currency.currentText()

            # Запрос к API
            url = f'https://api.exchangerate-api.com/v4/latest/{from_cur}'
            response = requests.get(url)
            data = response.json()

            rate = data['rates'][to_cur]
            result = amount * rate

            self.result_label.setText(f'Результат: {amount:.2f} {from_cur} = {result:.2f} {to_cur}')

        except ValueError:
            QMessageBox.warning(self, 'Ошибка', 'Введите корректную сумму!')
        except Exception as e:
            QMessageBox.warning(self, 'Ошибка', 'Проверьте подключение к интернету!')

app = QApplication(sys.argv)
window = CurrencyConverter()
window.show()
sys.exit(app.exec_())




