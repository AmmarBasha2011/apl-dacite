Last updated: 2026-12-04

# مكتبة dacite للغة APL

مكتبة dacite للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dacite`.

## التثبيت

```
عمار مكتبة تحميل dacite
```

أو من داخل مشروعك:

```apl
استورد dacite
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dacite`، فلازم تكون متسطبة:

```
pip install dacite
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 26، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داسيت_أنواع_هل_ينستانك` | `dacite.types.is_instance` | دالة |
| `داسيت_أنواع_يكستراكت_جينيريك` | `dacite.types.extract_generic` | دالة |
| `داسيت_إعداد_إعداد` | `dacite.config.Config` | دالة |
| `داسيت_إعداد_إعداد_هاشابل_فوروارد_ريفيرينسيس` | `dacite.config.Config.hashable_forward_references` | دالة |
| `داسيت_بيانات_بيانات` | `dacite.data.Data` | دالة |
| `داسيت_بيانات_بيانات_مفاتيح` | `dacite.data.Data.keys` | دالة |
| `داسيت_جينيريكس_جلب_فيلدس` | `dacite.generics.get_fields` | دالة |
| `داسيت_جينيريكس_جلب_كونكريت_نوع_هينتس` | `dacite.generics.get_concrete_type_hints` | دالة |
| `داسيت_جينيريكس_وريج` | `dacite.generics.orig` | دالة |
| `داسيت_داتاكلاسيس_افتراضي_قيمة_نوت_فاوند_خطأ` | `dacite.dataclasses.DefaultValueNotFoundError` | دالة |
| `داسيت_داتاكلاسيس_جلب_افتراضي_قيمة_فور_فيلد` | `dacite.dataclasses.get_default_value_for_field` | دالة |
| `داسيت_ذاكرة_مؤقتة_امسح_ذاكرة_مؤقتة` | `dacite.cache.clear_cache` | دالة |
| `داسيت_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة_حجم` | `dacite.cache.get_cache_size` | دالة |
| `داسيت_ذاكرة_مؤقتة_ضبط_ذاكرة_مؤقتة_حجم` | `dacite.cache.set_cache_size` | دالة |
| `داسيت_فروزين_قاموس_فروزين_قاموس` | `dacite.frozen_dict.FrozenDict` | دالة |
| `داسيت_فروزين_قاموس_فروزين_قاموس_انسخ` | `dacite.frozen_dict.FrozenDict.copy` | دالة |
| `داسيت_كور_فروم_قاموس` | `dacite.core.from_dict` | دالة |
| `داسيت_يكسيبتيونس_اتحاد_طابق_خطأ` | `dacite.exceptions.UnionMatchError` | دالة |
| `داسيت_يكسيبتيونس_داسيت_خطأ` | `dacite.exceptions.DaciteError` | دالة |
| `داسيت_يكسيبتيونس_داسيت_فيلد_خطأ` | `dacite.exceptions.DaciteFieldError` | دالة |
| `داسيت_يكسيبتيونس_داسيت_فيلد_خطأ_حدّث_مسار` | `dacite.exceptions.DaciteFieldError.update_path` | دالة |
| `داسيت_يكسيبتيونس_صارم_اتحاد_طابق_خطأ` | `dacite.exceptions.StrictUnionMatchError` | دالة |
| `داسيت_يكسيبتيونس_فوروارد_ريفيرينك_خطأ` | `dacite.exceptions.ForwardReferenceError` | دالة |
| `داسيت_يكسيبتيونس_ميسينج_قيمة_خطأ` | `dacite.exceptions.MissingValueError` | دالة |
| `داسيت_يكسيبتيونس_ورونج_نوع_خطأ` | `dacite.exceptions.WrongTypeError` | دالة |
| `داسيت_يكسيبتيونس_ونيكسبيكتيد_بيانات_خطأ` | `dacite.exceptions.UnexpectedDataError` | دالة |
