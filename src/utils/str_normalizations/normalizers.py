import re
import regex
import unicodedata
from itertools import chain

from pyarabic.araby import strip_diacritics

from . import consts

ALL_DISALLWOED_CHARS = "".join(chain.from_iterable(consts.DISALLWOED_CHARS))
ALL_DIGITS = rf"[{consts.ASCII_DIGITS_RANGE}{consts.ARABIC_DIGITS_RANGE}]"

def remove_tags(txt: str) -> str:
    tags_pattern = r"<.*?>"
    return re.sub(pattern=tags_pattern, repl="", string=txt)

def remove_digits(txt: str) -> str:
    return re.sub(pattern=ALL_DIGITS, repl="", string=txt)

def remove_specials(txt: str) -> str:
    disallwoed_pattern = re.compile(f"[{re.escape(ALL_DISALLWOED_CHARS)}]")
    return re.sub(pattern=disallwoed_pattern, repl="", string=txt)

def remove_parenthesis(txt: str) -> str:
    """"Recursively remove all parenthesis"""
    parenthesis_pattern = regex.compile(r"\((?:[^()]++|(?R))*\)")
    return parenthesis_pattern.sub("", txt)

def remove_bidi_controls(txt: str) -> str:
    BC = "".join(chain.from_iterable(consts.DISALLWOED_CHARS))
    bidi_control_pattern = rf"[{BC}]"
    return re.sub(bidi_control_pattern, "", txt)

def normalize_filename(path: str) -> str:
    return strip_diacritics(re.sub(r"\W+", "_", str(path)))

def NFS_normalization(txt: str) -> str:
    return unicodedata.normalize("NFC", txt)