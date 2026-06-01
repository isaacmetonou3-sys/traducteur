import sys
from PySide6.QtWidgets import (
QApplication,
QWidget,
QTextEdit,
QVBoxLayout,
QHBoxLayout,
QLabel,
QComboBox,
QPushButton
)
from PySide6.QtCore import Qt, QTimer


from translator import (
    translate_text,
    LANGUAGE_CODES,
    speak_text
)
from styles import STYLE


class TranslatorWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("ISAAC TRANSLATE")
        self.setMinimumSize(700, 500)

        self.timer = QTimer()
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.perform_translation)

        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout()

        title = QLabel("ISAAC TRANSLATE")
        title.setAlignment(Qt.AlignCenter)
        title.setObjectName("title")

        main_layout.addWidget(title)

        controls = QHBoxLayout()

        self.source_lang = QComboBox()
        self.target_lang = QComboBox()

        
        buttons_layout = QHBoxLayout()

        listen_input = QPushButton("ecouter Input")
        listen_output = QPushButton("ecouter Translation")

        listen_input.clicked.connect(
        lambda: speak_text(
        self.input_text.toPlainText()
        )
        )

        listen_output.clicked.connect(
        lambda: speak_text(
        self.output_text.toPlainText()
        )
        )

        buttons_layout.addWidget(listen_input)
        buttons_layout.addWidget(listen_output)

        main_layout.addLayout(buttons_layout)


        languages = list(LANGUAGE_CODES.keys())

        self.source_lang.addItems(languages)
        self.target_lang.addItems(languages)

        self.source_lang.setCurrentText("Francais")
        self.target_lang.setCurrentText("Anglais")

        swap_button = QPushButton("⇄")
        swap_button.clicked.connect(self.swap_languages)

        controls.addWidget(QLabel("Choisir"))
        controls.addWidget(self.source_lang)
        controls.addWidget(swap_button)
        controls.addWidget(QLabel("choisir"))
        controls.addWidget(self.target_lang)

        main_layout.addLayout(controls)

        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText("ecrivez ici.......")

        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setPlaceholderText("la traduction apparaitra ici...")

        self.input_text.textChanged.connect(self.schedule_translation)

        main_layout.addWidget(self.input_text)
        main_layout.addWidget(self.output_text)

        self.setLayout(main_layout)

        self.setStyleSheet(STYLE)

    def schedule_translation(self):
        self.timer.start(500)

    def perform_translation(self):
        text = self.input_text.toPlainText().strip()

        if not text:
            self.output_text.clear()
            return

        source = LANGUAGE_CODES[self.source_lang.currentText()]
        target = LANGUAGE_CODES[self.target_lang.currentText()]

        translated = translate_text(text, source, target)

        self.output_text.setPlainText(translated)

    def swap_languages(self):
        source = self.source_lang.currentText()
        target = self.target_lang.currentText()

        self.source_lang.setCurrentText(target)
        self.target_lang.setCurrentText(source)

        current_input = self.input_text.toPlainText()
        current_output = self.output_text.toPlainText()

        self.input_text.setPlainText(current_output)
        self.output_text.setPlainText(current_input)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = TranslatorWindow()
    window.show()

    sys.exit(app.exec())