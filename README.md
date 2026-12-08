# مكتبة aqdefreader للغة APL

مكتبة aqdefreader للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aqdefreader`.

## التثبيت

```
عمار مكتبة تحميل aqdefreader
```

أو من داخل مشروعك:

```apl
استورد aqdefreader
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aqdefreader`، فلازم تكون متسطبة:

```
pip install aqdefreader
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 23، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اقديفريدير_تشاراكتيريستيك_تشاراكتيريستيك` | `aqdefreader.characteristic.Characteristic` | دالة |
| `اقديفريدير_تشاراكتيريستيك_تشاراكتيريستيك_جلب_آخر_ميسوريمينت` | `aqdefreader.characteristic.Characteristic.get_last_measurement` | دالة |
| `اقديفريدير_تشاراكتيريستيك_تشاراكتيريستيك_جلب_بيانات` | `aqdefreader.characteristic.Characteristic.get_data` | دالة |
| `اقديفريدير_تشاراكتيريستيك_تشاراكتيريستيك_جلب_بيانات_مفاتيح` | `aqdefreader.characteristic.Characteristic.get_data_keys` | دالة |
| `اقديفريدير_تشاراكتيريستيك_تشاراكتيريستيك_جلب_ميسوريمينتس` | `aqdefreader.characteristic.Characteristic.get_measurements` | دالة |
| `اقديفريدير_تشاراكتيريستيك_تشاراكتيريستيك_ضبط_بيانات` | `aqdefreader.characteristic.Characteristic.set_data` | دالة |
| `اقديفريدير_جزء_جزء` | `aqdefreader.part.Part` | دالة |
| `اقديفريدير_جزء_جزء_جلب_بيانات` | `aqdefreader.part.Part.get_data` | دالة |
| `اقديفريدير_جزء_جزء_جلب_تشاراكتيريستيك_حسب_فهرس` | `aqdefreader.part.Part.get_characteristic_by_index` | دالة |
| `اقديفريدير_جزء_جزء_جلب_تشاراكتيريستيكس` | `aqdefreader.part.Part.get_characteristics` | دالة |
| `اقديفريدير_جزء_جزء_جلب_جزء_نو` | `aqdefreader.part.Part.get_part_no` | دالة |
| `اقديفريدير_جزء_جزء_ضبط_بيانات` | `aqdefreader.part.Part.set_data` | دالة |
| `اقديفريدير_جزء_جزء_يحتوي_تشاراكتيريستيك` | `aqdefreader.part.Part.contains_characteristic` | دالة |
| `اقديفريدير_ملف_دفق_ملف` | `aqdefreader.file.DfqFile` | دالة |
| `اقديفريدير_ملف_دفق_ملف_جزء_عدد` | `aqdefreader.file.DfqFile.part_count` | دالة |
| `اقديفريدير_ملف_دفق_ملف_جلب_أجزاء` | `aqdefreader.file.DfqFile.get_parts` | دالة |
| `اقديفريدير_ملف_دفق_ملف_جلب_جزء` | `aqdefreader.file.DfqFile.get_part` | دالة |
| `اقديفريدير_ميسوريمينت_ميسوريمينت` | `aqdefreader.measurement.Measurement` | دالة |
| `اقديفريدير_ميسوريمينت_ميسوريمينت_اس_ديكتيوناري` | `aqdefreader.measurement.Measurement.as_dictionary` | دالة |
| `اقديفريدير_ميسوريمينت_ميسوريمينت_اس_قيمة_ديكتيوناري` | `aqdefreader.measurement.Measurement.as_value_dictionary` | دالة |
| `اقديفريدير_وبيراتيونس_إنشاء_تشاراكتيريستيك_داتافرام` | `aqdefreader.operations.create_characteristic_dataframe` | دالة |
| `اقديفريدير_وبيراتيونس_إنشاء_كولومن_داتافرام` | `aqdefreader.operations.create_column_dataframe` | دالة |
| `اقديفريدير_وبيراتيونس_اقرأ_دفق_ملف` | `aqdefreader.operations.read_dfq_file` | دالة |
