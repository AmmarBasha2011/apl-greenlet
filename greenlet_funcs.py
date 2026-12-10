"""مولّد تلقائياً — مكتبة greenlet لـ APL.

مكتبة greenlet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية greenlet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GREENLET_FUNCS = {
    "جرينليت_جرينليت": "greenlet.greenlet",
    "جرينليت_جرينليت_ثرو": "greenlet.greenlet.throw",
    "جرينليت_جرينليت_جيتراك": "greenlet.greenlet.gettrace",
    "جرينليت_جرينليت_جيتكورينت": "greenlet.greenlet.getcurrent",
    "جرينليت_جرينليت_سويتش": "greenlet.greenlet.switch",
    "جرينليت_جرينليت_سيتراك": "greenlet.greenlet.settrace",
    "جرينليت_جرينليت_يكسيت": "greenlet.GreenletExit",
    "جرينليت_خطأ": "greenlet.error",
}

GREENLET_CONSTS = {
    "جرينليت_جرينليت_USE_GC": "greenlet.GREENLET_USE_GC",
    "جرينليت_جرينليت_USE_تراسينج": "greenlet.GREENLET_USE_TRACING",
    "جرينليت_جرينليت_USE_كونتيكست_VARS": "greenlet.GREENLET_USE_CONTEXT_VARS",
    "جرينليت_كلوكس_PER_SEC": "greenlet.CLOCKS_PER_SEC",
}

IMPORT_MODULES = ['greenlet']
IMPORT_CHECK = r"(?<![\w.])(?:greenlet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GREENLET_HELP = [
    "# greenlet - مكتبة greenlet للغة APL",
]

_GREENLET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _greenlet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GREENLET_CONSTS:
        return GREENLET_CONSTS[word]
    if word in GREENLET_FUNCS:
        return GREENLET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GREENLET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GREENLET_TOKEN.sub(_greenlet_replace, text)
