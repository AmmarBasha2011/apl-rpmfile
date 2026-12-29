Last updated: 2026-12-04

# مكتبة rpmfile للغة APL

مكتبة rpmfile للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rpmfile`.

## التثبيت

```
عمار مكتبة تحميل rpmfile
```

أو من داخل مشروعك:

```apl
استورد rpmfile
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rpmfile`، فلازم تكون متسطبة:

```
pip install rpmfile
```

## الكلمات اللي بتضيفها

**87 عنصراً عربياً** (الدوال: 57، الثوابت: 30).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ربمفيل_RPM_معلومات` | `rpmfile.RPMInfo` | دالة |
| `ربمفيل_RPM_ملف` | `rpmfile.RPMFile` | دالة |
| `ربمفيل_RPM_ملف_جيتميمبير` | `rpmfile.RPMFile.getmember` | دالة |
| `ربمفيل_RPM_ملف_جيتميمبيرس` | `rpmfile.RPMFile.getmembers` | دالة |
| `ربمفيل_RPM_ملف_يكستراكتفيل` | `rpmfile.RPMFile.extractfile` | دالة |
| `ربمفيل_افتح` | `rpmfile.open` | دالة |
| `ربمفيل_كبيوفيل_تشيك_مجموع_خطأ` | `rpmfile.cpiofile.CheckSumError` | دالة |
| `ربمفيل_كبيوفيل_ستروكت_أساس` | `rpmfile.cpiofile.StructBase` | دالة |
| `ربمفيل_كبيوفيل_ستروكت_أساس_أغلق_يناوغ` | `rpmfile.cpiofile.StructBase.close_enough` | دالة |
| `ربمفيل_كبيوفيل_ستروكت_أساس_باك` | `rpmfile.cpiofile.StructBase.pack` | دالة |
| `ربمفيل_كبيوفيل_ستروكت_أساس_باك_ينتو` | `rpmfile.cpiofile.StructBase.pack_into` | دالة |
| `ربمفيل_كبيوفيل_ستروكت_أساس_ونباك` | `rpmfile.cpiofile.StructBase.unpack` | دالة |
| `ربمفيل_كبيوفيل_ستروكت_أساس_ونباك_فروم` | `rpmfile.cpiofile.StructBase.unpack_from` | دالة |
| `ربمفيل_كبيوفيل_فاليد_ماجيك` | `rpmfile.cpiofile.valid_magic` | دالة |
| `ربمفيل_كبيوفيل_كبيو_خطأ` | `rpmfile.cpiofile.CpioError` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ملف` | `rpmfile.cpiofile.CpioFile` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ملف_أغلق` | `rpmfile.cpiofile.CpioFile.close` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ملف_افتح` | `rpmfile.cpiofile.CpioFile.open` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ملف_باك_ينتو` | `rpmfile.cpiofile.CpioFile.pack_into` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ملف_جلب_ميمبير` | `rpmfile.cpiofile.CpioFile.get_member` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ملف_ونباك_فروم` | `rpmfile.cpiofile.CpioFile.unpack_from` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير` | `rpmfile.cpiofile.CpioMember` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_32_ب` | `rpmfile.cpiofile.CpioMember32b` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_32_ل` | `rpmfile.cpiofile.CpioMember32l` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_CRC` | `rpmfile.cpiofile.CpioMemberCRC` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_ODC` | `rpmfile.cpiofile.CpioMemberODC` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_ODC_باك_ينتو` | `rpmfile.cpiofile.CpioMemberODC.pack_into` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_ODC_ونباك_فروم` | `rpmfile.cpiofile.CpioMemberODC.unpack_from` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_أغلق_يناوغ` | `rpmfile.cpiofile.CpioMember.close_enough` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_باك_ينتو` | `rpmfile.cpiofile.CpioMember.pack_into` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_بين` | `rpmfile.cpiofile.CpioMemberBin` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_جديد` | `rpmfile.cpiofile.CpioMemberNew` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_جديد_باك_ينتو` | `rpmfile.cpiofile.CpioMemberNew.pack_into` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_جديد_ونباك_فروم` | `rpmfile.cpiofile.CpioMemberNew.unpack_from` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_فاليد_ماجيك` | `rpmfile.cpiofile.CpioMember.valid_magic` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_ونباك_فروم` | `rpmfile.cpiofile.CpioMember.unpack_from` | دالة |
| `ربمفيل_كبيوفيل_كبيو_ميمبير_ينكوديد_كلاس` | `rpmfile.cpiofile.CpioMember.encoded_class` | دالة |
| `ربمفيل_كبيوفيل_هل_كبيوفيل` | `rpmfile.cpiofile.is_cpiofile` | دالة |
| `ربمفيل_كبيوفيل_هيدير_خطأ` | `rpmfile.cpiofile.HeaderError` | دالة |
| `ربمفيل_كبيوفيل_ينفاليد_ملف_فورمات` | `rpmfile.cpiofile.InvalidFileFormat` | دالة |
| `ربمفيل_كبيوفيل_ينفاليد_ملف_فورمات_نول` | `rpmfile.cpiofile.InvalidFileFormatNull` | دالة |
| `ربمفيل_كلي_كونسول_سكريبت_ينتري_بوينت` | `rpmfile.cli.console_script_entry_point` | دالة |
| `ربمفيل_كلي_مين` | `rpmfile.cli.main` | دالة |
| `ربمفيل_مين` | `rpmfile.main` | دالة |
| `ربمفيل_نو_LZMA_مودول_خطأ` | `rpmfile.NoLZMAModuleError` | دالة |
| `ربمفيل_نو_بايتات_IO_خطأ` | `rpmfile.NoBytesIOError` | دالة |
| `ربمفيل_نو_زستاندارد_مودول_خطأ` | `rpmfile.NoZSTANDARDModuleError` | دالة |
| `ربمفيل_هيديرس_جلب_هيديرس` | `rpmfile.headers.get_headers` | دالة |
| `ربمفيل_هيديرس_مين` | `rpmfile.headers.main` | دالة |
| `ربمفيل_هيديرس_يكستراكت_اري` | `rpmfile.headers.extract_array` | دالة |
| `ربمفيل_هيديرس_يكستراكت_بيانات` | `rpmfile.headers.extract_data` | دالة |
| `ربمفيل_هيديرس_يكستراكت_بين` | `rpmfile.headers.extract_bin` | دالة |
| `ربمفيل_هيديرس_يكستراكت_صحيح_16` | `rpmfile.headers.extract_int16` | دالة |
| `ربمفيل_هيديرس_يكستراكت_صحيح_32` | `rpmfile.headers.extract_int32` | دالة |
| `ربمفيل_هيديرس_يكستراكت_نص` | `rpmfile.headers.extract_string` | دالة |
| `ربمفيل_هيديرس_يكستراكت_ي_18_نسترينج` | `rpmfile.headers.extract_i18nstring` | دالة |
| `ربمفيل_يرورس_RPM_خطأ` | `rpmfile.errors.RPMError` | دالة |
| `ربمفيل_ربمديفس_MD5_SIZE` | `rpmfile.rpmdefs.MD5_SIZE` | ثابت |
| `ربمفيل_ربمديفس_PGP_SIZE` | `rpmfile.rpmdefs.PGP_SIZE` | ثابت |
| `ربمفيل_ربمديفس_RPM_DATA_TYPE_BIN` | `rpmfile.rpmdefs.RPM_DATA_TYPE_BIN` | ثابت |
| `ربمفيل_ربمديفس_RPM_DATA_TYPE_CHAR` | `rpmfile.rpmdefs.RPM_DATA_TYPE_CHAR` | ثابت |
| `ربمفيل_ربمديفس_RPM_DATA_TYPE_INT16` | `rpmfile.rpmdefs.RPM_DATA_TYPE_INT16` | ثابت |
| `ربمفيل_ربمديفس_RPM_DATA_TYPE_INT32` | `rpmfile.rpmdefs.RPM_DATA_TYPE_INT32` | ثابت |
| `ربمفيل_ربمديفس_RPM_DATA_TYPE_INT64` | `rpmfile.rpmdefs.RPM_DATA_TYPE_INT64` | ثابت |
| `ربمفيل_ربمديفس_RPM_DATA_TYPE_INT8` | `rpmfile.rpmdefs.RPM_DATA_TYPE_INT8` | ثابت |
| `ربمفيل_ربمديفس_RPM_DATA_TYPE_NULL` | `rpmfile.rpmdefs.RPM_DATA_TYPE_NULL` | ثابت |
| `ربمفيل_ربمديفس_RPM_DATA_TYPE_نص` | `rpmfile.rpmdefs.RPM_DATA_TYPE_STRING` | ثابت |
| `ربمفيل_ربمديفس_RPM_DATA_TYPE_نص_ARRAY` | `rpmfile.rpmdefs.RPM_DATA_TYPE_STRING_ARRAY` | ثابت |
| `ربمفيل_ربمديفس_RPM_DATA_TYPE_ي18نسترينج_TYPE` | `rpmfile.rpmdefs.RPM_DATA_TYPE_I18NSTRING_TYPE` | ثابت |
| `ربمفيل_ربمديفس_RPM_LEAD_MAGIC_رقم` | `rpmfile.rpmdefs.RPM_LEAD_MAGIC_NUMBER` | ثابت |
| `ربمفيل_ربمديفس_RPM_هيدير_MAGIC_رقم` | `rpmfile.rpmdefs.RPM_HEADER_MAGIC_NUMBER` | ثابت |
| `ربمفيل_ربمديفس_ربمتاج_ARCH` | `rpmfile.rpmdefs.RPMTAG_ARCH` | ثابت |
| `ربمفيل_ربمديفس_ربمتاج_MAX_رقم` | `rpmfile.rpmdefs.RPMTAG_MAX_NUMBER` | ثابت |
| `ربمفيل_ربمديفس_ربمتاج_MIN_رقم` | `rpmfile.rpmdefs.RPMTAG_MIN_NUMBER` | ثابت |
| `ربمفيل_ربمديفس_ربمتاج_NAME` | `rpmfile.rpmdefs.RPMTAG_NAME` | ثابت |
| `ربمفيل_ربمديفس_ربمتاج_URL` | `rpmfile.rpmdefs.RPMTAG_URL` | ثابت |
| `ربمفيل_ربمديفس_ربمتاج_ديسكريبتيون` | `rpmfile.rpmdefs.RPMTAG_DESCRIPTION` | ثابت |
| `ربمفيل_ربمديفس_ربمتاج_ريليس` | `rpmfile.rpmdefs.RPMTAG_RELEASE` | ثابت |
| `ربمفيل_ربمديفس_ربمتاج_فيرسيون` | `rpmfile.rpmdefs.RPMTAG_VERSION` | ثابت |
| `ربمفيل_ربمديفس_ربمتاج_كوبيريغت` | `rpmfile.rpmdefs.RPMTAG_COPYRIGHT` | ثابت |
| `ربمفيل_ربمديفس_ربمسيجتاج_GPG` | `rpmfile.rpmdefs.RPMSIGTAG_GPG` | ثابت |
| `ربمفيل_ربمديفس_ربمسيجتاج_LEMD5_1` | `rpmfile.rpmdefs.RPMSIGTAG_LEMD5_1` | ثابت |
| `ربمفيل_ربمديفس_ربمسيجتاج_LEMD5_2` | `rpmfile.rpmdefs.RPMSIGTAG_LEMD5_2` | ثابت |
| `ربمفيل_ربمديفس_ربمسيجتاج_MD5` | `rpmfile.rpmdefs.RPMSIGTAG_MD5` | ثابت |
| `ربمفيل_ربمديفس_ربمسيجتاج_PGP` | `rpmfile.rpmdefs.RPMSIGTAG_PGP` | ثابت |
| `ربمفيل_ربمديفس_ربمسيجتاج_PGP5` | `rpmfile.rpmdefs.RPMSIGTAG_PGP5` | ثابت |
| `ربمفيل_ربمديفس_ربمسيجتاج_SIZE` | `rpmfile.rpmdefs.RPMSIGTAG_SIZE` | ثابت |
