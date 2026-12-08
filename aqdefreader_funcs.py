"""مولّد تلقائياً — مكتبة aqdefreader لـ APL.

مكتبة aqdefreader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aqdefreader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AQDEFREADER_FUNCS = {
    "اقديفريدير_تشاراكتيريستيك_تشاراكتيريستيك": "aqdefreader.characteristic.Characteristic",
    "اقديفريدير_تشاراكتيريستيك_تشاراكتيريستيك_جلب_آخر_ميسوريمينت": "aqdefreader.characteristic.Characteristic.get_last_measurement",
    "اقديفريدير_تشاراكتيريستيك_تشاراكتيريستيك_جلب_بيانات": "aqdefreader.characteristic.Characteristic.get_data",
    "اقديفريدير_تشاراكتيريستيك_تشاراكتيريستيك_جلب_بيانات_مفاتيح": "aqdefreader.characteristic.Characteristic.get_data_keys",
    "اقديفريدير_تشاراكتيريستيك_تشاراكتيريستيك_جلب_ميسوريمينتس": "aqdefreader.characteristic.Characteristic.get_measurements",
    "اقديفريدير_تشاراكتيريستيك_تشاراكتيريستيك_ضبط_بيانات": "aqdefreader.characteristic.Characteristic.set_data",
    "اقديفريدير_جزء_جزء": "aqdefreader.part.Part",
    "اقديفريدير_جزء_جزء_جلب_بيانات": "aqdefreader.part.Part.get_data",
    "اقديفريدير_جزء_جزء_جلب_تشاراكتيريستيك_حسب_فهرس": "aqdefreader.part.Part.get_characteristic_by_index",
    "اقديفريدير_جزء_جزء_جلب_تشاراكتيريستيكس": "aqdefreader.part.Part.get_characteristics",
    "اقديفريدير_جزء_جزء_جلب_جزء_نو": "aqdefreader.part.Part.get_part_no",
    "اقديفريدير_جزء_جزء_ضبط_بيانات": "aqdefreader.part.Part.set_data",
    "اقديفريدير_جزء_جزء_يحتوي_تشاراكتيريستيك": "aqdefreader.part.Part.contains_characteristic",
    "اقديفريدير_ملف_دفق_ملف": "aqdefreader.file.DfqFile",
    "اقديفريدير_ملف_دفق_ملف_جزء_عدد": "aqdefreader.file.DfqFile.part_count",
    "اقديفريدير_ملف_دفق_ملف_جلب_أجزاء": "aqdefreader.file.DfqFile.get_parts",
    "اقديفريدير_ملف_دفق_ملف_جلب_جزء": "aqdefreader.file.DfqFile.get_part",
    "اقديفريدير_ميسوريمينت_ميسوريمينت": "aqdefreader.measurement.Measurement",
    "اقديفريدير_ميسوريمينت_ميسوريمينت_اس_ديكتيوناري": "aqdefreader.measurement.Measurement.as_dictionary",
    "اقديفريدير_ميسوريمينت_ميسوريمينت_اس_قيمة_ديكتيوناري": "aqdefreader.measurement.Measurement.as_value_dictionary",
    "اقديفريدير_وبيراتيونس_إنشاء_تشاراكتيريستيك_داتافرام": "aqdefreader.operations.create_characteristic_dataframe",
    "اقديفريدير_وبيراتيونس_إنشاء_كولومن_داتافرام": "aqdefreader.operations.create_column_dataframe",
    "اقديفريدير_وبيراتيونس_اقرأ_دفق_ملف": "aqdefreader.operations.read_dfq_file",
}

AQDEFREADER_CONSTS = {
}

IMPORT_MODULES = ['aqdefreader', 'aqdefreader.characteristic', 'aqdefreader.file', 'aqdefreader.measurement', 'aqdefreader.operations', 'aqdefreader.part']
IMPORT_CHECK = r"(?<![\w.])(?:aqdefreader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AQDEFREADER_HELP = [
    "# aqdefreader - مكتبة aqdefreader للغة APL",
]

_AQDEFREADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aqdefreader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AQDEFREADER_CONSTS:
        return AQDEFREADER_CONSTS[word]
    if word in AQDEFREADER_FUNCS:
        return AQDEFREADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AQDEFREADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AQDEFREADER_TOKEN.sub(_aqdefreader_replace, text)
