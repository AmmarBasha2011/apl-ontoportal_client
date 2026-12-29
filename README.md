Last updated: 2026-12-05

# مكتبة ontoportal_client للغة APL

مكتبة ontoportal_client للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ontoportal_client`.

## التثبيت

```
عمار مكتبة تحميل ontoportal_client
```

أو من داخل مشروعك:

```apl
استورد ontoportal_client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ontoportal_client`، فلازم تكون متسطبة:

```
pip install ontoportal_client
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 27، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونتوبورتال_كلينت_ابي_SIFR_بيو_بورتال_كلينت` | `ontoportal_client.api.SIFRBioPortalClient` | دالة |
| `ونتوبورتال_كلينت_ابي_اجرو_بورتال_كلينت` | `ontoportal_client.api.AgroPortalClient` | دالة |
| `ونتوبورتال_كلينت_ابي_بريكونفيجوريد_ونتو_بورتال_كلينت` | `ontoportal_client.api.PreconfiguredOntoPortalClient` | دالة |
| `ونتوبورتال_كلينت_ابي_بيو_بورتال_كلينت` | `ontoportal_client.api.BioPortalClient` | دالة |
| `ونتوبورتال_كلينت_ابي_بيو_ديف_بورتال` | `ontoportal_client.api.BioDivPortal` | دالة |
| `ونتوبورتال_كلينت_ابي_تيتشنو_بورتال` | `ontoportal_client.api.TechnoPortal` | دالة |
| `ونتوبورتال_كلينت_ابي_سوسيو_بورتال` | `ontoportal_client.api.SocioPortal` | دالة |
| `ونتوبورتال_كلينت_ابي_لوف_بورتال` | `ontoportal_client.api.LovPortal` | دالة |
| `ونتوبورتال_كلينت_ابي_مات_بورتال_كلينت` | `ontoportal_client.api.MatPortalClient` | دالة |
| `ونتوبورتال_كلينت_ابي_ميد_بورتال_كلينت` | `ontoportal_client.api.MedPortalClient` | دالة |
| `ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت` | `ontoportal_client.api.OntoPortalClient` | دالة |
| `ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_انوتات` | `ontoportal_client.api.OntoPortalClient.annotate` | دالة |
| `ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_انسيستورس` | `ontoportal_client.api.OntoPortalClient.get_ancestors` | دالة |
| `ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_جسون` | `ontoportal_client.api.OntoPortalClient.get_json` | دالة |
| `ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_ريسبونس` | `ontoportal_client.api.OntoPortalClient.get_response` | دالة |
| `ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_لاتيست_سوبميسيون` | `ontoportal_client.api.OntoPortalClient.get_latest_submission` | دالة |
| `ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_مابينجس` | `ontoportal_client.api.OntoPortalClient.get_mappings` | دالة |
| `ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_ونتولوجي_فيرسيونس` | `ontoportal_client.api.OntoPortalClient.get_ontology_versions` | دالة |
| `ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_ونتولوجيس` | `ontoportal_client.api.OntoPortalClient.get_ontologies` | دالة |
| `ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_سيرتش` | `ontoportal_client.api.OntoPortalClient.search` | دالة |
| `ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_سيرتش_باجيناتيد` | `ontoportal_client.api.OntoPortalClient.search_paginated` | دالة |
| `ونتوبورتال_كلينت_ابي_ونتوبورتال_استرو_كلينت` | `ontoportal_client.api.OntoportalAstroClient` | دالة |
| `ونتوبورتال_كلينت_ابي_يرث_بورتال` | `ontoportal_client.api.EarthPortal` | دالة |
| `ونتوبورتال_كلينت_ابي_يكو_بورتال_كلينت` | `ontoportal_client.api.EcoPortalClient` | دالة |
| `ونتوبورتال_كلينت_ابي_يندوستري_بورتال_كلينت` | `ontoportal_client.api.IndustryPortalClient` | دالة |
| `ونتوبورتال_كلينت_فيرسيون_جلب_جيت_هاش` | `ontoportal_client.version.get_git_hash` | دالة |
| `ونتوبورتال_كلينت_فيرسيون_جلب_فيرسيون` | `ontoportal_client.version.get_version` | دالة |
| `ونتوبورتال_كلينت_ابي_افتراضي_مهلة` | `ontoportal_client.api.DEFAULT_TIMEOUT` | ثابت |
| `ونتوبورتال_كلينت_فيرسيون_فيرسيون` | `ontoportal_client.version.VERSION` | ثابت |
| `ونتوبورتال_كلينت_كونستانتس_SIFR_بيوبورتال_BASE_URL` | `ontoportal_client.constants.SIFR_BIOPORTAL_BASE_URL` | ثابت |
| `ونتوبورتال_كلينت_كونستانتس_اجروبورتال_BASE_URL` | `ontoportal_client.constants.AGROPORTAL_BASE_URL` | ثابت |
| `ونتوبورتال_كلينت_كونستانتس_بيوبورتال_BASE_URL` | `ontoportal_client.constants.BIOPORTAL_BASE_URL` | ثابت |
| `ونتوبورتال_كلينت_كونستانتس_بيوديفبورتال_BASE_URL` | `ontoportal_client.constants.BIODIVPORTAL_BASE_URL` | ثابت |
| `ونتوبورتال_كلينت_كونستانتس_تيتشنوبورتال_BASE_URL` | `ontoportal_client.constants.TECHNOPORTAL_BASE_URL` | ثابت |
| `ونتوبورتال_كلينت_كونستانتس_سوسيوبورتال_BASE_URL` | `ontoportal_client.constants.SOCIOPORTAL_BASE_URL` | ثابت |
| `ونتوبورتال_كلينت_كونستانتس_لوفبورتال_BASE_URL` | `ontoportal_client.constants.LOVPORTAL_BASE_URL` | ثابت |
| `ونتوبورتال_كلينت_كونستانتس_ماتبورتال_BASE_URL` | `ontoportal_client.constants.MATPORTAL_BASE_URL` | ثابت |
| `ونتوبورتال_كلينت_كونستانتس_ميدبورتال_BASE_URL` | `ontoportal_client.constants.MEDPORTAL_BASE_URL` | ثابت |
| `ونتوبورتال_كلينت_كونستانتس_ونتوبورتال_ASTRO_BASE_URL` | `ontoportal_client.constants.ONTOPORTAL_ASTRO_BASE_URL` | ثابت |
| `ونتوبورتال_كلينت_كونستانتس_يرثبورتال_BASE_URL` | `ontoportal_client.constants.EARTHPORTAL_BASE_URL` | ثابت |
| `ونتوبورتال_كلينت_كونستانتس_يكوبورتال_BASE_URL` | `ontoportal_client.constants.ECOPORTAL_BASE_URL` | ثابت |
| `ونتوبورتال_كلينت_كونستانتس_يندوستريبورتال_BASE_URL` | `ontoportal_client.constants.INDUSTRYPORTAL_BASE_URL` | ثابت |
