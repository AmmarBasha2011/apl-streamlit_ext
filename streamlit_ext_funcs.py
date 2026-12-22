"""مولّد تلقائياً — مكتبة streamlit_ext لـ APL.

مكتبة streamlit_ext للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية streamlit_ext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STREAMLIT_EXT_FUNCS = {
    "مكتبة_باراميد_يليمينت_بارام_تزامن_بويلدير": "streamlit_ext.paramed_element.param_sync_builder",
    "مكتبة_باراميد_يليمينت_ترانس_ريجيست": "streamlit_ext.paramed_element.trans_regist",
    "مكتبة_باراميد_يليمينت_فهرس_2": "streamlit_ext.paramed_element.index2",
    "مكتبة_باراميد_يليمينت_كومبوت_ويدجيت_يد_يكست": "streamlit_ext.paramed_element.compute_widget_id_ext",
    "مكتبة_ست_يكست_دونلود_بوتون": "streamlit_ext.st_ext.download_button",
    "مكتبة_ست_يكست_ضبط_ويدث": "streamlit_ext.st_ext.set_width",
    "مكتبة_كونتينير_دومي_سيديبار": "streamlit_ext.container.DummySidebar",
}

STREAMLIT_EXT_CONSTS = {
    "مكتبة_ST_ID_بريفيكس": "streamlit_ext.ST_ID_PREFIX",
    "مكتبة_TYPE_تشيكينج": "streamlit_ext.TYPE_CHECKING",
    "مكتبة_باراميد_يليمينت_ST_ID_بريفيكس": "streamlit_ext.paramed_element.ST_ID_PREFIX",
    "مكتبة_ست_يكست_TYPE_تشيكينج": "streamlit_ext.st_ext.TYPE_CHECKING",
}

IMPORT_MODULES = ['streamlit_ext', 'streamlit_ext.container', 'streamlit_ext.paramed_element', 'streamlit_ext.st_ext']
IMPORT_CHECK = r"(?<![\w.])(?:streamlit_ext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STREAMLIT_EXT_HELP = [
    "# streamlit_ext - مكتبة streamlit_ext للغة APL",
]

_STREAMLIT_EXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _streamlit_ext_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STREAMLIT_EXT_CONSTS:
        return STREAMLIT_EXT_CONSTS[word]
    if word in STREAMLIT_EXT_FUNCS:
        return STREAMLIT_EXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STREAMLIT_EXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STREAMLIT_EXT_TOKEN.sub(_streamlit_ext_replace, text)
