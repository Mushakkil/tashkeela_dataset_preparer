ARABIC_SCRIPT_SPECIALS = [
    "\uF541",  # ﵁
    "\uFDEF",  # ﷿
    "\uF507",  # ﵇
    "\uF500",  # ﵀
    "\uF504",  # ﵄
    "\uF502",  # ﵂
    "\uF50A",  # ﵊
    "\uF50E",  # ﵎
    "\uF503",  # ﵃
    "\uFDFE",  # ﷾
    "\uF50C",  # ﵌
    "\uF509",  # ﵉
    "\uF50F",  # ﵏
    "\uFDFB",  # ﷻ
    "\uF50D",  # ﵍
    "\uF505",  # ﵅
    "\uF548",  # ﵈
    "\uFDFA",  # ﷺ
    "\uFDFD",  # ﷽
    "\uFD3E",  # ﴾
    "\uFD3F",  # ﴿
    "\u06D2",  # ے  ARABIC LETTER YEH BARREE
]


UNICODE_SYMBOLS = [
    "\u00AC",  # ¬  NOT SIGN
    "\u2998",  # ⦘  Z NOTATION RIGHT IMAGE BRACKET
    "\u2997",  # ⦗  Z NOTATION LEFT IMAGE BRACKET
    "\u00B0",  # °  DEGREE SIGN
    "\u25FC",  # ◼  BLACK MEDIUM SQUARE
    "\u00A6",  # ¦  BROKEN BAR
    "\u0024",  # $  DOLLAR SIGN
    "\u25A1",  # □  WHITE SQUARE
    "\u00B6",  # ¶  PILCROW SIGN
    "\u00E8",  # è
    "\u00E9",  # é
    "\u0152",  # Œ
]


PUNCTUATION_CHARS = [
    "\u201E",  # „  DOUBLE LOW-9 QUOTATION MARK
    "\u2044",  # ⁄  FRACTION SLASH
    "\u2019",  # ’  RIGHT SINGLE QUOTATION MARK
    "\u2018",  # ‘  LEFT SINGLE QUOTATION MARK
    "\u2022",  # •  BULLET
    "\u005C",  # \  REVERSE SOLIDUS
    "\u201C",  # “  LEFT DOUBLE QUOTATION MARK
    "\u201D",  # ”  RIGHT DOUBLE QUOTATION MARK
    "\u2026",  # …  HORIZONTAL ELLIPSIS
    "\u2013",  # –  EN DASH
    "\u00B7",  # ·  MIDDLE DOT
    "\u005E",  # ^  CIRCUMFLEX ACCENT
    "\u00BB",  # »
    "\u00AB",  # «
]


ARABIC_PUNCTUATIONS = [
    "\u060C",  # ،  ARABIC COMMA
    "\u061B",  # ؛  ARABIC SEMICOLON
    "\u061F",  # ؟  ARABIC QUESTION MARK
    "\u066A",  # ٪  ARABIC PERCENT SIGN
    "\u066B",  # ٫  ARABIC DECIMAL SEPARATOR
    "\u066C",  # ٬  ARABIC THOUSANDS SEPARATOR
    "\u06D4",  # ۔  ARABIC FULL STOP
]


LATIN_PUNCTUATIONS = [
    "\u0021",  # !
    "\u0022",  # "
    "\u0023",  # #
    "\u0024",  # $
    "\u0025",  # %
    "\u0026",  # &
    "\u0027",  # '
    "\u0028",  # (
    "\u0029",  # )
    "\u002A",  # *
    "\u002B",  # +
    "\u002C",  # ,
    "\u002D",  # -
    "\u002E",  # .
    "\u002F",  # /
    "\u003A",  # :
    "\u003B",  # ;
    "\u003C",  # <
    "\u003D",  # =
    "\u003E",  # >
    "\u003F",  # ?
    "\u0040",  # @
    "\u005B",  # [
    "\u005C",  # \
    "\u005D",  # ]
    "\u005E",  # ^
    "\u005F",  # _
    "\u0060",  # `
    "\u007B",  # {
    "\u007C",  # |
    "\u007D",  # }
    "\u007E",  # ~
    "\u2018",  # ‘
    "\u2019",  # ’
    "\u201C",  # “
    "\u201D",  # ”
    "\u2013",  # –
    "\u2014",  # —
    "\u2026",  # …
    "\u2022",  # •
    "\u201E",  # „
    "\u2044",  # ⁄
]


BIDI_CONTROLS = [
    "\u061C",  # ARABIC LETTER MARK
    "\u200E",  # LEFT-TO-RIGHT MARK
    "\u200F",  # RIGHT-TO-LEFT MARK
    "\u202A",  # LEFT-TO-RIGHT EMBEDDING
    "\u202B",  # RIGHT-TO-LEFT EMBEDDING
    "\u202C",  # POP DIRECTIONAL FORMATTING
    "\u202D",  # LEFT-TO-RIGHT OVERRIDE
    "\u202E",  # RIGHT-TO-LEFT OVERRIDE
    "\u2066",  # LEFT-TO-RIGHT ISOLATE
    "\u2067",  # RIGHT-TO-LEFT ISOLATE
    "\u2068",  # FIRST STRONG ISOLATE
    "\u2069",  # POP DIRECTIONAL ISOLATE
]


ASCII_DIGITS_RANGE = "\u0030-\u0039"   # 0-9
ARABIC_DIGITS_RANGE = "\u0660-\u0669"  # ٠-٩

DISALLWOED_CHARS = (
    ARABIC_SCRIPT_SPECIALS + UNICODE_SYMBOLS + PUNCTUATION_CHARS + \
    ARABIC_PUNCTUATIONS + LATIN_PUNCTUATIONS
)
