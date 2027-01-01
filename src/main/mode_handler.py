from random import randint
from PySide6.QtCore import (
    Qt, 
    QObject, 
    Signal, 
    Slot
)
from PySide6.QtWidgets import (
    QApplication, 
    QMainWindow,
    QHBoxLayout,
    QVBoxLayout,
    QWidget,
)

class Despair(QObject):
    def __init__(self, window, mode_gui, display, *btn_rows):
        super().__init__()
        self.mode_gui = mode_gui
        self.display = display
        self.btn_rows = btn_rows
        mode_gui.curr_mode.connect(self.mode_handler)

    @Slot()
    def mode_handler(self,mode):
        match mode:
            case 'COMP':
                pass

        
