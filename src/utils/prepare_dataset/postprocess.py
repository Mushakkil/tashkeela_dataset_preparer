import re

from pyarabic.araby_const import TASHKEEL

from utils.str_normalizations.normalizers import (
    remove_specials,
    remove_parenthesis,
)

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
    has_min_discretes(txt)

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

    if not has_discretes(txt):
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

# @TODO
# def in_range(txt: str) -> bool: