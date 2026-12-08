"""مولّد تلقائياً — مكتبة yaml2ics لـ APL.

مكتبة yaml2ics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yaml2ics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAML2ICS_FUNCS = {
    "يامل_2_يكس_أضف_ريكورينك_بروبيرتي": "yaml2ics.add_recurrence_property",
    "يامل_2_يكس_تاريخ_ووقت_إلى_نص": "yaml2ics.datetime_to_str",
    "يامل_2_يكس_جيتز": "yaml2ics.gettz",
    "يامل_2_يكس_فيليس_إلى_كاليندار": "yaml2ics.files_to_calendar",
    "يامل_2_يكس_فيليس_إلى_يفينتس": "yaml2ics.files_to_events",
    "يامل_2_يكس_كلي": "yaml2ics.cli",
    "يامل_2_يكس_مين": "yaml2ics.main",
    "يامل_2_يكس_وتكنو": "yaml2ics.utcnow",
    "يامل_2_يكس_يفينت_فروم_يامل": "yaml2ics.event_from_yaml",
    "يامل_2_يكس_يفينتس_إلى_كاليندار": "yaml2ics.events_to_calendar",
}

YAML2ICS_CONSTS = {
}

IMPORT_MODULES = ['yaml2ics']
IMPORT_CHECK = r"(?<![\w.])(?:yaml2ics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAML2ICS_HELP = [
    "# yaml2ics - مكتبة yaml2ics للغة APL",
]

_YAML2ICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yaml2ics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAML2ICS_CONSTS:
        return YAML2ICS_CONSTS[word]
    if word in YAML2ICS_FUNCS:
        return YAML2ICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAML2ICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAML2ICS_TOKEN.sub(_yaml2ics_replace, text)
