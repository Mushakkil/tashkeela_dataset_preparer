import re

from pyarabic.araby_const import TASHKEEL

from utils.str_normalizations.normalizers import (
    remove_specials,
    remove_parenthesis,
)

# Define a range in which each sentance will be measured aginst
DEF_RANGE_MAX = 40
DEF_RANGE_MIN = 5

# maximum allowed ratio of bare words
BARE_WORD_RATIO_THRESHOLD = 0.3

def postprocess(txt: str) -> str:
    """
    Each sentance is post-processed after splitting.
    Remove special chars, parenthesis, and stripped from white space 
    @retrun post-processed sentance
    """

    if not is_valid_sentance(txt):
        return None

    procedures = [
        remove_specials,
        remove_parenthesis,
        lambda x: re.sub(r"\s+", " ", x),
        str.strip,
    ] 

    for procedure in procedures:
        txt = procedure(txt)

        if not txt:
            return None

    return txt


def has_discretes(txt: str) -> str:
    """
    Ensure only lines with discretes to exist
    """
        
    pattern = re.compile(
        "[" + re.escape("".join(TASHKEEL)) + "]",
        re.UNICODE
    )

    return pattern.search(txt)


def is_valid_sentance(txt: str) -> bool:
    if not txt or not txt.strip():
        return False

    if not has_discretes(txt) or not \
        in_range(txt) or not \
        has_acceptable_bare_word_ratio(txt):
        return False

    return has_min_discretes(txt)
    

def has_min_discretes(txt: str) -> bool:
    """
    Ensure that each sentance has least 2
    tashkeel/discretes characters per word on average.
    """
    words = txt.split()
    discretes_count = int()
    for word in words:
        discretes_count += sum(char in TASHKEEL for char in word)

    return (discretes_count / len(words)) >= 2.2 # ! Experimental??


def has_acceptable_bare_word_ratio(segment_text: str) -> bool:
    """
    checks whether enough Arabic words in a text segment contain Tashkeel (diacritics).
    """
    real_words = [w for w in segment_text.split() if any(is_arabic_letter(ch) for ch in w)]
    if not real_words:
        return False
    n_bare = sum(1 for w in real_words if not any(ch in TASHKEEL for ch in w))
    return (n_bare / len(real_words)) <= BARE_WORD_RATIO_THRESHOLD


def is_arabic_letter(ch: str) -> bool:
    return "؀" <= ch <= "ۿ" and ch.isalpha() and ch not in TASHKEEL


def in_range(txt: str | list) -> bool:
    if isinstance(txt, str):
        txt = txt.split()
    
    return DEF_RANGE_MIN <= len(txt) <= DEF_RANGE_MAX