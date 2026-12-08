# مكتبة pygamenu للغة APL

مكتبة pygamenu للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pygamenu`.

## التثبيت

```
عمار مكتبة تحميل pygamenu
```

أو من داخل مشروعك:

```apl
استورد pygamenu
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pygamenu`، فلازم تكون متسطبة:

```
pip install pygamenu
```

## الكلمات اللي بتضيفها

**97 عنصراً عربياً** (الدوال: 83، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيجامينو_كومبيلير_بمسكريبت_بوليجون_يليمينت` | `pygamenu.compiler.pmscript.PolygonElement` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_بوليجون_يليمينت_ضبط_شاب` | `pygamenu.compiler.pmscript.PolygonElement.set_shape` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_توكين` | `pygamenu.compiler.pmscript.Token` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_توكين_جلب_نوع` | `pygamenu.compiler.pmscript.Token.get_type` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_حالة` | `pygamenu.compiler.pmscript.State` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_حالة_أضف_ديبيندينت` | `pygamenu.compiler.pmscript.State.add_dependent` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_حالة_احذف_ديبيندينت` | `pygamenu.compiler.pmscript.State.remove_dependent` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_حالة_جلب` | `pygamenu.compiler.pmscript.State.get` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_حالة_جلب_ديبيندينتس` | `pygamenu.compiler.pmscript.State.get_dependents` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_حالة_ضبط` | `pygamenu.compiler.pmscript.State.set` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_حالة_ضبط_رد_نداء_هوك` | `pygamenu.compiler.pmscript.State.set_callback_hook` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_ديف_يليمينت` | `pygamenu.compiler.pmscript.DivElement` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_فرام_يليمينت` | `pygamenu.compiler.pmscript.FrameElement` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_كومبيلير` | `pygamenu.compiler.pmscript.Compiler` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_كومبيلير_بارس_سينتاكس_تري` | `pygamenu.compiler.pmscript.Compiler.parse_syntax_tree` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_كومبيلير_طابق_توكينس` | `pygamenu.compiler.pmscript.Compiler.match_tokens` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_كومبيلير_كومبيل` | `pygamenu.compiler.pmscript.Compiler.compile` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_كومبيلير_هاندل_أغلق_يليمينت` | `pygamenu.compiler.pmscript.Compiler.handle_close_element` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_كومبيلير_هاندل_افتح_يليمينت` | `pygamenu.compiler.pmscript.Compiler.handle_open_element` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_كومبيلير_هاندل_حالة` | `pygamenu.compiler.pmscript.Compiler.handle_state` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_كومبيلير_هاندل_نص` | `pygamenu.compiler.pmscript.Compiler.handle_text` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_كومبيلير_هاندل_يمبورت` | `pygamenu.compiler.pmscript.Compiler.handle_import` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_كومبيلير_يكستراكت_مسار` | `pygamenu.compiler.pmscript.Compiler.extract_path` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_ليكسير` | `pygamenu.compiler.pmscript.Lexer` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_ليكسير_افتراضي_سيرتش` | `pygamenu.compiler.pmscript.Lexer.default_search` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_ليكسير_جديد_سطر` | `pygamenu.compiler.pmscript.Lexer.new_line` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_ليكسير_فلوش_بويلد` | `pygamenu.compiler.pmscript.Lexer.flush_build` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_ليكسير_قيمة_سيرتش` | `pygamenu.compiler.pmscript.Lexer.value_search` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_ليكسير_ماك_توكينس` | `pygamenu.compiler.pmscript.Lexer.make_tokens` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_نص_يليمينت` | `pygamenu.compiler.pmscript.TextElement` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_يليمينت` | `pygamenu.compiler.pmscript.Element` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_يليمينت_جلب_سورفاك` | `pygamenu.compiler.pmscript.Element.get_surface` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_يليمينت_جلب_كومبوتيد_ستيليس` | `pygamenu.compiler.pmscript.Element.get_computed_styles` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_يليمينت_جيتاتريبوت` | `pygamenu.compiler.pmscript.Element.getattribute` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_يليمينت_جيتستيليتريبوت` | `pygamenu.compiler.pmscript.Element.getstyleattribute` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_يليمينت_سيتاتريبوت` | `pygamenu.compiler.pmscript.Element.setattribute` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_يليمينت_سيتستيليبلوك` | `pygamenu.compiler.pmscript.Element.setstyleblock` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_يليمينت_سيتستيليتريبوت` | `pygamenu.compiler.pmscript.Element.setstyleattribute` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_يليمينت_ضبط_رد_نداء_هوك` | `pygamenu.compiler.pmscript.Element.set_callback_hook` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_يليمينت_ضبط_سورفاك` | `pygamenu.compiler.pmscript.Element.set_surface` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_يماج_يليمينت` | `pygamenu.compiler.pmscript.ImageElement` | دالة |
| `بيجامينو_كومبيلير_يرورس_اسم_سباك_خطأ` | `pygamenu.compiler.errors.NameSpaceError` | دالة |
| `بيجامينو_كومبيلير_يرورس_حالة_نوت_ينيتياليزيد_خطأ` | `pygamenu.compiler.errors.StateNotInitializedError` | دالة |
| `بيجامينو_كومبيلير_يرورس_حالة_نوع_خطأ` | `pygamenu.compiler.errors.StateTypeError` | دالة |
| `بيجامينو_كومبيلير_يرورس_حالة_يمبليمينت_خطأ` | `pygamenu.compiler.errors.StateImplementError` | دالة |
| `بيجامينو_كومبيلير_يرورس_خطأ` | `pygamenu.compiler.errors.Error` | دالة |
| `بيجامينو_كومبيلير_يرورس_ستيل_خطأ` | `pygamenu.compiler.errors.StyleError` | دالة |
| `بيجامينو_كومبيلير_يرورس_سكوب_خطأ` | `pygamenu.compiler.errors.ScopeError` | دالة |
| `بيجامينو_كومبيلير_يرورس_سينتاكس_ينكوريكت` | `pygamenu.compiler.errors.SyntaxIncorrect` | دالة |
| `بيجامينو_كومبيلير_يرورس_فرام_ريكويريد_خطأ` | `pygamenu.compiler.errors.FrameRequiredError` | دالة |
| `بيجامينو_كومبيلير_يرورس_نص_نوت_ينديد` | `pygamenu.compiler.errors.StringNotEnded` | دالة |
| `بيجامينو_كومبيلير_يرورس_يليجال_حرف_خطأ` | `pygamenu.compiler.errors.IllegalCharError` | دالة |
| `بيجامينو_كومبيلير_يرورس_يمبورت_فيليد` | `pygamenu.compiler.errors.ImportFailed` | دالة |
| `بيجامينو_مين_مين_ريلاتيف_مسار_ملف` | `pygamenu.mainn.main.relative_path_file` | دالة |
| `بيجامينو_مين_مين_عرض` | `pygamenu.mainn.main.View` | دالة |
| `بيجامينو_مين_مين_عرض_أدرج_فرام` | `pygamenu.mainn.main.View.insert_frame` | دالة |
| `بيجامينو_مين_مين_عرض_أضف_يفينت_ليستينير` | `pygamenu.mainn.main.View.addEventListener` | دالة |
| `بيجامينو_مين_مين_عرض_ألحق_فرام` | `pygamenu.mainn.main.View.append_frame` | دالة |
| `بيجامينو_مين_مين_عرض_إنشاء_يليمينت` | `pygamenu.mainn.main.View.createElement` | دالة |
| `بيجامينو_مين_مين_عرض_احذف_فرام` | `pygamenu.mainn.main.View.remove_frame` | دالة |
| `بيجامينو_مين_مين_عرض_احذف_يليمينت` | `pygamenu.mainn.main.View.deleteElement` | دالة |
| `بيجامينو_مين_مين_عرض_اسحب_فرام` | `pygamenu.mainn.main.View.pop_frame` | دالة |
| `بيجامينو_مين_مين_عرض_امسح_فراميس` | `pygamenu.mainn.main.View.clear_frames` | دالة |
| `بيجامينو_مين_مين_عرض_باس_يفينت` | `pygamenu.mainn.main.View.passEvent` | دالة |
| `بيجامينو_مين_مين_عرض_بليت_إلى_سورف` | `pygamenu.mainn.main.View.blit_to_surf` | دالة |
| `بيجامينو_مين_مين_عرض_جلب_حالة_حسب_يد` | `pygamenu.mainn.main.View.getStateById` | دالة |
| `بيجامينو_مين_مين_عرض_جلب_يليمينت_حسب_يد` | `pygamenu.mainn.main.View.getElementById` | دالة |
| `بيجامينو_مين_مين_عرض_حالة_اسيجن` | `pygamenu.mainn.main.View.stateAssign` | دالة |
| `بيجامينو_مين_مين_عرض_ريندير` | `pygamenu.mainn.main.View.Render` | دالة |
| `بيجامينو_مين_مين_عرض_سينك` | `pygamenu.mainn.main.View.sink` | دالة |
| `بيجامينو_مين_مين_عرض_سينك_حسب_واحد` | `pygamenu.mainn.main.View.sink_by_one` | دالة |
| `بيجامينو_مين_مين_عرض_كيل_يفينت_ليستينير` | `pygamenu.mainn.main.View.killEventListener` | دالة |
| `بيجامينو_مين_مين_عرض_نو_ريندير` | `pygamenu.mainn.main.View.noRender` | دالة |
| `بيجامينو_مين_مين_عرض_هويست` | `pygamenu.mainn.main.View.hoist` | دالة |
| `بيجامينو_مين_مين_عرض_هويست_حسب_واحد` | `pygamenu.mainn.main.View.hoist_by_one` | دالة |
| `بيجامينو_مين_مين_ينيتياليز` | `pygamenu.mainn.main.initialize` | دالة |
| `بيجامينو_مين_يفينتليستينير_يفينت_ليستينير` | `pygamenu.mainn.eventlistener.EventListener` | دالة |
| `بيجامينو_مين_يفينتليستينير_يفينت_ليستينير_أضف_رد_نداء` | `pygamenu.mainn.eventlistener.EventListener.add_callback` | دالة |
| `بيجامينو_مين_يفينتليستينير_يفينت_ليستينير_احذف_رد_نداء` | `pygamenu.mainn.eventlistener.EventListener.remove_callback` | دالة |
| `بيجامينو_مين_يفينتليستينير_يفينت_ليستينير_شغّل` | `pygamenu.mainn.eventlistener.EventListener.run` | دالة |
| `بيجامينو_وتيلس_تسجيل_ريسيت_سجل` | `pygamenu.utils.logging.reset_log` | دالة |
| `بيجامينو_وتيلس_تسجيل_سجل` | `pygamenu.utils.logging.log` | دالة |
| `بيجامينو_وتيلس_تسجيل_سجل_ليفيل` | `pygamenu.utils.logging.LogLevel` | دالة |
| `بيجامينو_كومبيلير_بمسكريبت_EXIT` | `pygamenu.compiler.pmscript.EXIT` | ثابت |
| `بيجامينو_كومبيلير_بمسكريبت_T_BACK` | `pygamenu.compiler.pmscript.T_BACK` | ثابت |
| `بيجامينو_كومبيلير_بمسكريبت_T_EQ` | `pygamenu.compiler.pmscript.T_EQ` | ثابت |
| `بيجامينو_كومبيلير_بمسكريبت_T_KW` | `pygamenu.compiler.pmscript.T_KW` | ثابت |
| `بيجامينو_كومبيلير_بمسكريبت_T_LBRCK` | `pygamenu.compiler.pmscript.T_LBRCK` | ثابت |
| `بيجامينو_كومبيلير_بمسكريبت_T_RBRCK` | `pygamenu.compiler.pmscript.T_RBRCK` | ثابت |
| `بيجامينو_كومبيلير_بمسكريبت_T_ادفانك` | `pygamenu.compiler.pmscript.T_ADVANCE` | ثابت |
| `بيجامينو_كومبيلير_بمسكريبت_T_داتافالوي` | `pygamenu.compiler.pmscript.T_DATAVALUE` | ثابت |
| `بيجامينو_كومبيلير_بمسكريبت_T_دولار` | `pygamenu.compiler.pmscript.T_DOLLAR` | ثابت |
| `بيجامينو_كومبيلير_بمسكريبت_T_سيميكولون` | `pygamenu.compiler.pmscript.T_SEMICOLON` | ثابت |
| `بيجامينو_كومبيلير_بمسكريبت_T_فسلاش` | `pygamenu.compiler.pmscript.T_FSLASH` | ثابت |
| `بيجامينو_كومبيلير_بمسكريبت_T_ناميفالوي` | `pygamenu.compiler.pmscript.T_NAMEVALUE` | ثابت |
| `بيجامينو_كومبيلير_بمسكريبت_كونتينوي` | `pygamenu.compiler.pmscript.CONTINUE` | ثابت |
| `بيجامينو_مين_يفينتليستينير_QUIT` | `pygamenu.mainn.eventlistener.QUIT` | ثابت |
