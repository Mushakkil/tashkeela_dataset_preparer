import re 

from utils.str_normalizations.normalizers import (
    remove_tags,
    remove_digits,
    remove_bidi_controls,
    NFS_normalization
)
from pyarabic.araby import (
    fix_spaces,
    autocorrect,
)

def preprocess(txt: str) -> str:
    """
    each file is pre-processed.
    @retrun pre-processed text
    """
    if not str.strip(txt):
        return None
    
    procedures = [
        NFS_normalization,
        fix_spaces,
        autocorrect,
        remove_tags,
        remove_digits,
        remove_bidi_controls
    ] 

    for procedure in procedures: 
        txt = procedure(txt)
        if not txt:
            return None

    return txt