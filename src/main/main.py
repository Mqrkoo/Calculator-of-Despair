from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication, 
    QMainWindow, 
    QVBoxLayout,
    QWidget,
)
from widgets import (
    BtnColor,
    Row,
    CalculatorDisplay,
    ModeSwitchGUI,
    Divider
)

app = QApplication()
mode_btn = ModeSwitchGUI()
line = Divider()
num_display = CalculatorDisplay()
row1 = Row(num_display, ('AC',BtnColor.ORANGE),('DEL',BtnColor.ORANGE), ('.', BtnColor.GRAY), ('x', BtnColor.MARIGOLD))
row2 = Row(num_display, ('7',BtnColor.GRAY),('8',BtnColor.GRAY), ('9', BtnColor.GRAY), ('÷', BtnColor.MARIGOLD))
row3 = Row(num_display, ('4',BtnColor.GRAY),('5',BtnColor.GRAY), ('6', BtnColor.GRAY), ('+', BtnColor.MARIGOLD))
row4 = Row(num_display, ('3',BtnColor.GRAY),('2',BtnColor.GRAY), ('1', BtnColor.GRAY), ('-', BtnColor.MARIGOLD))
row5 = Row(num_display, ('0',BtnColor.GRAY),('(',BtnColor.GRAY), (')', BtnColor.GRAY), ('=', BtnColor.ORANGE))
rows = (row1,row2,row3,row4,row5)

class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        # Window Properties
        self.setWindowTitle("Calculator of Despair")
        self.setFixedSize(380,550)

        # Add Widgets to Main
        vert_layout = QVBoxLayout()
        vert_layout.addLayout(mode_btn)
        vert_layout.addWidget(line)
        vert_layout.addWidget(num_display)
        for row in rows:
            vert_layout.addLayout(row)

        container = QWidget()
        container.setLayout(vert_layout)
        container.setStyleSheet("""background: qlineargradient(x1:0, y1:0, x2:0, y2:1,stop:0 #202020, stop:1 #0a0a0b);""")
        self.setCentralWidget(container)

main = Main()
main.show()
app.exec()

