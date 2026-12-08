"""مولّد تلقائياً — مكتبة pygamenu لـ APL.

مكتبة pygamenu للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygamenu، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGAMENU_FUNCS = {
    "بيجامينو_كومبيلير_بمسكريبت_بوليجون_يليمينت": "pygamenu.compiler.pmscript.PolygonElement",
    "بيجامينو_كومبيلير_بمسكريبت_بوليجون_يليمينت_ضبط_شاب": "pygamenu.compiler.pmscript.PolygonElement.set_shape",
    "بيجامينو_كومبيلير_بمسكريبت_توكين": "pygamenu.compiler.pmscript.Token",
    "بيجامينو_كومبيلير_بمسكريبت_توكين_جلب_نوع": "pygamenu.compiler.pmscript.Token.get_type",
    "بيجامينو_كومبيلير_بمسكريبت_حالة": "pygamenu.compiler.pmscript.State",
    "بيجامينو_كومبيلير_بمسكريبت_حالة_أضف_ديبيندينت": "pygamenu.compiler.pmscript.State.add_dependent",
    "بيجامينو_كومبيلير_بمسكريبت_حالة_احذف_ديبيندينت": "pygamenu.compiler.pmscript.State.remove_dependent",
    "بيجامينو_كومبيلير_بمسكريبت_حالة_جلب": "pygamenu.compiler.pmscript.State.get",
    "بيجامينو_كومبيلير_بمسكريبت_حالة_جلب_ديبيندينتس": "pygamenu.compiler.pmscript.State.get_dependents",
    "بيجامينو_كومبيلير_بمسكريبت_حالة_ضبط": "pygamenu.compiler.pmscript.State.set",
    "بيجامينو_كومبيلير_بمسكريبت_حالة_ضبط_رد_نداء_هوك": "pygamenu.compiler.pmscript.State.set_callback_hook",
    "بيجامينو_كومبيلير_بمسكريبت_ديف_يليمينت": "pygamenu.compiler.pmscript.DivElement",
    "بيجامينو_كومبيلير_بمسكريبت_فرام_يليمينت": "pygamenu.compiler.pmscript.FrameElement",
    "بيجامينو_كومبيلير_بمسكريبت_كومبيلير": "pygamenu.compiler.pmscript.Compiler",
    "بيجامينو_كومبيلير_بمسكريبت_كومبيلير_بارس_سينتاكس_تري": "pygamenu.compiler.pmscript.Compiler.parse_syntax_tree",
    "بيجامينو_كومبيلير_بمسكريبت_كومبيلير_طابق_توكينس": "pygamenu.compiler.pmscript.Compiler.match_tokens",
    "بيجامينو_كومبيلير_بمسكريبت_كومبيلير_كومبيل": "pygamenu.compiler.pmscript.Compiler.compile",
    "بيجامينو_كومبيلير_بمسكريبت_كومبيلير_هاندل_أغلق_يليمينت": "pygamenu.compiler.pmscript.Compiler.handle_close_element",
    "بيجامينو_كومبيلير_بمسكريبت_كومبيلير_هاندل_افتح_يليمينت": "pygamenu.compiler.pmscript.Compiler.handle_open_element",
    "بيجامينو_كومبيلير_بمسكريبت_كومبيلير_هاندل_حالة": "pygamenu.compiler.pmscript.Compiler.handle_state",
    "بيجامينو_كومبيلير_بمسكريبت_كومبيلير_هاندل_نص": "pygamenu.compiler.pmscript.Compiler.handle_text",
    "بيجامينو_كومبيلير_بمسكريبت_كومبيلير_هاندل_يمبورت": "pygamenu.compiler.pmscript.Compiler.handle_import",
    "بيجامينو_كومبيلير_بمسكريبت_كومبيلير_يكستراكت_مسار": "pygamenu.compiler.pmscript.Compiler.extract_path",
    "بيجامينو_كومبيلير_بمسكريبت_ليكسير": "pygamenu.compiler.pmscript.Lexer",
    "بيجامينو_كومبيلير_بمسكريبت_ليكسير_افتراضي_سيرتش": "pygamenu.compiler.pmscript.Lexer.default_search",
    "بيجامينو_كومبيلير_بمسكريبت_ليكسير_جديد_سطر": "pygamenu.compiler.pmscript.Lexer.new_line",
    "بيجامينو_كومبيلير_بمسكريبت_ليكسير_فلوش_بويلد": "pygamenu.compiler.pmscript.Lexer.flush_build",
    "بيجامينو_كومبيلير_بمسكريبت_ليكسير_قيمة_سيرتش": "pygamenu.compiler.pmscript.Lexer.value_search",
    "بيجامينو_كومبيلير_بمسكريبت_ليكسير_ماك_توكينس": "pygamenu.compiler.pmscript.Lexer.make_tokens",
    "بيجامينو_كومبيلير_بمسكريبت_نص_يليمينت": "pygamenu.compiler.pmscript.TextElement",
    "بيجامينو_كومبيلير_بمسكريبت_يليمينت": "pygamenu.compiler.pmscript.Element",
    "بيجامينو_كومبيلير_بمسكريبت_يليمينت_جلب_سورفاك": "pygamenu.compiler.pmscript.Element.get_surface",
    "بيجامينو_كومبيلير_بمسكريبت_يليمينت_جلب_كومبوتيد_ستيليس": "pygamenu.compiler.pmscript.Element.get_computed_styles",
    "بيجامينو_كومبيلير_بمسكريبت_يليمينت_جيتاتريبوت": "pygamenu.compiler.pmscript.Element.getattribute",
    "بيجامينو_كومبيلير_بمسكريبت_يليمينت_جيتستيليتريبوت": "pygamenu.compiler.pmscript.Element.getstyleattribute",
    "بيجامينو_كومبيلير_بمسكريبت_يليمينت_سيتاتريبوت": "pygamenu.compiler.pmscript.Element.setattribute",
    "بيجامينو_كومبيلير_بمسكريبت_يليمينت_سيتستيليبلوك": "pygamenu.compiler.pmscript.Element.setstyleblock",
    "بيجامينو_كومبيلير_بمسكريبت_يليمينت_سيتستيليتريبوت": "pygamenu.compiler.pmscript.Element.setstyleattribute",
    "بيجامينو_كومبيلير_بمسكريبت_يليمينت_ضبط_رد_نداء_هوك": "pygamenu.compiler.pmscript.Element.set_callback_hook",
    "بيجامينو_كومبيلير_بمسكريبت_يليمينت_ضبط_سورفاك": "pygamenu.compiler.pmscript.Element.set_surface",
    "بيجامينو_كومبيلير_بمسكريبت_يماج_يليمينت": "pygamenu.compiler.pmscript.ImageElement",
    "بيجامينو_كومبيلير_يرورس_اسم_سباك_خطأ": "pygamenu.compiler.errors.NameSpaceError",
    "بيجامينو_كومبيلير_يرورس_حالة_نوت_ينيتياليزيد_خطأ": "pygamenu.compiler.errors.StateNotInitializedError",
    "بيجامينو_كومبيلير_يرورس_حالة_نوع_خطأ": "pygamenu.compiler.errors.StateTypeError",
    "بيجامينو_كومبيلير_يرورس_حالة_يمبليمينت_خطأ": "pygamenu.compiler.errors.StateImplementError",
    "بيجامينو_كومبيلير_يرورس_خطأ": "pygamenu.compiler.errors.Error",
    "بيجامينو_كومبيلير_يرورس_ستيل_خطأ": "pygamenu.compiler.errors.StyleError",
    "بيجامينو_كومبيلير_يرورس_سكوب_خطأ": "pygamenu.compiler.errors.ScopeError",
    "بيجامينو_كومبيلير_يرورس_سينتاكس_ينكوريكت": "pygamenu.compiler.errors.SyntaxIncorrect",
    "بيجامينو_كومبيلير_يرورس_فرام_ريكويريد_خطأ": "pygamenu.compiler.errors.FrameRequiredError",
    "بيجامينو_كومبيلير_يرورس_نص_نوت_ينديد": "pygamenu.compiler.errors.StringNotEnded",
    "بيجامينو_كومبيلير_يرورس_يليجال_حرف_خطأ": "pygamenu.compiler.errors.IllegalCharError",
    "بيجامينو_كومبيلير_يرورس_يمبورت_فيليد": "pygamenu.compiler.errors.ImportFailed",
    "بيجامينو_مين_مين_ريلاتيف_مسار_ملف": "pygamenu.mainn.main.relative_path_file",
    "بيجامينو_مين_مين_عرض": "pygamenu.mainn.main.View",
    "بيجامينو_مين_مين_عرض_أدرج_فرام": "pygamenu.mainn.main.View.insert_frame",
    "بيجامينو_مين_مين_عرض_أضف_يفينت_ليستينير": "pygamenu.mainn.main.View.addEventListener",
    "بيجامينو_مين_مين_عرض_ألحق_فرام": "pygamenu.mainn.main.View.append_frame",
    "بيجامينو_مين_مين_عرض_إنشاء_يليمينت": "pygamenu.mainn.main.View.createElement",
    "بيجامينو_مين_مين_عرض_احذف_فرام": "pygamenu.mainn.main.View.remove_frame",
    "بيجامينو_مين_مين_عرض_احذف_يليمينت": "pygamenu.mainn.main.View.deleteElement",
    "بيجامينو_مين_مين_عرض_اسحب_فرام": "pygamenu.mainn.main.View.pop_frame",
    "بيجامينو_مين_مين_عرض_امسح_فراميس": "pygamenu.mainn.main.View.clear_frames",
    "بيجامينو_مين_مين_عرض_باس_يفينت": "pygamenu.mainn.main.View.passEvent",
    "بيجامينو_مين_مين_عرض_بليت_إلى_سورف": "pygamenu.mainn.main.View.blit_to_surf",
    "بيجامينو_مين_مين_عرض_جلب_حالة_حسب_يد": "pygamenu.mainn.main.View.getStateById",
    "بيجامينو_مين_مين_عرض_جلب_يليمينت_حسب_يد": "pygamenu.mainn.main.View.getElementById",
    "بيجامينو_مين_مين_عرض_حالة_اسيجن": "pygamenu.mainn.main.View.stateAssign",
    "بيجامينو_مين_مين_عرض_ريندير": "pygamenu.mainn.main.View.Render",
    "بيجامينو_مين_مين_عرض_سينك": "pygamenu.mainn.main.View.sink",
    "بيجامينو_مين_مين_عرض_سينك_حسب_واحد": "pygamenu.mainn.main.View.sink_by_one",
    "بيجامينو_مين_مين_عرض_كيل_يفينت_ليستينير": "pygamenu.mainn.main.View.killEventListener",
    "بيجامينو_مين_مين_عرض_نو_ريندير": "pygamenu.mainn.main.View.noRender",
    "بيجامينو_مين_مين_عرض_هويست": "pygamenu.mainn.main.View.hoist",
    "بيجامينو_مين_مين_عرض_هويست_حسب_واحد": "pygamenu.mainn.main.View.hoist_by_one",
    "بيجامينو_مين_مين_ينيتياليز": "pygamenu.mainn.main.initialize",
    "بيجامينو_مين_يفينتليستينير_يفينت_ليستينير": "pygamenu.mainn.eventlistener.EventListener",
    "بيجامينو_مين_يفينتليستينير_يفينت_ليستينير_أضف_رد_نداء": "pygamenu.mainn.eventlistener.EventListener.add_callback",
    "بيجامينو_مين_يفينتليستينير_يفينت_ليستينير_احذف_رد_نداء": "pygamenu.mainn.eventlistener.EventListener.remove_callback",
    "بيجامينو_مين_يفينتليستينير_يفينت_ليستينير_شغّل": "pygamenu.mainn.eventlistener.EventListener.run",
    "بيجامينو_وتيلس_تسجيل_ريسيت_سجل": "pygamenu.utils.logging.reset_log",
    "بيجامينو_وتيلس_تسجيل_سجل": "pygamenu.utils.logging.log",
    "بيجامينو_وتيلس_تسجيل_سجل_ليفيل": "pygamenu.utils.logging.LogLevel",
}

PYGAMENU_CONSTS = {
    "بيجامينو_كومبيلير_بمسكريبت_EXIT": "pygamenu.compiler.pmscript.EXIT",
    "بيجامينو_كومبيلير_بمسكريبت_T_BACK": "pygamenu.compiler.pmscript.T_BACK",
    "بيجامينو_كومبيلير_بمسكريبت_T_EQ": "pygamenu.compiler.pmscript.T_EQ",
    "بيجامينو_كومبيلير_بمسكريبت_T_KW": "pygamenu.compiler.pmscript.T_KW",
    "بيجامينو_كومبيلير_بمسكريبت_T_LBRCK": "pygamenu.compiler.pmscript.T_LBRCK",
    "بيجامينو_كومبيلير_بمسكريبت_T_RBRCK": "pygamenu.compiler.pmscript.T_RBRCK",
    "بيجامينو_كومبيلير_بمسكريبت_T_ادفانك": "pygamenu.compiler.pmscript.T_ADVANCE",
    "بيجامينو_كومبيلير_بمسكريبت_T_داتافالوي": "pygamenu.compiler.pmscript.T_DATAVALUE",
    "بيجامينو_كومبيلير_بمسكريبت_T_دولار": "pygamenu.compiler.pmscript.T_DOLLAR",
    "بيجامينو_كومبيلير_بمسكريبت_T_سيميكولون": "pygamenu.compiler.pmscript.T_SEMICOLON",
    "بيجامينو_كومبيلير_بمسكريبت_T_فسلاش": "pygamenu.compiler.pmscript.T_FSLASH",
    "بيجامينو_كومبيلير_بمسكريبت_T_ناميفالوي": "pygamenu.compiler.pmscript.T_NAMEVALUE",
    "بيجامينو_كومبيلير_بمسكريبت_كونتينوي": "pygamenu.compiler.pmscript.CONTINUE",
    "بيجامينو_مين_يفينتليستينير_QUIT": "pygamenu.mainn.eventlistener.QUIT",
}

IMPORT_MODULES = ['pygamenu', 'pygamenu.compiler.errors', 'pygamenu.compiler.pmscript', 'pygamenu.mainn.eventlistener', 'pygamenu.mainn.main', 'pygamenu.utils.logging']
IMPORT_CHECK = r"(?<![\w.])(?:pygamenu)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGAMENU_HELP = [
    "# pygamenu - مكتبة pygamenu للغة APL",
]

_PYGAMENU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygamenu_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGAMENU_CONSTS:
        return PYGAMENU_CONSTS[word]
    if word in PYGAMENU_FUNCS:
        return PYGAMENU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGAMENU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGAMENU_TOKEN.sub(_pygamenu_replace, text)
