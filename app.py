import random
import sys
from PySide6 import QtCore, QtWidgets, QtGui

letters = [
    "a",
    "b",
    "c",
    "d",
    "e",
    "f",
    "g",
    "h",
    "i",
    "j",
    "k",
    "l",
    "m",
    "n",
    "o",
    "p",
    "q",
    "r",
    "s",
    "t",
    "u",
    "v",
    "w",
    "x",
    "y",
    "z",
]

uppercase = [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F",
    "G",
    "H",
    "I",
    "J",
    "K",
    "L",
    "M",
    "N",
    "O",
    "P",
    "Q",
    "R",
    "S",
    "T",
    "U",
    "V",
    "W",
    "X",
    "Y",
    "Z",
]

symbols = ["!", "@", "#", "$", "%", "&", "/", "(", ")", "=", "?", "*", "+", "-", "_"]

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]

l = None


class MyWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.text1 = QtWidgets.QLabel("Set the length your password and select a method to generate. Done!",
                                     alignment=QtCore.Qt.AlignCenter)
        self.entrada = QtWidgets.QLineEdit()
        self.password = ""
        self.button1 = QtWidgets.QPushButton("With numbers")
        self.button2 = QtWidgets.QPushButton("With letters")
        self.button3 = QtWidgets.QPushButton("With letters and numbers")
        self.button4 = QtWidgets.QPushButton("With letters numbers and symbols")
        self.button5 = QtWidgets.QPushButton("With all")

        self.text = QtWidgets.QLabel("Password",
                                     alignment=QtCore.Qt.AlignCenter)

        self.layout = QtWidgets.QVBoxLayout(self)
        self.layout.addWidget(self.text1)
        self.layout.addWidget(self.entrada)
        self.layout.addWidget(self.text)
        self.layout.addWidget(self.button1)
        self.layout.addWidget(self.button2)
        self.layout.addWidget(self.button3)
        self.layout.addWidget(self.button4)
        self.layout.addWidget(self.button5)

        self.button1.clicked.connect(self.passWithNumbers)
        self.button2.clicked.connect(self.passWithLetters)
        self.button3.clicked.connect(self.passWithLettersAndNumbers)
        self.button4.clicked.connect(self.passWithLettersNumbersAndSymbols)
        self.button5.clicked.connect(self.passWithAll)

    @QtCore.Slot()
    def passWithLetters(self):
            global l
            l = int(self.entrada.text())
            i = random.sample(letters, l)
            p = "".join(i)
            self.text.setText(p)

    @QtCore.Slot()
    def passWithNumbers(self):
            global l
            l = int(self.entrada.text())
            s = 10 ** (l - 1)
            e = (10**l) - 1
            p = str(random.randint(s, e))
            self.text.setText(p)

    @QtCore.Slot()
    def passWithLettersAndNumbers(self):
            global l
            l = int(self.entrada.text())
            i = numbers + letters
            r = random.sample(i, l)
            p = "".join(str(i) for i in r)
            self.text.setText(p)

    @QtCore.Slot()
    def passWithLettersNumbersAndSymbols(self):
            global l
            l = int(self.entrada.text())
            i = numbers + letters + symbols
            r = random.sample(i, l)
            p = "".join(str(i) for i in r)
            self.text.setText(p)

    @QtCore.Slot()
    def passWithAll(self):
            global l
            l = int(self.entrada.text())
            i = numbers + letters + symbols + uppercase
            r = random.sample(i, l)
            p = "".join(str(i) for i in r)
            self.text.setText(p)

if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    widget = MyWidget()
    widget.resize(250, 400)
    widget.show()

    sys.exit(app.exec())