le_style = """
            QMainWindow {
                background-color: #0098ff;
            }
            QPushButton {
                background-color: #007acc;
                color: white;
                border-radius: 5px;
                padding: 8px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #0098ff;
            }
            QComboBox {
                background-color: #333333;
                color: #ffffff;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px 10px;
                font-size: 14px;
                min-width: 6em;
            }

            QComboBox:hover {
                border: 1px solid #007acc; /* Bordure bleue au survol */
            }

            /* 2. Le bouton qui contient la flèche */
            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 25px;
                border-left-width: 0px; /* Supprime la ligne de séparation */
            }

            /* 3. La flèche elle-même (dessinée en CSS) */
            QComboBox::down-arrow {
                image: none; /* Désactive l'icône par défaut */
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid #ffffff; /* Crée un triangle blanc */
                margin-top: 2px;
            }
            
            QComboBox::down-arrow:on { /* Quand le menu est ouvert */
                top: 1px;
            }

            /* 4. Le menu déroulant (la liste) */
            QComboBox QAbstractItemView {
                background-color: #2b2b2b;
                color: #ffffff;
                border: 1px solid #555555;
                selection-background-color: #007acc; /* Couleur de survol des éléments */
                selection-color: white;
                outline: 0px; /* Supprime la bordure en pointillés */
            }
           """
