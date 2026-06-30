
import sys
import re

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QTextEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QFrame,
    QSizePolicy
)

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor


class ScannerGUI(QWidget):

    def __init__(self):
        super().__init__()

        # ====================================
        # WINDOW
        # ====================================
        self.setWindowTitle("SCANNER-X | Lexical Analyzer")

        # تكبير الويندوز
        self.setGeometry(100, 30, 1450, 950)

        # ====================================
        # STYLE
        # ====================================
        self.setStyleSheet("""
            QWidget {
                background-color: #0f172a;
                color: white;
                font-family: Segoe UI;
            }

            QLabel#title {
                font-size: 42px;
                font-weight: bold;
                color: #2563eb;
                margin-bottom: 5px;
            }

            QLabel#subtitle {
                font-size: 18px;
                color: #cbd5e1;
                margin-bottom: 15px;
            }

            QTextEdit {
                background-color: #111827;
                border: 2px solid #3b82f6;
                border-radius: 15px;
                padding: 15px;
                font-size: 18px;
                color: white;

                /* تصغير مكان الإدخال */
                min-height: 100px;
                max-height: 130px;
            }

            QPushButton {
                background-color: #38bdf8;
                color: black;
                border-radius: 14px;
                padding: 14px;
                font-size: 18px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #0ea5e9;
            }

            QFrame {
                background-color: #111827;
                border-radius: 20px;
                padding: 15px;
            }

            QTableWidget {
                background-color: #1e293b;
                color: white;
                border-radius: 15px;
                font-size: 18px;
                gridline-color: #334155;
            }

            QTableWidget::item {
                padding: 12px;
            }
        """)

        # ====================================
        # MAIN LAYOUT
        # ====================================
        main_layout = QVBoxLayout()

        # ====================================
        # TITLE
        # ====================================
        title = QLabel("SCANNER-X")

        title.setObjectName("title")

        title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        subtitle = QLabel(
            "Modern Lexical Analyzer | Compiler Project"
        )

        subtitle.setObjectName("subtitle")

        subtitle.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # ====================================
        # CONTAINER
        # ====================================
        container = QFrame()

        container_layout = QVBoxLayout()

        # ====================================
        # INPUT AREA
        # ====================================
        self.code_input = QTextEdit()

        self.code_input.setPlaceholderText(
            "Enter source code here..."
        )

        # ====================================
        # BUTTONS
        # ====================================
        buttons_layout = QHBoxLayout()

        self.analyze_btn = QPushButton(
            "Analyze Tokens"
        )

        self.analyze_btn.clicked.connect(
            self.scan_code
        )

        self.clear_btn = QPushButton(
            "Clear"
        )

        self.clear_btn.clicked.connect(
            self.clear_all
        )

        buttons_layout.addWidget(
            self.analyze_btn
        )

        buttons_layout.addWidget(
            self.clear_btn
        )

        # ====================================
        # TABLE
        # ====================================
        self.table = QTableWidget()

        self.table.setColumnCount(2)

        self.table.setHorizontalHeaderLabels([
            "Token",
            "Token Type"
        ])

        # الهيدر
        header = self.table.horizontalHeader()

        header.setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        header.setFixedHeight(65)

        header.setStyleSheet("""
            QHeaderView::section {
                background-color: #38bdf8;
                color: black;
                font-size: 20px;
                font-weight: bold;
                border: none;
            }
        """)

        # تكبير الصفوف
        self.table.verticalHeader().setDefaultSectionSize(
            55
        )

        # إخفاء أرقام الصفوف
        self.table.verticalHeader().setVisible(False)

        # السماح بالسكرول
        self.table.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )

        # الجدول يتمدد وياخد باقي الشاشة
        self.table.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        # مهم جدا عشان الجدول ياخد مساحة أكبر
        container_layout.setStretch(0, 1)  # input
        container_layout.setStretch(1, 0)  # buttons
        container_layout.setStretch(2, 5)  # table

        # ====================================
        # ADD WIDGETS
        # ====================================
        container_layout.addWidget(
            self.code_input
        )

        container_layout.addLayout(
            buttons_layout
        )

        container_layout.addWidget(
            self.table
        )

        container.setLayout(
            container_layout
        )

        main_layout.addWidget(title)

        main_layout.addWidget(subtitle)

        main_layout.addWidget(container)

        self.setLayout(main_layout)

    # ====================================
    # ADD TOKEN
    # ====================================
    def add_token(self, token, token_type):

        row = self.table.rowCount()

        self.table.insertRow(row)

        token_item = QTableWidgetItem(token)

        type_item = QTableWidgetItem(
            token_type
        )

        # توسيط الكلام
        token_item.setTextAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        type_item.setTextAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # ألوان التوكينز
        if token_type == "Keyword":

            token_item.setForeground(
                QColor("cyan")
            )

        elif token_type == "Operator":

            token_item.setForeground(
                QColor("yellow")
            )

        elif token_type == "Special Character":

            token_item.setForeground(
                QColor("magenta")
            )

        elif (
            token_type == "Numeric Constant"
            or token_type == "Decimal Number"
        ):

            token_item.setForeground(
                QColor("lightgreen")
            )

        elif token_type == "Identifier":

            token_item.setForeground(
                QColor("white")
            )

        elif token_type == "Unknown":

            token_item.setForeground(
                QColor("red")
            )

        self.table.setItem(
            row,
            0,
            token_item
        )

        self.table.setItem(
            row,
            1,
            type_item
        )

    # ====================================
    # SCAN FUNCTION
    # ====================================
    def scan_code(self):

        self.table.setRowCount(0)

        code = self.code_input.toPlainText()

        # ====================================
        # KEYWORDS
        # ====================================
        keywords = {
            "if",
            "else",
            "while",
            "for",
            "int",
            "float",
            "double",
            "char",
            "void",
            "return",
            "break",
            "continue",
            "switch",
            "case"
        }

        # ====================================
        # OPERATORS
        # ====================================
        operators = {
            "+",
            "-",
            "*",
            "/",
            "%",
            "=",
            "==",
            "!=",
            ">",
            "<",
            ">=",
            "<="
        }

        # ====================================
        # SPECIAL CHARACTERS
        # ====================================
        special = {
            ";",
            ",",
            "(",
            ")",
            "{",
            "}",
            "[",
            "]",
            "."
        }

        i = 0

        while i < len(code):

            ch = code[i]

            # ====================================
            # IGNORE SPACES
            # ====================================
            if ch.isspace():

                i += 1
                continue

            # ====================================
            # IDENTIFIER / KEYWORD
            # ====================================
            if ch.isalpha() or ch == "_":

                word = ""

                while (
                    i < len(code)
                    and
                    (
                        code[i].isalnum()
                        or code[i] == "_"
                    )
                ):

                    word += code[i]
                    i += 1

                if word.lower() in keywords:

                    self.add_token(
                        word,
                        "Keyword"
                    )

                else:

                    self.add_token(
                        word,
                        "Identifier"
                    )

            # ====================================
            # NUMBERS
            # ====================================
            elif ch.isdigit():

                start = i

                while (
                    i < len(code)
                    and
                    (
                        code[i].isdigit()
                        or code[i] == '.'
                        or code[i].lower() == 'e'
                        or code[i] == '+'
                        or code[i] == '-'
                    )
                ):

                    i += 1

                token = code[start:i]

                # scientific notation
                if re.fullmatch(
                    r'\d+(\.\d+)?e[-+]?\d+',
                    token,
                    re.IGNORECASE
                ):

                    self.add_token(
                        token,
                        "Numeric Constant"
                    )

                # multiple dots
                elif token.count('.') > 1:

                    parts = token.split('.')

                    for index, part in enumerate(parts):

                        if part != "":

                            self.add_token(
                                part,
                                "Numeric Constant"
                            )

                        if index != len(parts) - 1:

                            self.add_token(
                                ".",
                                "Special Character"
                            )

                # decimal number
                elif re.fullmatch(
                    r'\d+\.\d+',
                    token
                ):

                    self.add_token(
                        token,
                        "Decimal Number"
                    )

                # integer
                elif re.fullmatch(
                    r'\d+',
                    token
                ):

                    self.add_token(
                        token,
                        "Numeric Constant"
                    )

                else:

                    self.add_token(
                        token,
                        "Unknown"
                    )

            # ====================================
            # DOUBLE OPERATORS
            # ====================================
            elif (
                i + 1 < len(code)
                and
                code[i:i+2] in {
                    "==",
                    "!=",
                    ">=",
                    "<="
                }
            ):

                self.add_token(
                    code[i:i+2],
                    "Operator"
                )

                i += 2

            # ====================================
            # SINGLE OPERATORS
            # ====================================
            elif ch in operators:

                self.add_token(
                    ch,
                    "Operator"
                )

                i += 1

            # ====================================
            # SPECIAL CHARACTERS
            # ====================================
            elif ch in special:

                self.add_token(
                    ch,
                    "Special Character"
                )

                i += 1

            # ====================================
            # UNKNOWN
            # ====================================
            else:

                self.add_token(
                    ch,
                    "Unknown"
                )

                i += 1

    # ====================================
    # CLEAR
    # ====================================
    def clear_all(self):

        self.code_input.clear()

        self.table.setRowCount(0)


# ====================================
# RUN APPLICATION
# ====================================
app = QApplication(sys.argv)

window = ScannerGUI()

window.show()

sys.exit(app.exec())