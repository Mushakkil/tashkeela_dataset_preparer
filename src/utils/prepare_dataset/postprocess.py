import re

from pyarabic.araby_const import (
    TASHKEEL,
    TANWIN
)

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

    if not txt:
        return None
        
    if not str.strip(txt):
        return None

    if not has_discretes(txt):
        return None
    
    procedures = [
        remove_specials,
        remove_parenthesis,
        lambda x: re.sub(r'\s+', ' ', x),
        lambda x: str(x).strip(),
    ] 

    for procedure in procedures: 
        txt = procedure(txt)

    return txt


def has_discretes(txt: str) -> str:
    """
    Ensure only lines with discretes to exist
    """
    
    if not txt:
        return None

    pattern = re.compile(
        "[" + re.escape("".join(TASHKEEL + TANWIN)) + "]",
        re.UNICODE
    )

    return pattern.search(txt)