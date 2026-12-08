"""مولّد تلقائياً — مكتبة miruvor لـ APL.

مكتبة miruvor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية miruvor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MIRUVOR_FUNCS = {
    "ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت": "miruvor.async_client.AsyncMiruvorClient",
    "ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت_أغلق": "miruvor.async_client.AsyncMiruvorClient.close",
    "ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت_ريتريف": "miruvor.async_client.AsyncMiruvorClient.retrieve",
    "ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت_ستور": "miruvor.async_client.AsyncMiruvorClient.store",
    "ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت_ستور_باتش": "miruvor.async_client.AsyncMiruvorClient.store_batch",
    "ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت_هيلث": "miruvor.async_client.AsyncMiruvorClient.health",
    "ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت_ينجيست": "miruvor.async_client.AsyncMiruvorClient.ingest",
    "ميروفور_كلينت_ميروفور_كلينت": "miruvor.client.MiruvorClient",
    "ميروفور_كلينت_ميروفور_كلينت_أغلق": "miruvor.client.MiruvorClient.close",
    "ميروفور_كلينت_ميروفور_كلينت_ريتريف": "miruvor.client.MiruvorClient.retrieve",
    "ميروفور_كلينت_ميروفور_كلينت_ستور": "miruvor.client.MiruvorClient.store",
    "ميروفور_كلينت_ميروفور_كلينت_ستور_باتش": "miruvor.client.MiruvorClient.store_batch",
    "ميروفور_كلينت_ميروفور_كلينت_هيلث": "miruvor.client.MiruvorClient.health",
    "ميروفور_كلينت_ميروفور_كلينت_ينجيست": "miruvor.client.MiruvorClient.ingest",
    "ميروفور_موديلس_ريتريف_ريسبونس": "miruvor.models.RetrieveResponse",
    "ميروفور_موديلس_ستور_ريسبونس": "miruvor.models.StoreResponse",
    "ميروفور_موديلس_ستور_ريكويست": "miruvor.models.StoreRequest",
    "ميروفور_موديلس_ستور_ريكويست_فاليدات_تاجس": "miruvor.models.StoreRequest.validate_tags",
    "ميروفور_موديلس_ستور_ريكويست_فاليدات_نص": "miruvor.models.StoreRequest.validate_text",
    "ميروفور_موديلس_ميموري": "miruvor.models.Memory",
    "ميروفور_موديلس_ينجيست_ريسبونس": "miruvor.models.IngestResponse",
    "ميروفور_موديلس_ينجيست_ريكويست": "miruvor.models.IngestRequest",
    "ميروفور_موديلس_ينجيست_ريكويست_فاليدات_بريوريتي": "miruvor.models.IngestRequest.validate_priority",
    "ميروفور_موديلس_ينجيست_ريكويست_فاليدات_كونتينت": "miruvor.models.IngestRequest.validate_content",
    "ميروفور_يكسيبتيونس_اوثوريزاتيون_خطأ": "miruvor.exceptions.AuthorizationError",
    "ميروفور_يكسيبتيونس_اوثينتيكاتيون_خطأ": "miruvor.exceptions.AuthenticationError",
    "ميروفور_يكسيبتيونس_سيرفير_خطأ": "miruvor.exceptions.ServerError",
    "ميروفور_يكسيبتيونس_فاليداتيون_خطأ": "miruvor.exceptions.ValidationError",
    "ميروفور_يكسيبتيونس_معدل_حد_خطأ": "miruvor.exceptions.RateLimitError",
    "ميروفور_يكسيبتيونس_ميروفور_خطأ": "miruvor.exceptions.MiruvorError",
    "ميروفور_يكسيبتيونس_نوت_فاوند_خطأ": "miruvor.exceptions.NotFoundError",
}

MIRUVOR_CONSTS = {
    "ميروفور_اسينك_كلينت_افتراضي_BASE_URL": "miruvor.async_client.DEFAULT_BASE_URL",
    "ميروفور_كلينت_افتراضي_BASE_URL": "miruvor.client.DEFAULT_BASE_URL",
}

IMPORT_MODULES = ['miruvor', 'miruvor.async_client', 'miruvor.client', 'miruvor.exceptions', 'miruvor.models']
IMPORT_CHECK = r"(?<![\w.])(?:miruvor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MIRUVOR_HELP = [
    "# miruvor - مكتبة miruvor للغة APL",
]

_MIRUVOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _miruvor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MIRUVOR_CONSTS:
        return MIRUVOR_CONSTS[word]
    if word in MIRUVOR_FUNCS:
        return MIRUVOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MIRUVOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MIRUVOR_TOKEN.sub(_miruvor_replace, text)
