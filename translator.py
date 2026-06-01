from deep_translator import GoogleTranslator

LANGUAGE_CODES = {
    "Detection de Langue": "hi",
    "Anglais": "en",
    "Francais": "fr",
    "Espagnol": "es",
    "Allemand": "de",
    "Italien": "it",
    "Portuguaise": "pt",
    "Arabe": "ar",
    "Chinoise": "zh-CN",
    "Japonaise": "ja",
    "Koree": "ko",
    "Russie": "ru",
    "Turke": "tr",
    "Dutch": "nl"
}

def traduire_texte(texte, langue_source, langue_cible):
    """Traduit le texte entre deux langues en utilisant leurs codes."""
    if not texte.strip():
        return ""
    try:
        src = LANGUAGE_CODES.get(langue_source)
        dest = LANGUAGE_CODES.get(langue_cible)
        
        traducteur = GoogleTranslator(source=src, target=dest)
        return traducteur.translate(texte)
    except Exception as e:
        return f"Erreur de traduction : {str(e)}"

   
    
    