"""مولّد تلقائياً — مكتبة piqp لـ APL.

مكتبة piqp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية piqp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIQP_FUNCS = {
    "بيقب_بيقب_بيثون_JVP_نتيجة": "piqp.piqp_python.JVPResult",
    "بيقب_بيقب_بيثون_KKT_سولفير": "piqp.piqp_python.KKTSolver",
    "بيقب_بيقب_بيثون_افكس_2_JVP_نتيجة": "piqp.piqp_python_avx2.JVPResult",
    "بيقب_بيقب_بيثون_افكس_2_KKT_سولفير": "piqp.piqp_python_avx2.KKTSolver",
    "بيقب_بيقب_بيثون_افكس_2_دينس_VJP_نتيجة": "piqp.piqp_python_avx2.DenseVJPResult",
    "بيقب_بيقب_بيثون_افكس_2_دينس_سولفير": "piqp.piqp_python_avx2.DenseSolver",
    "بيقب_بيقب_بيثون_افكس_2_دينس_سولفير_جفب": "piqp.piqp_python_avx2.DenseSolver.jvp",
    "بيقب_بيقب_بيثون_افكس_2_دينس_سولفير_حدّث": "piqp.piqp_python_avx2.DenseSolver.update",
    "بيقب_بيقب_بيثون_افكس_2_دينس_سولفير_سولف": "piqp.piqp_python_avx2.DenseSolver.solve",
    "بيقب_بيقب_بيثون_افكس_2_دينس_سولفير_سيتوب": "piqp.piqp_python_avx2.DenseSolver.setup",
    "بيقب_بيقب_بيثون_افكس_2_دينس_سولفير_فجب": "piqp.piqp_python_avx2.DenseSolver.vjp",
    "بيقب_بيقب_بيثون_افكس_2_سبارس_VJP_نتيجة": "piqp.piqp_python_avx2.SparseVJPResult",
    "بيقب_بيقب_بيثون_افكس_2_سبارس_سولفير": "piqp.piqp_python_avx2.SparseSolver",
    "بيقب_بيقب_بيثون_افكس_2_سبارس_سولفير_جفب": "piqp.piqp_python_avx2.SparseSolver.jvp",
    "بيقب_بيقب_بيثون_افكس_2_سبارس_سولفير_حدّث": "piqp.piqp_python_avx2.SparseSolver.update",
    "بيقب_بيقب_بيثون_افكس_2_سبارس_سولفير_سولف": "piqp.piqp_python_avx2.SparseSolver.solve",
    "بيقب_بيقب_بيثون_افكس_2_سبارس_سولفير_سيتوب": "piqp.piqp_python_avx2.SparseSolver.setup",
    "بيقب_بيقب_بيثون_افكس_2_سبارس_سولفير_فجب": "piqp.piqp_python_avx2.SparseSolver.vjp",
    "بيقب_بيقب_بيثون_افكس_2_ستاتوس": "piqp.piqp_python_avx2.Status",
    "بيقب_بيقب_بيثون_افكس_2_سيتينجس": "piqp.piqp_python_avx2.Settings",
    "بيقب_بيقب_بيثون_افكس_2_معلومات": "piqp.piqp_python_avx2.Info",
    "بيقب_بيقب_بيثون_افكس_2_نتيجة": "piqp.piqp_python_avx2.Result",
    "بيقب_بيقب_بيثون_دينس_VJP_نتيجة": "piqp.piqp_python.DenseVJPResult",
    "بيقب_بيقب_بيثون_دينس_سولفير": "piqp.piqp_python.DenseSolver",
    "بيقب_بيقب_بيثون_دينس_سولفير_جفب": "piqp.piqp_python.DenseSolver.jvp",
    "بيقب_بيقب_بيثون_دينس_سولفير_حدّث": "piqp.piqp_python.DenseSolver.update",
    "بيقب_بيقب_بيثون_دينس_سولفير_سولف": "piqp.piqp_python.DenseSolver.solve",
    "بيقب_بيقب_بيثون_دينس_سولفير_سيتوب": "piqp.piqp_python.DenseSolver.setup",
    "بيقب_بيقب_بيثون_دينس_سولفير_فجب": "piqp.piqp_python.DenseSolver.vjp",
    "بيقب_بيقب_بيثون_سبارس_VJP_نتيجة": "piqp.piqp_python.SparseVJPResult",
    "بيقب_بيقب_بيثون_سبارس_سولفير": "piqp.piqp_python.SparseSolver",
    "بيقب_بيقب_بيثون_سبارس_سولفير_جفب": "piqp.piqp_python.SparseSolver.jvp",
    "بيقب_بيقب_بيثون_سبارس_سولفير_حدّث": "piqp.piqp_python.SparseSolver.update",
    "بيقب_بيقب_بيثون_سبارس_سولفير_سولف": "piqp.piqp_python.SparseSolver.solve",
    "بيقب_بيقب_بيثون_سبارس_سولفير_سيتوب": "piqp.piqp_python.SparseSolver.setup",
    "بيقب_بيقب_بيثون_سبارس_سولفير_فجب": "piqp.piqp_python.SparseSolver.vjp",
    "بيقب_بيقب_بيثون_ستاتوس": "piqp.piqp_python.Status",
    "بيقب_بيقب_بيثون_سيتينجس": "piqp.piqp_python.Settings",
    "بيقب_بيقب_بيثون_معلومات": "piqp.piqp_python.Info",
    "بيقب_بيقب_بيثون_نتيجة": "piqp.piqp_python.Result",
}

PIQP_CONSTS = {
}

IMPORT_MODULES = ['piqp', 'piqp.piqp_python', 'piqp.piqp_python_avx2', 'piqp.piqp_python_avx512']
IMPORT_CHECK = r"(?<![\w.])(?:piqp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIQP_HELP = [
    "# piqp - مكتبة piqp للغة APL",
]

_PIQP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _piqp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIQP_CONSTS:
        return PIQP_CONSTS[word]
    if word in PIQP_FUNCS:
        return PIQP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIQP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIQP_TOKEN.sub(_piqp_replace, text)
