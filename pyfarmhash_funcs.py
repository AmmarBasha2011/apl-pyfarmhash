"""مولّد تلقائياً — مكتبة pyfarmhash لـ APL.

مكتبة farmhash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية farmhash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYFARMHASH_FUNCS = {
    "فارمهاش_فارم_هاش_128": "farmhash.FarmHash128",
    "فارمهاش_فارم_هاش_128_ويث_سيد": "farmhash.FarmHash128WithSeed",
    "فارمهاش_فارم_هاش_32": "farmhash.FarmHash32",
    "فارمهاش_فارم_هاش_32_ويث_سيد": "farmhash.FarmHash32WithSeed",
    "فارمهاش_فارم_هاش_64": "farmhash.FarmHash64",
    "فارمهاش_فارم_هاش_64_ويث_سيد": "farmhash.FarmHash64WithSeed",
    "فارمهاش_فارم_هاش_64_ويث_سيدس": "farmhash.FarmHash64WithSeeds",
    "فارمهاش_فينجيربرينت_128": "farmhash.Fingerprint128",
    "فارمهاش_فينجيربرينت_32": "farmhash.Fingerprint32",
    "فارمهاش_فينجيربرينت_64": "farmhash.Fingerprint64",
}

PYFARMHASH_CONSTS = {
}

IMPORT_MODULES = ['farmhash']
IMPORT_CHECK = r"(?<![\w.])(?:farmhash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYFARMHASH_HELP = [
    "# pyfarmhash - مكتبة farmhash للغة APL",
]

_PYFARMHASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyfarmhash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYFARMHASH_CONSTS:
        return PYFARMHASH_CONSTS[word]
    if word in PYFARMHASH_FUNCS:
        return PYFARMHASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYFARMHASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYFARMHASH_TOKEN.sub(_pyfarmhash_replace, text)
