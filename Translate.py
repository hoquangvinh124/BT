from googletrans import Translator
from googletrans import LANGUAGES

def retrieve_languages():
    list_languages = []
    for lang in LANGUAGES.keys():
        list_languages.append(lang)
    return list_languages

async def translate_text(text, dest_language):
    translator = Translator()
    translated = await translator.translate(text, dest=dest_language)
    return translated.text

