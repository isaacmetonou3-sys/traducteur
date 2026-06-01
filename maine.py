import sys
import pyttsx3
from PySide6.QtWidgets import (
    QApplication, QWidget, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QLabel, QComboBox, QPushButton
)
from PySide6.QtCore import Qt, QTimer
from translator import LANGUAGE_CODES, traduire_texte
from styles import le_style

engine = pyttsx3.init()

class Interface(QWidget): 
    def __init__(self):
        super().__init__()
        self.setup()
        self.connecter_bouton()
        self.resize(400, 400)
        self.setWindowTitle("TRANSLATE")
        self.engine = pyttsx3.init()

        
        self.timer_traduction = QTimer()
        
        self.timer_traduction.timeout.connect(self.lancer_traduction)

        app.setStyleSheet(le_style)



    def setup(self):
        layout_principal = QVBoxLayout(self)
        layout_haut = QHBoxLayout()
        layout_bas = QHBoxLayout()

        titre = QLabel("APP DE TRADUCTION")
        titre.setAlignment(Qt.AlignCenter)
    
        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText("Tapez le texte ici...")
        self.output_text = QTextEdit()
        self.output_text.setPlaceholderText("La traduction s'affichera ici...")
        self.output_text.setReadOnly(True)
        self.combo_depart = QComboBox()
        self.combo_arrivee = QComboBox()
        
        
        langues = list(LANGUAGE_CODES.keys())
        self.combo_depart.addItems(langues)
        self.combo_arrivee.addItems(langues)
        
        self.combo_depart.setCurrentText("Francais")
        self.combo_arrivee.setCurrentText("Anglais")

        self.bouton_ecouter_depart = QPushButton("ECOUTER")
        self.bouton_ecouter_arrivee = QPushButton("ECOUTER")

        
        layout_haut.addWidget(self.combo_depart)
        layout_haut.addWidget(self.bouton_ecouter_depart)

        
        layout_bas.addWidget(self.combo_arrivee)
        layout_bas.addWidget(self.bouton_ecouter_arrivee)

        
        layout_principal.addWidget(titre)
        layout_principal.addLayout(layout_haut)
        layout_principal.addWidget(self.input_text)
        layout_principal.addLayout(layout_bas)
        layout_principal.addWidget(self.output_text)

    def connecter_bouton(self):
        
        self.input_text.textChanged.connect(self.gerer_changement_texte)
        
        
        self.combo_depart.currentTextChanged.connect(self.lancer_traduction)
        self.combo_arrivee.currentTextChanged.connect(self.lancer_traduction)
        
        self.bouton_ecouter_depart.clicked.connect(self.ecoute_depart)
        self.bouton_ecouter_arrivee.clicked.connect(self.ecoute_arrivee)

    def gerer_changement_texte(self):
        
        self.timer_traduction.start(100)

    def lancer_traduction(self):
        texte = self.input_text.toPlainText()
        langue_src = self.combo_depart.currentText()
        langue_dest = self.combo_arrivee.currentText()
        
        
        resultat = traduire_texte(texte, langue_src, langue_dest)
        self.output_text.setText(resultat)

    def ecoute_depart(self):
        texte = self.input_text.toPlainText()

        if texte:
            try:
                engine.say(texte)
                engine.runAndWait()
            except:
                ValueError
    def ecoute_arrivee(self):
        texte = self.output_text.toPlainText()

        if texte:
            engine.say(texte)
            engine.runAndWait()

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = Interface()
    window.show()
    sys.exit(app.exec())
