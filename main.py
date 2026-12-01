import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMessageBox
import design

class MyApp(QtWidgets.QWidget, design.Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.setMinimumSize(300, 400)
        self.setMaximumSize(700, 800)

        self.setStyleSheet("QWidget { background-color: #eef; font-size: 14px; } QPushButton { background-color: #4CAF50; color: white; }")

        self.pushButton.clicked.connect(self.calc)
        self.pushButton_2.clicked.connect(self.clear_fields)

    def calc(self):
        try:
            name = self.lineEdit.text()
            count = int(self.lineEdit_2.text())
            discount = int(self.lineEdit_3.text())
            price = 500 if self.radioButton_2.isChecked() else 300
            total = price * count
            if self.checkBox.isChecked():
                total += 50 * count
            if self.checkBox_2.isChecked():
                total += 150
            total = total - (total * discount / 100)
            self.label_5.setText(f"{name}, итог: {total} руб.")
            QMessageBox.information(self, "Готово", f"Итог: {total} руб.")
        except:
            QMessageBox.warning(self, "Ошибка", "Введите числа!")

    def clear_fields(self):
        self.lineEdit.clear()
        self.lineEdit_2.clear()
        self.lineEdit_3.clear()
        self.label_5.setText("Итог: 0")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
