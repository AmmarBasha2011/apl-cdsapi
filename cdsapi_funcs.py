"""مولّد تلقائياً — مكتبة cdsapi لـ APL.

مكتبة cdsapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cdsapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CDSAPI_FUNCS = {
    "كدسابي_ابي_إلى_JSON": "cdsapi.api.toJSON",
    "كدسابي_ابي_اقرأ_إعداد": "cdsapi.api.read_config",
    "كدسابي_ابي_بايتات_إلى_نص": "cdsapi.api.bytes_to_string",
    "كدسابي_ابي_جلب_ورل_مفتاح_فيريفي": "cdsapi.api.get_url_key_verify",
    "كدسابي_ابي_كلينت": "cdsapi.api.Client",
    "كدسابي_ابي_كلينت_خطأ": "cdsapi.api.Client.error",
    "كدسابي_ابي_كلينت_دونلود": "cdsapi.api.Client.download",
    "كدسابي_ابي_كلينت_ديبوج": "cdsapi.api.Client.debug",
    "كدسابي_ابي_كلينت_روبوست": "cdsapi.api.Client.robust",
    "كدسابي_ابي_كلينت_ريتريف": "cdsapi.api.Client.retrieve",
    "كدسابي_ابي_كلينت_ريموت": "cdsapi.api.Client.remote",
    "كدسابي_ابي_كلينت_ستاتوس": "cdsapi.api.Client.status",
    "كدسابي_ابي_كلينت_سيرفيك": "cdsapi.api.Client.service",
    "كدسابي_ابي_كلينت_معلومات": "cdsapi.api.Client.info",
    "كدسابي_ابي_كلينت_وارنينج": "cdsapi.api.Client.warning",
    "كدسابي_ابي_كلينت_وركفلو": "cdsapi.api.Client.workflow",
    "كدسابي_ابي_نتيجة": "cdsapi.api.Result",
    "كدسابي_ابي_نتيجة_إلى_JSON": "cdsapi.api.Result.toJSON",
    "كدسابي_ابي_نتيجة_احذف": "cdsapi.api.Result.delete",
    "كدسابي_ابي_نتيجة_تشيك": "cdsapi.api.Result.check",
    "كدسابي_ابي_نتيجة_حدّث": "cdsapi.api.Result.update",
    "كدسابي_ابي_نتيجة_دونلود": "cdsapi.api.Result.download",
}

CDSAPI_CONSTS = {
}

IMPORT_MODULES = ['cdsapi', 'cdsapi.api']
IMPORT_CHECK = r"(?<![\w.])(?:cdsapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CDSAPI_HELP = [
    "# cdsapi - مكتبة cdsapi للغة APL",
]

_CDSAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cdsapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CDSAPI_CONSTS:
        return CDSAPI_CONSTS[word]
    if word in CDSAPI_FUNCS:
        return CDSAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CDSAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CDSAPI_TOKEN.sub(_cdsapi_replace, text)
