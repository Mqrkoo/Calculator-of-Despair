from PySide6.QtCore import (
    Qt, 
    QObject, 
    Signal, 
    Slot
)
from widgets import Modes
from random import randint, shuffle


class Despair(QObject):
    def __init__(self, screen_res, window, container, mode_gui, display, *btn_rows):
        super().__init__()
        self.resx, self.resy = screen_res
        self.window = window
        self.container = container
        self.main_layout = container.layout()
        self.mode_gui = mode_gui
        self.display = display
        self.btn_rows = btn_rows

        mode_gui.curr_mode.connect(self.mode_handler)
        mode_gui.curr_mode.connect(lambda: self.btn_rows[4].eqbtn_entered.disconnect()) # Reset Behavior Each Cycle
        window.started.connect(self.mode_handler)

    @Slot()
    def mode_handler(self,mode):
        match mode:
            case Modes.COMP:
                """
                Shuffles calculator buttons upon equals button hover.
                """
                def shuffle_buttons():
                    # Shuffle Buttons by Row
                    for row in self.btn_rows:
                        btns = []

                        while row.count():
                            btn = row.takeAt(0).widget()
                            btns.append(btn)

                        shuffle(btns)

                        for btn in btns:
                            row.addWidget(btn)

                    # Shuffle Rows
                    rows = []
                    while self.main_layout.count() > 3:
                        row = self.main_layout.takeAt(3).layout()
                        rows.append(row)

                    shuffle(rows)
                    
                    for row in rows:
                        self.main_layout.addLayout(row)

                self.btn_rows[4].eqbtn_entered.connect(shuffle_buttons)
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

        
