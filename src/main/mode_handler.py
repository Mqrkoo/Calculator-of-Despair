from PySide6.QtCore import (
    Qt, 
    QObject, 
    Signal, 
    Slot
)
from widgets import Modes
from random import randint


class Despair(QObject):
    def __init__(self, screen_res, window, container, mode_gui, display, *btn_rows):
        super().__init__()
        self.resx, self.resy = screen_res
        self.window = window
        self.container = container
        self.mode_gui = mode_gui
        self.display = display
        self.btn_rows = btn_rows

        mode_gui.curr_mode.connect(self.mode_handler)
        window.started.connect(self.mode_handler)

    @Slot()
    def mode_handler(self,mode):
        match mode:
            case Modes.COMP:
                """
                Shuffles calculator buttons upon equals button hover.
                """
                br1,br2,br3,br4,br5 = self.btn_rows
                layout = self.container.layout()

                for idx in range(3,layout.count()):
                    row = layout.itemAt(idx)
                
            case Modes.CMPLX:
                pass
            case Modes.STAT_SD:
                pass
            case Modes.EQN:
                pass
            case Modes.BASE_N:
                pass
            case Modes.MATRIX:
                pass
            case Modes.VECTOR:
                pass
            case Modes.TABLE:
                pass
            case 'oops':
                """
                Shakes window radically when mouse enters.
                """

                def discombobulate():
                    try:
                        wx = self.resx-380
                        wy = self.resy-550
                        self.window.move(randint(0,wx), randint(0,wy))
                        if self.window.underMouse():
                            discombobulate()
                    except RecursionError:
                        display_message = ('uninstall', '?', 'skill issue', 'dumba$$')
                        self.display.label.setText(display_message[randint(0, len(display_message)-1)])

                self.window.entered.connect(discombobulate)
                discombobulate()

        
