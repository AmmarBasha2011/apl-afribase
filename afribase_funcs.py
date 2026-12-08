"""مولّد تلقائياً — مكتبة afribase لـ APL.

مكتبة afribase للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية afribase، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AFRIBASE_FUNCS = {
    "افريباس_مودولار_أدرج": "afribase.modular.insert",
    "افريباس_مودولار_احذف": "afribase.modular.delete",
    "افريباس_مودولار_جت": "afribase.modular.gt",
    "افريباس_مودولار_جت_2": "afribase.modular.gte",
    "افريباس_مودولار_جيوجسون": "afribase.modular.geojson",
    "افريباس_مودولار_حد": "afribase.modular.limit",
    "افريباس_مودولار_حدّث": "afribase.modular.update",
    "افريباس_مودولار_دب": "afribase.modular.db",
    "افريباس_مودولار_سيليكت": "afribase.modular.select",
    "افريباس_مودولار_سينجل": "afribase.modular.single",
    "افريباس_مودولار_صفّي": "afribase.modular.filter",
    "افريباس_مودولار_طابق": "afribase.modular.match",
    "افريباس_مودولار_كسف": "afribase.modular.csv",
    "افريباس_مودولار_كونتينيد_حسب": "afribase.modular.contained_by",
    "افريباس_مودولار_لت": "afribase.modular.lt",
    "افريباس_مودولار_لت_2": "afribase.modular.lte",
    "افريباس_مودولار_ليك": "afribase.modular.like",
    "افريباس_مودولار_مدى": "afribase.modular.range",
    "افريباس_مودولار_ميب_سينجل": "afribase.modular.maybe_single",
    "افريباس_مودولار_نص_سيرتش": "afribase.modular.text_search",
    "افريباس_مودولار_نوت": "afribase.modular.not_",
    "افريباس_مودولار_نيق": "afribase.modular.neq",
    "افريباس_مودولار_هل": "afribase.modular.is_",
    "افريباس_مودولار_وبسيرت": "afribase.modular.upsert",
    "افريباس_مودولار_ور": "afribase.modular.or_",
    "افريباس_مودولار_وردير": "afribase.modular.order",
    "افريباس_مودولار_يحتوي": "afribase.modular.contains",
    "افريباس_مودولار_يق": "afribase.modular.eq",
    "افريباس_مودولار_يكسبلين": "afribase.modular.explain",
    "افريباس_مودولار_يليك": "afribase.modular.ilike",
    "افريباس_مودولار_ين": "afribase.modular.in_",
    "افريباس_واتش_اسجي_واتش_ميدليوار": "afribase.watch.asgi.WatchMiddleware",
    "افريباس_واتش_دجانجو_واتش_ميدليوار": "afribase.watch.django.WatchMiddleware",
    "افريباس_واتش_دجانجو_واتش_ميدليوار_بروسيس_استثناء": "afribase.watch.django.WatchMiddleware.process_exception",
    "افريباس_واتش_فلاسك_ينيت_فلاسك": "afribase.watch.flask.init_flask",
}

AFRIBASE_CONSTS = {
    "افريباس_واتش_اسجي_سيسيون_هيدير": "afribase.watch.asgi.SESSION_HEADER",
    "افريباس_واتش_سيسيون_هيدير": "afribase.watch.SESSION_HEADER",
}

IMPORT_MODULES = ['afribase', 'afribase.modular', 'afribase.watch', 'afribase.watch.asgi', 'afribase.watch.django', 'afribase.watch.flask']
IMPORT_CHECK = r"(?<![\w.])(?:afribase)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AFRIBASE_HELP = [
    "# afribase - مكتبة afribase للغة APL",
]

_AFRIBASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _afribase_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AFRIBASE_CONSTS:
        return AFRIBASE_CONSTS[word]
    if word in AFRIBASE_FUNCS:
        return AFRIBASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AFRIBASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AFRIBASE_TOKEN.sub(_afribase_replace, text)
