"""مولّد تلقائياً — مكتبة pytest_pretty لـ APL.

مكتبة pytest_pretty للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_pretty، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_PRETTY_FUNCS = {
    "بيتيست_بريتي_إنشاء_جديد_بارسياوتكوميس": "pytest_pretty.create_new_parseoutcomes",
    "بيتيست_بريتي_بيتيست_سيسيونستارت": "pytest_pretty.pytest_sessionstart",
    "بيتيست_بريتي_بيتيست_سيسيونفينيش": "pytest_pretty.pytest_sessionfinish",
    "بيتيست_بريتي_بيتيست_كونفيجور": "pytest_pretty.pytest_configure",
    "بيتيست_بريتي_بيتيستير_غلاف": "pytest_pretty.PytesterWrapper",
    "بيتيست_بريتي_بيتيستير_غلاف_رونبيتيست": "pytest_pretty.PytesterWrapper.runpytest",
    "بيتيست_بريتي_كوستوم_تيرمينال_ريبورتير": "pytest_pretty.CustomTerminalReporter",
    "بيتيست_بريتي_كوستوم_تيرمينال_ريبورتير_بيتيست_رونتيست_لوجريبورت": "pytest_pretty.CustomTerminalReporter.pytest_runtest_logreport",
    "بيتيست_بريتي_كوستوم_تيرمينال_ريبورتير_سوماري_إحصاءات": "pytest_pretty.CustomTerminalReporter.summary_stats",
    "بيتيست_بريتي_كوستوم_تيرمينال_ريبورتير_شورت_تيست_سوماري": "pytest_pretty.CustomTerminalReporter.short_test_summary",
}

PYTEST_PRETTY_CONSTS = {
    "بيتيست_بريتي_TYPE_تشيكينج": "pytest_pretty.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_pretty']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_pretty)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_PRETTY_HELP = [
    "# pytest_pretty - مكتبة pytest_pretty للغة APL",
]

_PYTEST_PRETTY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_pretty_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_PRETTY_CONSTS:
        return PYTEST_PRETTY_CONSTS[word]
    if word in PYTEST_PRETTY_FUNCS:
        return PYTEST_PRETTY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_PRETTY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_PRETTY_TOKEN.sub(_pytest_pretty_replace, text)
