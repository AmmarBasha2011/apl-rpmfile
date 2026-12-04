"""مولّد تلقائياً — مكتبة rpmfile لـ APL.

مكتبة rpmfile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rpmfile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RPMFILE_FUNCS = {
    "ربمفيل_RPM_معلومات": "rpmfile.RPMInfo",
    "ربمفيل_RPM_ملف": "rpmfile.RPMFile",
    "ربمفيل_RPM_ملف_جيتميمبير": "rpmfile.RPMFile.getmember",
    "ربمفيل_RPM_ملف_جيتميمبيرس": "rpmfile.RPMFile.getmembers",
    "ربمفيل_RPM_ملف_يكستراكتفيل": "rpmfile.RPMFile.extractfile",
    "ربمفيل_افتح": "rpmfile.open",
    "ربمفيل_كبيوفيل_تشيك_مجموع_خطأ": "rpmfile.cpiofile.CheckSumError",
    "ربمفيل_كبيوفيل_ستروكت_أساس": "rpmfile.cpiofile.StructBase",
    "ربمفيل_كبيوفيل_ستروكت_أساس_أغلق_يناوغ": "rpmfile.cpiofile.StructBase.close_enough",
    "ربمفيل_كبيوفيل_ستروكت_أساس_باك": "rpmfile.cpiofile.StructBase.pack",
    "ربمفيل_كبيوفيل_ستروكت_أساس_باك_ينتو": "rpmfile.cpiofile.StructBase.pack_into",
    "ربمفيل_كبيوفيل_ستروكت_أساس_ونباك": "rpmfile.cpiofile.StructBase.unpack",
    "ربمفيل_كبيوفيل_ستروكت_أساس_ونباك_فروم": "rpmfile.cpiofile.StructBase.unpack_from",
    "ربمفيل_كبيوفيل_فاليد_ماجيك": "rpmfile.cpiofile.valid_magic",
    "ربمفيل_كبيوفيل_كبيو_خطأ": "rpmfile.cpiofile.CpioError",
    "ربمفيل_كبيوفيل_كبيو_ملف": "rpmfile.cpiofile.CpioFile",
    "ربمفيل_كبيوفيل_كبيو_ملف_أغلق": "rpmfile.cpiofile.CpioFile.close",
    "ربمفيل_كبيوفيل_كبيو_ملف_افتح": "rpmfile.cpiofile.CpioFile.open",
    "ربمفيل_كبيوفيل_كبيو_ملف_باك_ينتو": "rpmfile.cpiofile.CpioFile.pack_into",
    "ربمفيل_كبيوفيل_كبيو_ملف_جلب_ميمبير": "rpmfile.cpiofile.CpioFile.get_member",
    "ربمفيل_كبيوفيل_كبيو_ملف_ونباك_فروم": "rpmfile.cpiofile.CpioFile.unpack_from",
    "ربمفيل_كبيوفيل_كبيو_ميمبير": "rpmfile.cpiofile.CpioMember",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_32_ب": "rpmfile.cpiofile.CpioMember32b",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_32_ل": "rpmfile.cpiofile.CpioMember32l",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_CRC": "rpmfile.cpiofile.CpioMemberCRC",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_ODC": "rpmfile.cpiofile.CpioMemberODC",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_ODC_باك_ينتو": "rpmfile.cpiofile.CpioMemberODC.pack_into",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_ODC_ونباك_فروم": "rpmfile.cpiofile.CpioMemberODC.unpack_from",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_أغلق_يناوغ": "rpmfile.cpiofile.CpioMember.close_enough",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_باك_ينتو": "rpmfile.cpiofile.CpioMember.pack_into",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_بين": "rpmfile.cpiofile.CpioMemberBin",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_جديد": "rpmfile.cpiofile.CpioMemberNew",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_جديد_باك_ينتو": "rpmfile.cpiofile.CpioMemberNew.pack_into",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_جديد_ونباك_فروم": "rpmfile.cpiofile.CpioMemberNew.unpack_from",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_فاليد_ماجيك": "rpmfile.cpiofile.CpioMember.valid_magic",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_ونباك_فروم": "rpmfile.cpiofile.CpioMember.unpack_from",
    "ربمفيل_كبيوفيل_كبيو_ميمبير_ينكوديد_كلاس": "rpmfile.cpiofile.CpioMember.encoded_class",
    "ربمفيل_كبيوفيل_هل_كبيوفيل": "rpmfile.cpiofile.is_cpiofile",
    "ربمفيل_كبيوفيل_هيدير_خطأ": "rpmfile.cpiofile.HeaderError",
    "ربمفيل_كبيوفيل_ينفاليد_ملف_فورمات": "rpmfile.cpiofile.InvalidFileFormat",
    "ربمفيل_كبيوفيل_ينفاليد_ملف_فورمات_نول": "rpmfile.cpiofile.InvalidFileFormatNull",
    "ربمفيل_كلي_كونسول_سكريبت_ينتري_بوينت": "rpmfile.cli.console_script_entry_point",
    "ربمفيل_كلي_مين": "rpmfile.cli.main",
    "ربمفيل_مين": "rpmfile.main",
    "ربمفيل_نو_LZMA_مودول_خطأ": "rpmfile.NoLZMAModuleError",
    "ربمفيل_نو_بايتات_IO_خطأ": "rpmfile.NoBytesIOError",
    "ربمفيل_نو_زستاندارد_مودول_خطأ": "rpmfile.NoZSTANDARDModuleError",
    "ربمفيل_هيديرس_جلب_هيديرس": "rpmfile.headers.get_headers",
    "ربمفيل_هيديرس_مين": "rpmfile.headers.main",
    "ربمفيل_هيديرس_يكستراكت_اري": "rpmfile.headers.extract_array",
    "ربمفيل_هيديرس_يكستراكت_بيانات": "rpmfile.headers.extract_data",
    "ربمفيل_هيديرس_يكستراكت_بين": "rpmfile.headers.extract_bin",
    "ربمفيل_هيديرس_يكستراكت_صحيح_16": "rpmfile.headers.extract_int16",
    "ربمفيل_هيديرس_يكستراكت_صحيح_32": "rpmfile.headers.extract_int32",
    "ربمفيل_هيديرس_يكستراكت_نص": "rpmfile.headers.extract_string",
    "ربمفيل_هيديرس_يكستراكت_ي_18_نسترينج": "rpmfile.headers.extract_i18nstring",
    "ربمفيل_يرورس_RPM_خطأ": "rpmfile.errors.RPMError",
}

RPMFILE_CONSTS = {
    "ربمفيل_ربمديفس_MD5_SIZE": "rpmfile.rpmdefs.MD5_SIZE",
    "ربمفيل_ربمديفس_PGP_SIZE": "rpmfile.rpmdefs.PGP_SIZE",
    "ربمفيل_ربمديفس_RPM_DATA_TYPE_BIN": "rpmfile.rpmdefs.RPM_DATA_TYPE_BIN",
    "ربمفيل_ربمديفس_RPM_DATA_TYPE_CHAR": "rpmfile.rpmdefs.RPM_DATA_TYPE_CHAR",
    "ربمفيل_ربمديفس_RPM_DATA_TYPE_INT16": "rpmfile.rpmdefs.RPM_DATA_TYPE_INT16",
    "ربمفيل_ربمديفس_RPM_DATA_TYPE_INT32": "rpmfile.rpmdefs.RPM_DATA_TYPE_INT32",
    "ربمفيل_ربمديفس_RPM_DATA_TYPE_INT64": "rpmfile.rpmdefs.RPM_DATA_TYPE_INT64",
    "ربمفيل_ربمديفس_RPM_DATA_TYPE_INT8": "rpmfile.rpmdefs.RPM_DATA_TYPE_INT8",
    "ربمفيل_ربمديفس_RPM_DATA_TYPE_NULL": "rpmfile.rpmdefs.RPM_DATA_TYPE_NULL",
    "ربمفيل_ربمديفس_RPM_DATA_TYPE_نص": "rpmfile.rpmdefs.RPM_DATA_TYPE_STRING",
    "ربمفيل_ربمديفس_RPM_DATA_TYPE_نص_ARRAY": "rpmfile.rpmdefs.RPM_DATA_TYPE_STRING_ARRAY",
    "ربمفيل_ربمديفس_RPM_DATA_TYPE_ي18نسترينج_TYPE": "rpmfile.rpmdefs.RPM_DATA_TYPE_I18NSTRING_TYPE",
    "ربمفيل_ربمديفس_RPM_LEAD_MAGIC_رقم": "rpmfile.rpmdefs.RPM_LEAD_MAGIC_NUMBER",
    "ربمفيل_ربمديفس_RPM_هيدير_MAGIC_رقم": "rpmfile.rpmdefs.RPM_HEADER_MAGIC_NUMBER",
    "ربمفيل_ربمديفس_ربمتاج_ARCH": "rpmfile.rpmdefs.RPMTAG_ARCH",
    "ربمفيل_ربمديفس_ربمتاج_MAX_رقم": "rpmfile.rpmdefs.RPMTAG_MAX_NUMBER",
    "ربمفيل_ربمديفس_ربمتاج_MIN_رقم": "rpmfile.rpmdefs.RPMTAG_MIN_NUMBER",
    "ربمفيل_ربمديفس_ربمتاج_NAME": "rpmfile.rpmdefs.RPMTAG_NAME",
    "ربمفيل_ربمديفس_ربمتاج_URL": "rpmfile.rpmdefs.RPMTAG_URL",
    "ربمفيل_ربمديفس_ربمتاج_ديسكريبتيون": "rpmfile.rpmdefs.RPMTAG_DESCRIPTION",
    "ربمفيل_ربمديفس_ربمتاج_ريليس": "rpmfile.rpmdefs.RPMTAG_RELEASE",
    "ربمفيل_ربمديفس_ربمتاج_فيرسيون": "rpmfile.rpmdefs.RPMTAG_VERSION",
    "ربمفيل_ربمديفس_ربمتاج_كوبيريغت": "rpmfile.rpmdefs.RPMTAG_COPYRIGHT",
    "ربمفيل_ربمديفس_ربمسيجتاج_GPG": "rpmfile.rpmdefs.RPMSIGTAG_GPG",
    "ربمفيل_ربمديفس_ربمسيجتاج_LEMD5_1": "rpmfile.rpmdefs.RPMSIGTAG_LEMD5_1",
    "ربمفيل_ربمديفس_ربمسيجتاج_LEMD5_2": "rpmfile.rpmdefs.RPMSIGTAG_LEMD5_2",
    "ربمفيل_ربمديفس_ربمسيجتاج_MD5": "rpmfile.rpmdefs.RPMSIGTAG_MD5",
    "ربمفيل_ربمديفس_ربمسيجتاج_PGP": "rpmfile.rpmdefs.RPMSIGTAG_PGP",
    "ربمفيل_ربمديفس_ربمسيجتاج_PGP5": "rpmfile.rpmdefs.RPMSIGTAG_PGP5",
    "ربمفيل_ربمديفس_ربمسيجتاج_SIZE": "rpmfile.rpmdefs.RPMSIGTAG_SIZE",
}

IMPORT_MODULES = ['rpmfile', 'rpmfile.cli', 'rpmfile.cpiofile', 'rpmfile.errors', 'rpmfile.headers', 'rpmfile.rpmdefs']
IMPORT_CHECK = r"(?<![\w.])(?:rpmfile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RPMFILE_HELP = [
    "# rpmfile - مكتبة rpmfile للغة APL",
]

_RPMFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rpmfile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RPMFILE_CONSTS:
        return RPMFILE_CONSTS[word]
    if word in RPMFILE_FUNCS:
        return RPMFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RPMFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RPMFILE_TOKEN.sub(_rpmfile_replace, text)
