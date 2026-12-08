"""مولّد تلقائياً — مكتبة codex_apply_patch لـ APL.

مكتبة codex_apply_patch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية codex_apply_patch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CODEX_APPLY_PATCH_FUNCS = {
    "كوديكس_ابلي_باتش_كوديكس_ابلي_باتش_بي_ابلي_باتش": "codex_apply_patch.codex_apply_patch.py_apply_patch",
    "كوديكس_ابلي_باتش_كوديكس_ابلي_باتش_بي_ابلي_باتش_ين_ميموري": "codex_apply_patch.codex_apply_patch.py_apply_patch_in_memory",
    "كوديكس_ابلي_باتش_كوديكس_ابلي_باتش_بي_بارس_باتش": "codex_apply_patch.codex_apply_patch.py_parse_patch",
    "كوديكس_ابلي_باتش_كوديكس_ابلي_باتش_بي_جلب_ابي_ينستروكتيونس": "codex_apply_patch.codex_apply_patch.py_get_api_instructions",
    "كوديكس_ابلي_باتش_كوديكس_ابلي_باتش_بي_جلب_تول_ينستروكتيونس": "codex_apply_patch.codex_apply_patch.py_get_tool_instructions",
    "كوديكس_ابلي_باتش_كوديكس_ابلي_باتش_بي_جينيرات_باتش": "codex_apply_patch.codex_apply_patch.py_generate_patch",
    "كوديكس_ابلي_باتش_كوديكس_ابلي_باتش_بي_جينيرات_باتش_فروم_فيليس": "codex_apply_patch.codex_apply_patch.py_generate_patch_from_files",
}

CODEX_APPLY_PATCH_CONSTS = {
}

IMPORT_MODULES = ['codex_apply_patch', 'codex_apply_patch.codex_apply_patch']
IMPORT_CHECK = r"(?<![\w.])(?:codex_apply_patch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CODEX_APPLY_PATCH_HELP = [
    "# codex_apply_patch - مكتبة codex_apply_patch للغة APL",
]

_CODEX_APPLY_PATCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _codex_apply_patch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CODEX_APPLY_PATCH_CONSTS:
        return CODEX_APPLY_PATCH_CONSTS[word]
    if word in CODEX_APPLY_PATCH_FUNCS:
        return CODEX_APPLY_PATCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CODEX_APPLY_PATCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CODEX_APPLY_PATCH_TOKEN.sub(_codex_apply_patch_replace, text)
