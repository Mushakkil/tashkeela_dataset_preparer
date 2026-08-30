import re
import regex
import unicodedata
from pyarabic.araby import strip_diacritics

def remove_tags(txt: str) -> str:
    tags_pattern = r"<.*?>"
    return re.sub(pattern=tags_pattern, repl="", string=txt)

def remove_digits(txt: str) -> str:
    digits_pattern = r"\d+"
    return re.sub(pattern=digits_pattern, repl="", string=txt)

def remove_specials(txt: str) -> str:
    specials_pattern = r"[-\"\'#/@;؛:_<>{}`﴾﴿﵈﵄ﷺ﷿﵇﷽¬﷾ے+=~&*|\(\)\[\]«»%.!?,،a-zA-Z0-9٠-٩]+"
    return re.sub(pattern=specials_pattern, repl="", string=txt)

def remove_parenthesis(txt: str) -> str:
    parenthesis_pattern = regex.compile(r"\((?:[^()]++|(?R))*\)")
    return parenthesis_pattern.sub("", txt)

def remove_bidi_controls(txt: str) -> str:
    return re.sub(r'[\u061C\u200E\u200F\u202A-\u202E\u2066-\u2069]', '', txt)

def normalize_filename(path: str) -> str:
    return strip_diacritics(re.sub(r"\W+", "_", str(path)))

def NFS_normalization(txt: str) -> str:
    return unicodedata.normalize("NFC", text)