from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication, 
    QMainWindow, 
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QWidget
)

# Initialize App
app = QApplication()

class NumDisplay(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedSize(383.5, 150)

        self.label = QLabel('0')
        

        layout = QHBoxLayout()
        layout.addWidget(self.label)
        self.setLayout(layout)

    def change_display(self, text:str):
        self.label.setText(text)

class Button(QPushButton):
    def __init__(self, text):
        super().__init__()
        self.setText(text)
        self.setFixedSize(80,60)

class Row(QHBoxLayout):
    def __init__(self, *btns):
        super().__init__()
        for btn in btns:
            self.addWidget(Button(btn))

class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        # Window Properties
        self.setWindowTitle("Calculator of Despair")
        self.setFixedSize(400,550)

        # Display Properties
        num_display = NumDisplay()

        # Button Properties
        row1 = Row('AC','DEL', '.', '÷')
        row2 = Row('7',  '8',  '9', 'x')
        row3 = Row('4',  '5',  '6', '+')
        row4 = Row('1',  '2',  '3', '-')
        row5 = Row('0',  '(',  ')', '=')
        rows = (row1,row2,row3,row4,row5)

        # Add Widgets to Main
        vert_layout = QVBoxLayout()
        vert_layout.addWidget(num_display)
        for row in rows:
            vert_layout.addLayout(row)

        container = QWidget()
        container.setLayout(vert_layout)
        self.setCentralWidget(container)

main = Main()
main.show()
app.exec()

