from itertools import cycle
from enum import Enum, StrEnum, auto
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QPushButton,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QWidget,
    QFrame,
    QMainWindow
)

class BtnColor(Enum):
    ORANGE = auto()
    MARIGOLD = auto()
    GRAY = auto()

class Modes(StrEnum):
    COMP = auto()
    CMPLX = auto()
    STAT_SD = 'stat/sd'
    EQN = auto()
    BASE_N =  'base-n'
    MATRIX = auto()
    VECTOR = auto()
    TABLE = auto()

class Button(QPushButton):
    entered = Signal()
    def __init__(self, display, text, color):
        super().__init__()
        self.setText(text)
        self.setFixedSize(85,70)
        match color:
            case BtnColor.ORANGE:
                self.setStyleSheet("""
                    QPushButton {background-color: #d5550e;}
                    QPushButton:pressed {background-color: #b22006;}
                """)
            case BtnColor.MARIGOLD:
                self.setStyleSheet("""
                    QPushButton {background-color: #ff8f1a;}
                    QPushButton:pressed {background-color: #ce4a09;}
                """)
            case BtnColor.GRAY:
                self.setStyleSheet("""
                    QPushButton {background-color: #2a2929;}
                    QPushButton:pressed {background-color: #0a0a0a;}
                """)
        self.clicked.connect(lambda: display.change_display(text))

    def enterEvent(self, event):
        if self.underMouse() and self.text() == '=':
            self.entered.emit()
        super().enterEvent(event)
    
class Divider(QFrame):
    def __init__(self):
        super().__init__()
        self.setFrameShape(QFrame.Shape.HLine)
    
class CalculatorDisplay(QWidget):
    def __init__(self, mode_switch_gui):
        super().__init__()
        self.mode_switch_gui = mode_switch_gui
        self.setFixedSize(360, 150)
        self.setStyleSheet("""background-color: transparent""")

        self.label = QLabel('0')
        self.label.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.label.setStyleSheet("""
            font-size : 32pt;
            font-family: 'Segoe UI';
            color: white;
            background-color: transparent
        """)

        layout = QHBoxLayout()
        layout.addWidget(self.label)
        self.setLayout(layout)

    def change_display(self, text:str):
        curr_text = self.label.text()
        match text:
            case 'AC':
                self.label.setText('0')
            case 'DEL':
                if len(curr_text) == 1:
                    self.label.setText('0')
                elif curr_text != '0':
                    self.label.setText(curr_text[:-1])
            case '+' | '-' | 'x' | '÷' | '.':
                if curr_text[-1] in ('+','-' ,'x', '÷', '.'):
                    self.label.setText(curr_text[:-1] + text)
                else:
                    self.label.setText(curr_text + text)
            case '=':
                self.mode_switch_gui.change_curr_mode('oops')
            case _:
                if curr_text != '0':
                    self.label.setText(curr_text + text)
                else:
                    self.label.setText(text)

class Container(QWidget):
    def __init__(self, *items):
        super().__init__()
        layout = QVBoxLayout()
        for item in items:
            if isinstance(item, QWidget):
                layout.addWidget(item)
            elif isinstance(item, QHBoxLayout):
                layout.addLayout(item)
        self.setLayout(layout)

class ModeSwitchGUI(QHBoxLayout):
    curr_mode = Signal(str)
    def __init__(self):
        super().__init__()

        # Label
        mode_cycle = cycle(Modes)
        mode_display = QLabel(next(mode_cycle).upper())
        mode_display.setStyleSheet("""background-color: transparent""")

        # Button
        mode_btn = QPushButton('MODE')
        mode_btn.setFixedSize(65,30)
        mode_btn.clicked.connect(lambda: mode_display.setText(next(mode_cycle).upper()))
        mode_btn.clicked.connect(lambda: self.curr_mode.emit(mode_display.text().lower()))
        mode_btn.setStyleSheet("""
            QPushButton {background-color: #d5550e; border-radius: 15;}
            QPushButton:pressed {background-color: #b22006;}
        """)

        self.addWidget(mode_btn)
        self.addWidget(mode_display)
        self.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.setSpacing(10)
        self.mode_display = mode_display

    def change_curr_mode(self,text):
        self.mode_display.setText(text)
        self.curr_mode.emit(self.mode_display.text().lower())

class Row(QHBoxLayout):
    eqbtn_entered = Signal()
    def __init__(self, display, *btns):
        super().__init__()
        for txt, color in btns:
            if txt != '=':
                self.addWidget(Button(display, txt, color))
            else:
                equal_button = Button(display, txt, color)
                self.addWidget(equal_button)
                equal_button.entered.connect(lambda: self.eqbtn_entered.emit())

        self.setAlignment(Qt.AlignmentFlag.AlignHCenter)

class MainWindow(QMainWindow):
    entered = Signal()
    started = Signal(str)

    def __init__(self, container, mode_gui):
        super().__init__()
        self._hovering = False
        self.setWindowTitle("Calculator of Despair")
        self.setStyleSheet("""background: qlineargradient(x1:0, y1:0, x2:0, y2:1,stop:0 #202020, stop:1 #0a0a0b);""")
        self.setFixedSize(380,550)
        self.setCentralWidget(container)
        self.mode_gui = mode_gui

    def enterEvent(self, event):
        if self.underMouse():
            self.entered.emit()
        super().enterEvent(event)

    def leaveEvent(self, event):
        super().leaveEvent(event)

    def showEvent(self, event):
        startup_mode = self.mode_gui.itemAt(1).widget().text()
        self.started.emit(startup_mode.lower())
        super().showEvent(event)
