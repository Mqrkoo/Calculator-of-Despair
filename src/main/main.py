from mode_handler import Despair
from PySide6.QtWidgets import (
    QApplication, 
    QMainWindow,
    QHBoxLayout,
    QVBoxLayout,
    QWidget,
)
from widgets import (
    BtnColor,
    CalculatorDisplay,
    Container,
    Divider,
    MainWindow,
    ModeSwitchGUI,
    Row
)

app = QApplication()
screen_resx, screen_resy = app.primaryScreen().size().toTuple()

mode_gui = ModeSwitchGUI()

line = Divider()

num_display = CalculatorDisplay(mode_gui)

btn_row1 = Row(num_display, ('AC',BtnColor.ORANGE),('DEL',BtnColor.ORANGE), ('.', BtnColor.GRAY), ('x', BtnColor.MARIGOLD))
btn_row2 = Row(num_display, ('7',BtnColor.GRAY),('8',BtnColor.GRAY), ('9', BtnColor.GRAY), ('÷', BtnColor.MARIGOLD))
btn_row3 = Row(num_display, ('4',BtnColor.GRAY),('5',BtnColor.GRAY), ('6', BtnColor.GRAY), ('+', BtnColor.MARIGOLD))
btn_row4 = Row(num_display, ('3',BtnColor.GRAY),('2',BtnColor.GRAY), ('1', BtnColor.GRAY), ('-', BtnColor.MARIGOLD))
btn_row5 = Row(num_display, ('0',BtnColor.GRAY),('(',BtnColor.GRAY), (')', BtnColor.GRAY), ('=', BtnColor.ORANGE))

main_container = Container(mode_gui, line, num_display, btn_row1, btn_row2, btn_row3, btn_row4, btn_row5)
window = MainWindow(main_container)
engine = Despair(window, mode_gui, num_display, btn_row1, btn_row2, btn_row3, btn_row4, btn_row5)

window.show()
app.exec()


