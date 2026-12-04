"""مولّد تلقائياً — مكتبة dacite لـ APL.

مكتبة dacite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dacite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DACITE_FUNCS = {
    "داسيت_أنواع_هل_ينستانك": "dacite.types.is_instance",
    "داسيت_أنواع_يكستراكت_جينيريك": "dacite.types.extract_generic",
    "داسيت_إعداد_إعداد": "dacite.config.Config",
    "داسيت_إعداد_إعداد_هاشابل_فوروارد_ريفيرينسيس": "dacite.config.Config.hashable_forward_references",
    "داسيت_بيانات_بيانات": "dacite.data.Data",
    "داسيت_بيانات_بيانات_مفاتيح": "dacite.data.Data.keys",
    "داسيت_جينيريكس_جلب_فيلدس": "dacite.generics.get_fields",
    "داسيت_جينيريكس_جلب_كونكريت_نوع_هينتس": "dacite.generics.get_concrete_type_hints",
    "داسيت_جينيريكس_وريج": "dacite.generics.orig",
    "داسيت_داتاكلاسيس_افتراضي_قيمة_نوت_فاوند_خطأ": "dacite.dataclasses.DefaultValueNotFoundError",
    "داسيت_داتاكلاسيس_جلب_افتراضي_قيمة_فور_فيلد": "dacite.dataclasses.get_default_value_for_field",
    "داسيت_ذاكرة_مؤقتة_امسح_ذاكرة_مؤقتة": "dacite.cache.clear_cache",
    "داسيت_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة_حجم": "dacite.cache.get_cache_size",
    "داسيت_ذاكرة_مؤقتة_ضبط_ذاكرة_مؤقتة_حجم": "dacite.cache.set_cache_size",
    "داسيت_فروزين_قاموس_فروزين_قاموس": "dacite.frozen_dict.FrozenDict",
    "داسيت_فروزين_قاموس_فروزين_قاموس_انسخ": "dacite.frozen_dict.FrozenDict.copy",
    "داسيت_كور_فروم_قاموس": "dacite.core.from_dict",
    "داسيت_يكسيبتيونس_اتحاد_طابق_خطأ": "dacite.exceptions.UnionMatchError",
    "داسيت_يكسيبتيونس_داسيت_خطأ": "dacite.exceptions.DaciteError",
    "داسيت_يكسيبتيونس_داسيت_فيلد_خطأ": "dacite.exceptions.DaciteFieldError",
    "داسيت_يكسيبتيونس_داسيت_فيلد_خطأ_حدّث_مسار": "dacite.exceptions.DaciteFieldError.update_path",
    "داسيت_يكسيبتيونس_صارم_اتحاد_طابق_خطأ": "dacite.exceptions.StrictUnionMatchError",
    "داسيت_يكسيبتيونس_فوروارد_ريفيرينك_خطأ": "dacite.exceptions.ForwardReferenceError",
    "داسيت_يكسيبتيونس_ميسينج_قيمة_خطأ": "dacite.exceptions.MissingValueError",
    "داسيت_يكسيبتيونس_ورونج_نوع_خطأ": "dacite.exceptions.WrongTypeError",
    "داسيت_يكسيبتيونس_ونيكسبيكتيد_بيانات_خطأ": "dacite.exceptions.UnexpectedDataError",
}

DACITE_CONSTS = {
}

IMPORT_MODULES = ['dacite', 'dacite.cache', 'dacite.config', 'dacite.core', 'dacite.data', 'dacite.dataclasses', 'dacite.exceptions', 'dacite.frozen_dict', 'dacite.generics', 'dacite.types']
IMPORT_CHECK = r"(?<![\w.])(?:dacite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DACITE_HELP = [
    "# dacite - مكتبة dacite للغة APL",
]

_DACITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dacite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DACITE_CONSTS:
        return DACITE_CONSTS[word]
    if word in DACITE_FUNCS:
        return DACITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DACITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DACITE_TOKEN.sub(_dacite_replace, text)
