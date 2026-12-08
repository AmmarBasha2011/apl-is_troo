"""مولّد تلقائياً — مكتبة is_troo لـ APL.

مكتبة is_troo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية is_troo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IS_TROO_FUNCS = {
    "هل_ترو_اناليزيرس_تروث_اناليزير": "is_troo.analyzers.TroothAnalyzer",
    "هل_ترو_اناليزيرس_تروث_اناليزير_اناليز": "is_troo.analyzers.TroothAnalyzer.analyze",
    "هل_ترو_اناليزيرس_تروثينيس_اناليزير": "is_troo.analyzers.TroothinessAnalyzer",
    "هل_ترو_اناليزيرس_تروثينيس_اناليزير_اناليز": "is_troo.analyzers.TroothinessAnalyzer.analyze",
    "هل_ترو_يفال_هل_ترو": "is_troo.eval.is_troo",
    "هل_ترو_يفال_هل_تروثي": "is_troo.eval.is_troothy",
    "هل_ترو_يكسيبتيونس_ترو_يفال_خطأ": "is_troo.exceptions.TrooEvalError",
    "هل_ترو_يكسيبتيونس_تروثي_يفال_خطأ": "is_troo.exceptions.TroothyEvalError",
}

IS_TROO_CONSTS = {
}

IMPORT_MODULES = ['is_troo', 'is_troo.analyzers', 'is_troo.eval', 'is_troo.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:is_troo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IS_TROO_HELP = [
    "# is_troo - مكتبة is_troo للغة APL",
]

_IS_TROO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _is_troo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IS_TROO_CONSTS:
        return IS_TROO_CONSTS[word]
    if word in IS_TROO_FUNCS:
        return IS_TROO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IS_TROO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IS_TROO_TOKEN.sub(_is_troo_replace, text)
