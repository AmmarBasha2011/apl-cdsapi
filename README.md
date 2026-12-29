Last updated: 2026-12-04

# مكتبة cdsapi للغة APL

مكتبة cdsapi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cdsapi`.

## التثبيت

```
عمار مكتبة تحميل cdsapi
```

أو من داخل مشروعك:

```apl
استورد cdsapi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cdsapi`، فلازم تكون متسطبة:

```
pip install cdsapi
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 22، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كدسابي_ابي_إلى_JSON` | `cdsapi.api.toJSON` | دالة |
| `كدسابي_ابي_اقرأ_إعداد` | `cdsapi.api.read_config` | دالة |
| `كدسابي_ابي_بايتات_إلى_نص` | `cdsapi.api.bytes_to_string` | دالة |
| `كدسابي_ابي_جلب_ورل_مفتاح_فيريفي` | `cdsapi.api.get_url_key_verify` | دالة |
| `كدسابي_ابي_كلينت` | `cdsapi.api.Client` | دالة |
| `كدسابي_ابي_كلينت_خطأ` | `cdsapi.api.Client.error` | دالة |
| `كدسابي_ابي_كلينت_دونلود` | `cdsapi.api.Client.download` | دالة |
| `كدسابي_ابي_كلينت_ديبوج` | `cdsapi.api.Client.debug` | دالة |
| `كدسابي_ابي_كلينت_روبوست` | `cdsapi.api.Client.robust` | دالة |
| `كدسابي_ابي_كلينت_ريتريف` | `cdsapi.api.Client.retrieve` | دالة |
| `كدسابي_ابي_كلينت_ريموت` | `cdsapi.api.Client.remote` | دالة |
| `كدسابي_ابي_كلينت_ستاتوس` | `cdsapi.api.Client.status` | دالة |
| `كدسابي_ابي_كلينت_سيرفيك` | `cdsapi.api.Client.service` | دالة |
| `كدسابي_ابي_كلينت_معلومات` | `cdsapi.api.Client.info` | دالة |
| `كدسابي_ابي_كلينت_وارنينج` | `cdsapi.api.Client.warning` | دالة |
| `كدسابي_ابي_كلينت_وركفلو` | `cdsapi.api.Client.workflow` | دالة |
| `كدسابي_ابي_نتيجة` | `cdsapi.api.Result` | دالة |
| `كدسابي_ابي_نتيجة_إلى_JSON` | `cdsapi.api.Result.toJSON` | دالة |
| `كدسابي_ابي_نتيجة_احذف` | `cdsapi.api.Result.delete` | دالة |
| `كدسابي_ابي_نتيجة_تشيك` | `cdsapi.api.Result.check` | دالة |
| `كدسابي_ابي_نتيجة_حدّث` | `cdsapi.api.Result.update` | دالة |
| `كدسابي_ابي_نتيجة_دونلود` | `cdsapi.api.Result.download` | دالة |
