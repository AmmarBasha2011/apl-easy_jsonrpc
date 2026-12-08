"""مولّد تلقائياً — مكتبة easy_jsonrpc لـ APL.

مكتبة easy_jsonrpc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية easy_jsonrpc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EASY_JSONRPC_FUNCS = {
    "يسي_جسونربك_سيرفير_يسي_جسونربك_سيرفير": "easy_jsonrpc.server.EasyJSONRPCServer",
    "يسي_جسونربك_سيرفير_يسي_جسونربك_سيرفير_بدء": "easy_jsonrpc.server.EasyJSONRPCServer.start",
    "يسي_جسونربك_سيرفير_يسي_جسونربك_سيرفير_ريجيستير_فونكتيون": "easy_jsonrpc.server.EasyJSONRPCServer.register_function",
    "يسي_جسونربك_سيرفير_يسي_جسونربك_سيرفير_ريجيستير_كلاس": "easy_jsonrpc.server.EasyJSONRPCServer.register_class",
    "يسي_جسونربك_سيرفير_يسي_جسونربك_سيرفير_هاندل_ريكويست": "easy_jsonrpc.server.EasyJSONRPCServer.handle_request",
    "يسي_جسونربك_كلينت_يسي_جسونربك_كلينت": "easy_jsonrpc.client.EasyJSONRPCClient",
    "يسي_جسونربك_كلينت_يسي_جسونربك_كلينت_استدعاء": "easy_jsonrpc.client.EasyJSONRPCClient.call",
    "يسي_جسونربك_كلينت_يسي_جسونربك_كلينت_نوتيفي": "easy_jsonrpc.client.EasyJSONRPCClient.notify",
    "يسي_جسونربك_كومون_فورمات_خطأ": "easy_jsonrpc.common.format_error",
    "يسي_جسونربك_كومون_كونفيرت_بارامس": "easy_jsonrpc.common.convert_params",
}

EASY_JSONRPC_CONSTS = {
    "يسي_جسونربك_PARSE_ERROR": "easy_jsonrpc.PARSE_ERROR",
    "يسي_جسونربك_كومون_PARSE_ERROR": "easy_jsonrpc.common.PARSE_ERROR",
    "يسي_جسونربك_كومون_ميثود_NOT_FOUND": "easy_jsonrpc.common.METHOD_NOT_FOUND",
    "يسي_جسونربك_كومون_ينتيرنال_ERROR": "easy_jsonrpc.common.INTERNAL_ERROR",
    "يسي_جسونربك_كومون_ينفاليد_بارامس": "easy_jsonrpc.common.INVALID_PARAMS",
    "يسي_جسونربك_كومون_ينفاليد_ريكويست": "easy_jsonrpc.common.INVALID_REQUEST",
    "يسي_جسونربك_ميثود_NOT_FOUND": "easy_jsonrpc.METHOD_NOT_FOUND",
    "يسي_جسونربك_ينتيرنال_ERROR": "easy_jsonrpc.INTERNAL_ERROR",
    "يسي_جسونربك_ينفاليد_بارامس": "easy_jsonrpc.INVALID_PARAMS",
    "يسي_جسونربك_ينفاليد_ريكويست": "easy_jsonrpc.INVALID_REQUEST",
}

IMPORT_MODULES = ['easy_jsonrpc', 'easy_jsonrpc.client', 'easy_jsonrpc.common', 'easy_jsonrpc.server']
IMPORT_CHECK = r"(?<![\w.])(?:easy_jsonrpc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EASY_JSONRPC_HELP = [
    "# easy_jsonrpc - مكتبة easy_jsonrpc للغة APL",
]

_EASY_JSONRPC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _easy_jsonrpc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EASY_JSONRPC_CONSTS:
        return EASY_JSONRPC_CONSTS[word]
    if word in EASY_JSONRPC_FUNCS:
        return EASY_JSONRPC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EASY_JSONRPC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EASY_JSONRPC_TOKEN.sub(_easy_jsonrpc_replace, text)
