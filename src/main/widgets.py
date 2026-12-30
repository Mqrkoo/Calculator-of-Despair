from itertools import cycle
from enum import Enum, StrEnum, auto
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QPushButton,
    QHBoxLayout,
    QLabel,
    QWidget,
    QFrame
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

class ModeSwitchGUI(QHBoxLayout):
    def __init__(self):
        super().__init__()
        self.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.setSpacing(10)

        # Label
        mode_cycle = cycle(Modes)
        mode_display = QLabel(next(mode_cycle).upper())
        mode_display.setStyleSheet("""background-color: transparent""")

        # Button
        mode_btn = QPushButton('MODE')
        mode_btn.setFixedSize(65,30)
        mode_btn.setStyleSheet("""
            QPushButton {background-color: #d5550e; border-radius: 15;}
            QPushButton:pressed {background-color: #b22006;}
        """)
        mode_btn.clicked.connect(lambda: mode_display.setText(next(mode_cycle).upper()))

        self.addWidget(mode_btn)
        self.addWidget(mode_display)


class CalculatorDisplay(QWidget):
    def __init__(self):
        super().__init__()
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
                pass
            case _:

                if curr_text != '0':
                    self.label.setText(curr_text + text)
                else:
                    self.label.setText(text)

class Row(QHBoxLayout):
    def __init__(self, display, *btns):
        super().__init__()
        self.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        for txt, color in btns:
            self.addWidget(Button(display, txt, color))

class Divider(QFrame):
    def __init__(self):
        super().__init__()
        self.setFrameShape(QFrame.Shape.HLine)
        self.setFixedHeight(10)