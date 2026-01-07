# app/utils.py

def refine_query_by_language(user_query: str, lang: str):
    lang_modifiers = {
        "hi": ["hindi dubbed", "hindi audio", "hindi dubbed movie"],
        "es": ["en español", "doblado español"],
        "fr": ["en français", "doublé"],
        "ur": ["urdu dubbed", "urdu audio"],
        "de": ["auf deutsch", "deutsch synchro", "german audio"],  # <--- Ye line add karein
        "ar": ["مدبلج بالعربية", "باللغة العربية", "arabic dubbed", "arabic audio"] # <--- Arabic add ho gaya
    }
    if lang in lang_modifiers:
        modifiers = " OR ".join([f'"{m}"' for m in lang_modifiers[lang]])
        return f"{user_query} ({modifiers})"
    return user_query