# Toolshop Automation

مشروع لاختبار واجهة متجر [Practice Software Testing](https://practicesoftwaretesting.com) آليًا باستخدام **Python** و**Selenium WebDriver** و**pytest**. يتضمن اختبارات لتسجيل الدخول، واستعراض المنتجات والبحث عنها وفرزها، وتفاصيل المنتج، وسلة التسوق، وخطوة فتح صفحة الدفع.

## المتطلبات

- Python مثبت على الجهاز.
- متصفح Chrome أو Firefox.
- اتصال بالإنترنت للوصول إلى الموقع.

يستخدم المشروع Selenium Manager لإدارة برنامج تشغيل المتصفح تلقائيًا في الإعدادات المدعومة من Selenium.

## التثبيت

من مجلد المشروع، أنشئ بيئة افتراضية وفعّلها:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

ثبّت الحزم:

```powershell
python -m pip install -r requirements.txt
```

## تشغيل الاختبارات

لتشغيل كل الاختبارات على Chrome بواجهة ظاهرة:

```powershell
pytest
```

اختيار المتصفح أو تشغيله دون واجهة:

```powershell
pytest --browser chrome
pytest --browser firefox
pytest --browser chrome --headless
```

لتشغيل مجموعة smoke فقط:

```powershell
pytest -m smoke
```

وتتوفر أيضًا العلامتان `regression` و`p1` و`p2` و`p3` لتحديد نوع الاختبارات أو أولويتها، مثل:

```powershell
pytest -m regression
pytest -m "smoke and p1"
```

## التقارير والسجلات

إعدادات `pytest.ini` تنشئ تلقائيًا:

- تقرير HTML في `reports/report.html`.
- تقرير JUnit XML في `reports/junit.xml`.
- صورًا ضمن `reports/screenshots/` للاختبارات التي تفشل أثناء الإعداد أو التنفيذ.
- سجلات تشغيل ضمن `logs/`.

## بنية المشروع

```text
config/                 خيارات إعداد المتصفحات
core/                   إنشاء WebDriver، وظائف الصفحات المشتركة، والتسجيل
data/test_data.json     بيانات الاختبار
pages/                  كلاسات صفحات الموقع (Page Object Model)
tests/                  اختبارات pytest
conftest.py             fixtures وإعداد pytest والتقاط الصور عند الفشل
pytest.ini              إعدادات pytest والعلامات والتقارير
test_logger.py          سكربت مستقل لتجربة فتح الموقع والتسجيل
```

## تصميم الاختبارات

تستخدم صفحات الموقع نمط **Page Object Model**: يحتوي كل كلاس في `pages/` على محددات عناصر الصفحة ودوال التفاعل معها. يرث معظمها من `BasePage` الذي يوفر الانتظار والنقر والكتابة وقراءة النصوص.

يجهّز `conftest.py` المتصفح والصفحات عبر fixtures. مثلًا، `home_page` يفتح الصفحة الرئيسية، و`product_details_page` يفتح أول منتج، و`cart_page` يضيف المنتج إلى السلة ثم يفتحها. بعد كل اختبار، تغلق fixture المتصفح.

## بيانات الدخول

تُقرأ بيانات المستخدم وعنوان الشحن من `data/test_data.json`. لا تضع كلمات مرور حقيقية أو بيانات شخصية في مستودع عام؛ استخدم بيانات اختبار مخصصة، وانقل الأسرار إلى متغيرات بيئة إذا كان المشروع سيُشارك أو يُنشر.

## سكربت التسجيل

`test_logger.py` ليس ضمن مجموعة الاختبارات الموجودة في مجلد `tests/`. عند تشغيله مباشرةً، يفتح Chrome بواجهة ظاهرة، يزور الموقع، ويسجل رسائل في ملف السجل، ثم يغلق المتصفح.
