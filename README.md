# مكتبة miruvor للغة APL

مكتبة miruvor للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `miruvor`.

## التثبيت

```
عمار مكتبة تحميل miruvor
```

أو من داخل مشروعك:

```apl
استورد miruvor
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `miruvor`، فلازم تكون متسطبة:

```
pip install miruvor
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 31، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت` | `miruvor.async_client.AsyncMiruvorClient` | دالة |
| `ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت_أغلق` | `miruvor.async_client.AsyncMiruvorClient.close` | دالة |
| `ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت_ريتريف` | `miruvor.async_client.AsyncMiruvorClient.retrieve` | دالة |
| `ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت_ستور` | `miruvor.async_client.AsyncMiruvorClient.store` | دالة |
| `ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت_ستور_باتش` | `miruvor.async_client.AsyncMiruvorClient.store_batch` | دالة |
| `ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت_هيلث` | `miruvor.async_client.AsyncMiruvorClient.health` | دالة |
| `ميروفور_اسينك_كلينت_اسينك_ميروفور_كلينت_ينجيست` | `miruvor.async_client.AsyncMiruvorClient.ingest` | دالة |
| `ميروفور_كلينت_ميروفور_كلينت` | `miruvor.client.MiruvorClient` | دالة |
| `ميروفور_كلينت_ميروفور_كلينت_أغلق` | `miruvor.client.MiruvorClient.close` | دالة |
| `ميروفور_كلينت_ميروفور_كلينت_ريتريف` | `miruvor.client.MiruvorClient.retrieve` | دالة |
| `ميروفور_كلينت_ميروفور_كلينت_ستور` | `miruvor.client.MiruvorClient.store` | دالة |
| `ميروفور_كلينت_ميروفور_كلينت_ستور_باتش` | `miruvor.client.MiruvorClient.store_batch` | دالة |
| `ميروفور_كلينت_ميروفور_كلينت_هيلث` | `miruvor.client.MiruvorClient.health` | دالة |
| `ميروفور_كلينت_ميروفور_كلينت_ينجيست` | `miruvor.client.MiruvorClient.ingest` | دالة |
| `ميروفور_موديلس_ريتريف_ريسبونس` | `miruvor.models.RetrieveResponse` | دالة |
| `ميروفور_موديلس_ستور_ريسبونس` | `miruvor.models.StoreResponse` | دالة |
| `ميروفور_موديلس_ستور_ريكويست` | `miruvor.models.StoreRequest` | دالة |
| `ميروفور_موديلس_ستور_ريكويست_فاليدات_تاجس` | `miruvor.models.StoreRequest.validate_tags` | دالة |
| `ميروفور_موديلس_ستور_ريكويست_فاليدات_نص` | `miruvor.models.StoreRequest.validate_text` | دالة |
| `ميروفور_موديلس_ميموري` | `miruvor.models.Memory` | دالة |
| `ميروفور_موديلس_ينجيست_ريسبونس` | `miruvor.models.IngestResponse` | دالة |
| `ميروفور_موديلس_ينجيست_ريكويست` | `miruvor.models.IngestRequest` | دالة |
| `ميروفور_موديلس_ينجيست_ريكويست_فاليدات_بريوريتي` | `miruvor.models.IngestRequest.validate_priority` | دالة |
| `ميروفور_موديلس_ينجيست_ريكويست_فاليدات_كونتينت` | `miruvor.models.IngestRequest.validate_content` | دالة |
| `ميروفور_يكسيبتيونس_اوثوريزاتيون_خطأ` | `miruvor.exceptions.AuthorizationError` | دالة |
| `ميروفور_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `miruvor.exceptions.AuthenticationError` | دالة |
| `ميروفور_يكسيبتيونس_سيرفير_خطأ` | `miruvor.exceptions.ServerError` | دالة |
| `ميروفور_يكسيبتيونس_فاليداتيون_خطأ` | `miruvor.exceptions.ValidationError` | دالة |
| `ميروفور_يكسيبتيونس_معدل_حد_خطأ` | `miruvor.exceptions.RateLimitError` | دالة |
| `ميروفور_يكسيبتيونس_ميروفور_خطأ` | `miruvor.exceptions.MiruvorError` | دالة |
| `ميروفور_يكسيبتيونس_نوت_فاوند_خطأ` | `miruvor.exceptions.NotFoundError` | دالة |
| `ميروفور_اسينك_كلينت_افتراضي_BASE_URL` | `miruvor.async_client.DEFAULT_BASE_URL` | ثابت |
| `ميروفور_كلينت_افتراضي_BASE_URL` | `miruvor.client.DEFAULT_BASE_URL` | ثابت |
