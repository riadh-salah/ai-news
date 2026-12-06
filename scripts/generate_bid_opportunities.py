#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate numbered Arabic HTML prospect files for a tender-management system."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "bid-opportunities"
MISSING = "غير منشور"

PROSPECTS = [
    {
        "slug": "al-dawaa",
        "name_ar": "شركة الدواء للخدمات الطبية",
        "name_en": "Al-Dawaa Medical Services",
        "city": "الدمام / الخبر",
        "sector": "تجزئة صحية وصيدليات",
        "fit": "عالية",
        "contact": "إدارة المناقصات",
        "title": "قسم المناقصات",
        "phone": "920000838",
        "mobile": "0569766000",
        "mobile_note": "منشور كرقم مسؤول قسم التأمين داخل إعلان مناقصة",
        "email": "tenders@al-dawaa.com.sa",
        "email_alt": "info@al-dawaa.com.sa · tenders-it@al-dawaa.com.sa",
        "why": "تنشر الشركة مناقصات مفتوحة على موقعها لأعمال التشطيب والدعاية وتقنية المعلومات والتأمين والسفر، وتطلب العروض على بريد المناقصات. هذا نمط شراء متكرر يناسب منظومة تدير الإعلان والاستفسار والتقييم بدل المظاريف اليدوية.",
        "note": "الهاتف الموحّد في تذييل صفحة المناقصات. جوال قسم التأمين خاص بمناقصات التأمين وليس بكل المناقصات.",
        "source": "https://www.al-dawaa.com.sa/ar/tenders/",
        "site": "https://www.al-dawaa.com.sa/",
    },
    {
        "slug": "maaden",
        "name_ar": "شركة التعدين العربية السعودية (معادن)",
        "name_en": "Maaden",
        "city": "الرياض",
        "sector": "التعدين والمعادن",
        "fit": "عالية",
        "contact": "فريق علاقات الموردين",
        "title": "Supplier Relationship Management",
        "phone": "+966 11 874 8000",
        "mobile": MISSING,
        "email": "srm@maaden.com.sa",
        "email_alt": "corpstrategicaffairs@maaden.com.sa",
        "why": "تدير بوابة موردين للتسجيل وشبكة SAP وبرنامج إدارة المقاولين. فرصة لمنظومة تتكامل مع البوابة القائمة أو تغطي دورة المناقصة قبل الترسية.",
        "note": "البريد من بوابة الموردين. الهاتف من صفحة التواصل الرسمية.",
        "source": "https://www.maaden.com/supplier-portal",
        "site": "https://www.maaden.com/connect-engage",
    },
    {
        "slug": "sec",
        "name_ar": "الشركة السعودية للكهرباء",
        "name_en": "Saudi Electricity Company",
        "city": "الرياض",
        "sector": "الكهرباء والبنية",
        "fit": "متوسطة",
        "contact": "مكتب خدمة الموردين",
        "title": "متابعة التسجيل في نظام المنافسات",
        "phone": "920000222 تحويلة 444 ثم 2",
        "mobile": MISSING,
        "email": "SRMSupport@se.com.sa",
        "email_alt": "MVRQD@se.com.sa",
        "why": "تشغّل نظام e-Bid وSAP Ariba لتسجيل الموردين والتأهيل والفواتير. العميل الأنسب إذا كان العرض تكاملاً أو استبدالاً لمنظومة قائمة، لا أول نظام مناقصات.",
        "note": "خط أعطال نظام المزايدة المنشور: 011-8076777.",
        "source": "https://www.se.com.sa/e-bid",
        "site": "https://www.se.com.sa/",
    },
    {
        "slug": "sabic",
        "name_ar": "الشركة السعودية للصناعات الأساسية (سابك)",
        "name_en": "SABIC",
        "city": "الرياض",
        "sector": "البتروكيماويات",
        "fit": "متوسطة",
        "contact": "مركز اتصال الموردين",
        "title": "Supplier Call Center",
        "phone": "920029111",
        "mobile": MISSING,
        "email": "info@sabic.com",
        "email_alt": "دولي للموردين: +966 13 350 6881",
        "why": "تشغّل تسجيل موردين عبر Ariba ومركز اتصال للموردين. مناسبة لحل يكمّل دورة التأهيل والمناقصة القائمة.",
        "note": "info@sabic.com بريد عام من صفحة التواصل. قناة المشتريات الأدق هي مركز اتصال الموردين.",
        "source": "https://supplier.sabic.com/contactSsrs.aspx",
        "site": "https://www.sabic.com/en/contact",
    },
    {
        "slug": "aramco",
        "name_ar": "أرامكو السعودية",
        "name_en": "Saudi Aramco",
        "city": "الظهران",
        "sector": "الطاقة",
        "fit": "متوسطة",
        "contact": "مكتب دعم الموردين",
        "title": "Supplier Helpdesk",
        "phone": "800 116 1168",
        "mobile": MISSING,
        "email": "SupplierHelpDesk@aramco.com",
        "email_alt": "portal-registration@aramco.com · دولي: +966 11 297 8950",
        "why": "تنشر مكتب دعم الموردين وتسجيل البوابة وتأهيل موردي الخدمات. منظومة شراء ناضجة، والفرصة في التكامل أو طبقة إدارة مناقصات فوق البوابة.",
        "note": "لا يُستخدم بريد الإعلام أو الموارد البشرية للتواصل التجاري عن المنظومة.",
        "source": "https://www.aramco.com/en/contact-us",
        "site": "https://www.aramco.com/",
    },
    {
        "slug": "nupco",
        "name_ar": "الشركة الوطنية للشراء الموحد (نوبكو)",
        "name_en": "NUPCO",
        "city": "الرياض",
        "sector": "شراء صحي موحد",
        "fit": "متوسطة",
        "contact": "مركز التواصل",
        "title": "قناة التواصل العامة",
        "phone": "+966 9200 18184",
        "mobile": MISSING,
        "email": "info@nupco.com",
        "email_alt": MISSING,
        "why": "تطرح منافسات أدوية ومستلزمات واتفاقيات إطارية على منصتها. هي مشغّل مناقصات وطني، فالفرصة في تطوير المنصة الحالية لا في بيع أول نظام.",
        "note": "البيانات من صفحة اتصل بنا الرسمية.",
        "source": "https://www.nupco.com/en/contact-us/",
        "site": "https://www.nupco.com/",
    },
    {
        "slug": "nwc",
        "name_ar": "شركة المياه الوطنية",
        "name_en": "National Water Company",
        "city": "الرياض",
        "sector": "المياه والصرف الصحي",
        "fit": "عالية",
        "contact": "قسم علاقات الموردين",
        "title": "تسجيل الموردين والتأهيل",
        "phone": "8004411110",
        "mobile": MISSING,
        "email": "S-Registration@nwc.com.sa",
        "email_alt": "ظهر أيضاً في إعلان منافسة: Spq@nwc.com.sa",
        "why": "لديها قسم علاقات موردين وتسجيل وتأهيل ومنافسات منشورة. حجم المشاريع يجعل منظومة إدارة المناقصات مناسبة إذا كانت الدورة ما زالت موزعة بين البوابة والمراسلات.",
        "note": "الهاتف من صفحة الخصوصية الرسمية في ديسمبر 2025. بريد التسجيل من صفحة علاقات الموردين.",
        "source": "https://www.nwc.com.sa/EN/BusinessSector/VendorsRelationships/Pages/default.aspx",
        "site": "https://www.nwc.com.sa/",
    },
    {
        "slug": "wttco",
        "name_ar": "شركة نقل المياه",
        "name_en": "WTCO",
        "city": "الرياض",
        "sector": "نقل المياه",
        "fit": "عالية",
        "contact": "علاقات الموردين وسلسلة الإمداد",
        "title": "Supplier Relationship",
        "phone": "+966 11 442 6666",
        "mobile": MISSING,
        "email": "SupplyChain@wtco.com.sa",
        "email_alt": "wccm@wtco.com.sa",
        "why": "تطرح مناقصات عامة لمشاريع نقل مياه واستشارات وتأمين، وتذكر محفظة مشاريع تتجاوز 125 مليار ريال. تستخدم SAP Ariba، فالفرصة في طبقة إدارة فوق التسجيل الحالي.",
        "note": "الاسم العربي «شركة نقل المياه» من صفحة علاقات الموردين. بريد المناقصات من صفحة المناقصات.",
        "source": "https://wtco.com.sa/tenders/",
        "site": "https://www.wttco.com/ar/suppliers-relationship-1/",
    },
    {
        "slug": "qiddiya",
        "name_ar": "شركة القدية للاستثمار",
        "name_en": "Qiddiya Investment Company",
        "city": "الرياض",
        "sector": "ترفيه ووجهات",
        "fit": "عالية",
        "contact": "فريق علاقات الموردين",
        "title": "Supplier Relationship Management",
        "phone": MISSING,
        "mobile": MISSING,
        "email": "Supplier@Qiddiya.com",
        "email_alt": MISSING,
        "why": "دليل التسجيل الرسمي يشرح تأهيل الموردين واستمارات المشتريات عبر SAP Ariba، ويضع هذا البريد لاستفسارات الموردين. مناسبة لحل يدير دورة المناقصة بجانب أريبا.",
        "note": "الرقم الظاهر كمثال داخل تعليمات النموذج ليس رقم تواصل للشركة ولا يُستخدم.",
        "source": "https://qiddiya.com/content/dam/qiddiya-corporate/en/contact/vendor/assets/Qiddiya_Supplier_Registration_Steps_EN.pdf",
        "site": "https://qiddiya.com/contact/vendor/",
    },
    {
        "slug": "diriyah",
        "name_ar": "شركة الدرعية",
        "name_en": "Diriyah Company",
        "city": "الدرعية / الرياض",
        "sector": "تطوير وجهات",
        "fit": "عالية",
        "contact": "خدمة الشركة وعلاقات الموردين",
        "title": "Vendor Gate",
        "phone": "+966 92 0021 727",
        "mobile": MISSING,
        "email": MISSING,
        "email_alt": "بريد علاقات الموردين ظاهر في الصفحة ومحجوب في الاستخراج الآلي",
        "why": "تشغّل بوابة موردين بمراحل تسجيل وتأهيل ودعوة لمناقصات عبر فئات واسعة من الأعمال. الهاتف العام نقطة دخول، والبريد المختص يُقرأ من صفحة التسجيل نفسها.",
        "note": "لم يُخترع بريد. الصفحة تذكر صندوق Vendor Relations Management دون إظهار النص في النسخة المستخرجة.",
        "source": "https://www.diriyahcompany.sa/en/contact-us",
        "site": "https://www.diriyahcompany.sa/en/vendor-register",
    },
    {
        "slug": "red-sea",
        "name_ar": "البحر الأحمر الدولية",
        "name_en": "Red Sea Global",
        "city": "البحر الأحمر / الرياض",
        "sector": "تطوير سياحي",
        "fit": "عالية",
        "contact": "شركة ساحل البحر الأحمر التجارية",
        "title": "المشتريات وسلاسل الإمداد",
        "phone": MISSING,
        "mobile": MISSING,
        "email": "SCL@RedSeaGlobal.com",
        "email_alt": MISSING,
        "why": "الموردون المؤهلون يستقبلون مناقصات حسب الفئة، والشركة التابعة تتولى الشراء المركزي والتخزين. البريد منشور لذراع الإمداد لا لخدمة الضيوف.",
        "note": "صفحة التسجيل العامة لا تنشر هاتفاً. هذا البريد من صفحة الشركة التابعة.",
        "source": "https://www.redseaglobal.com/ar/subsidiaries/supply-chain-logistics-company/",
        "site": "https://www.redseaglobal.com/en/vendor-registration/",
    },
    {
        "slug": "roshn",
        "name_ar": "مجموعة روشن",
        "name_en": "ROSHN Group",
        "city": "الرياض",
        "sector": "تطوير عقاري",
        "fit": "عالية",
        "contact": "خدمة العملاء",
        "title": "نقطة الدخول المنشورة",
        "phone": "920022288",
        "mobile": MISSING,
        "email": "customercare@roshn.sa",
        "email_alt": MISSING,
        "why": "تنشر بوابة شراكات للموردين والاستشاريين والمقاولين مع تسجيل ووثائق سرية. القناة المنشورة حالياً خدمة عملاء، ويُطلب منها التحويل إلى المشتريات.",
        "note": "لا يوجد في صفحة الموردين بريد مشتريات منفصل. لا يُخترع بريد vendors.",
        "source": "https://www.roshn.sa/roshn-care",
        "site": "https://www.roshn.sa/partnerships",
    },
    {
        "slug": "alfanar",
        "name_ar": "مجموعة الفنار",
        "name_en": "alfanar",
        "city": "الرياض",
        "sector": "صناعة وطاقة ومقاولات",
        "fit": "عالية",
        "contact": "مكتب دعم الموردين",
        "title": "Supplier Helpdesk",
        "phone": "+966 920006111 تحويلة 1241",
        "mobile": MISSING,
        "email": "Supplier.Helpdesk@alfanar.com",
        "email_alt": MISSING,
        "why": "تشغّل بوابة فواتير وموردين، ومكتب الدعم منشور بأوقات عمل. مناسبة لمنظومة تغطي المناقصة قبل أمر الشراء.",
        "note": "ساعات الدعم المنشورة: الأحد إلى الخميس، 8:30 إلى 4:30 بتوقيت السعودية.",
        "source": "https://vendorportal.alfanar.com/",
        "site": "https://vendorportal.alfanar.com/",
    },
    {
        "slug": "elm",
        "name_ar": "شركة علم",
        "name_en": "Elm",
        "city": "الرياض",
        "sector": "حلول رقمية",
        "fit": "متوسطة",
        "contact": "إدارة المشتريات والعقود",
        "title": "تسجيل الموردين",
        "phone": "920000356",
        "mobile": MISSING,
        "email": MISSING,
        "email_alt": MISSING,
        "why": "تصف صفحة الموردين دورة التسجيل والتأهيل والمنافسات وأوامر الشراء والفواتير، وتربطها بالمحتوى المحلي. الرقم الموحّد هو القناة المنشورة.",
        "note": "لم يُنشر بريد مشتريات في الصفحة التي فُحصت.",
        "source": "https://elm.sa/ar/Pages/vendors.aspx",
        "site": "https://elm.sa/",
    },
    {
        "slug": "el-seif",
        "name_ar": "شركة السيف للهندسة والمقاولات",
        "name_en": "El Seif Engineering Contracting",
        "city": "الرياض",
        "sector": "مقاولات وهندسة",
        "fit": "عالية",
        "contact": "الاستفسارات العامة وفرص الأعمال",
        "title": "بوابة الموردين والمشتريات",
        "phone": "+966 11 454 9191",
        "mobile": MISSING,
        "email": "info@el-seif.com.sa",
        "email_alt": "BusinessDev@el-seif.com.sa",
        "why": "مقاول كبير ينشر بوابة موردين وخدمة مشتريات. يحتاج إدارة مناقصات الباطن وحزم التوريد، وهذا استخدام مباشر للمنظومة.",
        "note": "فاكس منشور على الصفحة نفسها: +966 11 454 2759.",
        "source": "https://el-seif.com.sa/en/contact-us",
        "site": "https://www.el-seif.com.sa/en/supplier-portal",
    },
    {
        "slug": "nesma",
        "name_ar": "نسما وشركاؤهم للمقاولات",
        "name_en": "Nesma & Partners",
        "city": "الخبر",
        "sector": "مقاولات",
        "fit": "عالية",
        "contact": "مركز التواصل",
        "title": "قناة الشركة المنشورة",
        "phone": "+966 13 851 9000",
        "mobile": MISSING,
        "email": "info@nesmapartners.com",
        "email_alt": MISSING,
        "why": "مقاول مشاريع كبرى يشغّل مركز موردين وتأهيلاً ثم منصة Vendor360. فرصة لمنظومة مناقصات المقاولين من الباطن.",
        "note": "البريد والهاتف عامّان من صفحة اتصل بنا، وليسا بريداً باسم شخص.",
        "source": "https://www.nesmapartners.com/en/contact-us",
        "site": "https://nesmapartners.com/en/vendors",
    },
    {
        "slug": "tamimi",
        "name_ar": "تميمي ATS",
        "name_en": "Tamimi ATS",
        "city": "الدمام",
        "sector": "خدمات فنية وصناعة",
        "fit": "عالية",
        "contact": "قسم المشتريات",
        "title": "Procurement Department",
        "phone": "+966 13 341 1391",
        "mobile": MISSING,
        "email": "procurementjubail@al-tamimi.com",
        "email_alt": "info@tamimiats.com",
        "why": "صفحة المناقصات تدعو الموردين للتواصل مع المشتريات بالهاتف والبريد المنشورين. الشركة تدير عروض أسعار ومناقصات توريد بشكل مباشر.",
        "note": "العنوان المنشور: المنطقة الصناعية الأولى، الدمام.",
        "source": "https://www.tamimiats.com/tenders-quotations",
        "site": "https://www.tamimiats.com/",
    },
    {
        "slug": "madar",
        "name_ar": "مدار لمواد البناء",
        "name_en": "Madar Building Materials",
        "city": "السعودية",
        "sector": "توزيع مواد بناء",
        "fit": "عالية",
        "contact": "نايف الفوزان",
        "title": "رئيس قسم المشتريات",
        "phone": "920031414",
        "mobile": MISSING,
        "email": "naif@madar.com.sa",
        "email_alt": "sales@madar.com",
        "why": "تنشر فريق مشتريات بأسماء ومسؤوليات فئوية ودعوة لتسجيل الموردين. حجم الفروع والمستودعات يعني دورة شراء يومية تناسب المنظومة.",
        "note": "أرقام الفئات منشورة على الصفحة نفسها للأخشاب والحديد والكيماويات والكهرباء، وتُراجع هناك قبل الاتصال لأنها أرقام عمل مرتبطة بأشخاص.",
        "source": "https://www.madar.com/ar_SA/partners",
        "site": "https://www.madar.com/",
    },
    {
        "slug": "retal",
        "name_ar": "مجموعة رتال للتطوير العمراني",
        "name_en": "Retal Urban Development",
        "city": "الخبر / الرياض / جدة",
        "sector": "تطوير عقاري",
        "fit": "عالية",
        "contact": "بوابة الموردين",
        "title": "تسجيل الموردين",
        "phone": "8003030888",
        "mobile": MISSING,
        "email": "sales@retal.com.sa",
        "email_alt": "Support@retal.com.sa · من خارج المملكة: +966 13 807 1777",
        "why": "مطور يدير بوابة موردين واتفاقية سرية عبر عدة مناطق. البريد المنشور للمبيعات والدعم، والهاتف الموحّد هو مدخل الموردين المكتوب على صفحة الموردين.",
        "note": "صفحة الموردين تقول: اتصل على 8003030888.",
        "source": "https://retal.com.sa/en/suppliers/",
        "site": "https://retal.com.sa/en/contact/",
    },
    {
        "slug": "remat",
        "name_ar": "ريمات الرياض للتنمية",
        "name_en": "Remat Al Riyadh Development",
        "city": "الرياض",
        "sector": "تطوير عقاري",
        "fit": "عالية",
        "contact": "علاقات الموردين",
        "title": "SRM",
        "phone": MISSING,
        "mobile": "0548334937",
        "email": "SRM@remat.sa",
        "email_alt": MISSING,
        "why": "بوابة الموردين منشورة لإدارة المناقصات وأوامر الشراء والعقود والفواتير. الجوال والبريد مكتوبان في أسفل الصفحة كقناة تواصل المشتريات.",
        "note": "الجوال منشور كرقم عمل للبوابة وليس كرقم خاص مستخرج من خارج الموقع.",
        "source": "https://remat.sa/ar/pages/supplier.aspx",
        "site": "https://remat.sa/",
    },
    {
        "slug": "asas-makeen",
        "name_ar": "أساس مكين للتطوير العقاري",
        "name_en": "Asas Makeen",
        "city": "الرياض",
        "sector": "تطوير عقاري",
        "fit": "عالية",
        "contact": "مناقصات التوريد",
        "title": "صفحة المناقصات",
        "phone": "920033366",
        "mobile": MISSING,
        "email": "Info@asasmakeen.com",
        "email_alt": MISSING,
        "why": "تعرض مناقصات توريد مفتوحة بأرقام وآخر موعد على الموقع. هذا أقرب عميل لمنظومة تستبدل نشر المناقصات اليدوي بمسار دعوة وتقييم.",
        "note": "العنوان المنشور: حي النرجس، طريق أنس بن مالك، الرياض.",
        "source": "https://asasmakeen.com/ar/procurement",
        "site": "https://asasmakeen.com/",
    },
    {
        "slug": "masharee",
        "name_ar": "مشاريع",
        "name_en": "Masharee",
        "city": "الرياض",
        "sector": "تطوير عقاري",
        "fit": "عالية",
        "contact": "فريق المشتريات",
        "title": "بوابة الموردين",
        "phone": "+966 11 655 5555",
        "mobile": MISSING,
        "email": "info@masharee.sa",
        "email_alt": MISSING,
        "why": "البوابة تستقبل تسجيل الموردين وترسل إشعارات المناقصات وطلبات التسعير. خطوة طبيعية نحو منظومة أكمل للتقييم والترسية.",
        "note": "المقر المنشور: ليسن فالي، طريق العروبة، الرياض.",
        "source": "https://masharee.sa/ar/suppliers/",
        "site": "https://masharee.sa/",
    },
    {
        "slug": "kaal",
        "name_ar": "كال للتطوير العقاري",
        "name_en": "Kaal Real Estate Development",
        "city": "الرياض",
        "sector": "تطوير عقاري",
        "fit": "متوسطة",
        "contact": "استقبال المقاولين والموردين",
        "title": "نموذج الشركاء",
        "phone": "920014071",
        "mobile": MISSING,
        "email": "info@kaal.sa",
        "email_alt": MISSING,
        "why": "تستقبل ملفات مقاولين وموردين ومكاتب هندسية مع مستندات تأهيل. مناسبة لمنظومة خفيفة تدير الدعوة والمقارنة.",
        "note": "العنوان المنشور: حي الملقا، طريق الأمير تركي الأول.",
        "source": "https://www.kaal.sa/supplier-application",
        "site": "https://www.kaal.sa/",
    },
    {
        "slug": "umm-alqura",
        "name_ar": "أم القرى للتنمية والإعمار",
        "name_en": "Umm Al Qura / Masar",
        "city": "مكة المكرمة",
        "sector": "تطوير وجهات",
        "fit": "عالية",
        "contact": "قناة الاستفسارات العامة",
        "title": "تسجيل الموردين",
        "phone": "+966 92 001 1030",
        "mobile": MISSING,
        "email": "info@ummalqura.com.sa",
        "email_alt": MISSING,
        "why": "مطور وجهة مسار ويدعو الشركات لتسجيل الموردين. الهاتف والبريد العامّان هما القناة المنشورة على صفحة التواصل.",
        "note": "الصفحة تذكر أسماء وأرقام جوال إضافية. لم تُنسخ هنا لأنها غير مربوطة صراحة بوصف وظيفي للمشتريات في النص المستخرج.",
        "source": "https://www.ummalqura.com.sa/en/contact",
        "site": "https://www.ummalqura.com.sa/en/vendors-registration",
    },
    {
        "slug": "rua-al-madinah",
        "name_ar": "رؤى المدينة القابضة",
        "name_en": "Rua Al Madinah Holding",
        "city": "المدينة المنورة",
        "sector": "تطوير عقاري وضيافة",
        "fit": "عالية",
        "contact": "دعم الموردين",
        "title": "Supplier Support",
        "phone": "920035525",
        "mobile": MISSING,
        "email": "Suppliers@ruaalmadinah.com",
        "email_alt": MISSING,
        "why": "صفحة الموردين تدعو للتسجيل في التصميم والتطوير والإنشاء وتضع بريداً لدعم الموردين. هذا مسار مناقصات وشراكات واضح.",
        "note": "الهاتف من صفحة اتصل بنا، والبريد من صفحة الموردين.",
        "source": "https://www.ruaalmadinah.com/suppliers/",
        "site": "https://www.ruaalmadinah.com/contact-us/",
    },
    {
        "slug": "rac",
        "name_ar": "راك للمقاولات",
        "name_en": "RAC",
        "city": "الخبر",
        "sector": "مقاولات",
        "fit": "عالية",
        "contact": "فريق المشتريات وتطوير الأعمال",
        "title": "دعوة لمناقصات الحزم",
        "phone": "+966 13 868 7779",
        "mobile": "+966 50 976 8277",
        "email": "info@rac-co.sa",
        "email_alt": "careers@rac-co.sa ليس للمشتريات",
        "why": "صفحة الموردين تصف التسجيل ثم المراجعة ثم الدعوة إلى مناقصات الحزم. الجوال منشور بجانب هاتف المكتب على الصفحة نفسها.",
        "note": "العنوان: برج كنان الشرق، الكورنيش، الخبر.",
        "source": "https://rac-co.sa/ar/%D8%A7%D9%84%D9%85%D9%88%D8%B1%D8%AF%D9%88%D9%86/",
        "site": "https://rac-co.sa/",
    },
    {
        "slug": "radial",
        "name_ar": "راديال التعمير",
        "name_en": "Radial",
        "city": "الرياض",
        "sector": "مقاولات",
        "fit": "متوسطة",
        "contact": "فريق المشتريات",
        "title": "بوابة الموردين",
        "phone": MISSING,
        "mobile": "+966 55 518 4497",
        "email": "info@radial.com.sa",
        "email_alt": MISSING,
        "why": "بوابة الموردين تقول إن فريق المشتريات يراجع الطلب ويتواصل خلال 3 إلى 5 أيام عمل. الجوال والبريد منشوران على البوابة.",
        "note": "الموقع يكتفي بذكر الرياض دون حي في النص المستخرج.",
        "source": "https://radial.com.sa/Suppliers-portal",
        "site": "https://radial.com.sa/",
    },
    {
        "slug": "sahara",
        "name_ar": "صحارى للمقاولات",
        "name_en": "Sahara Building Contractors",
        "city": "جدة",
        "sector": "مقاولات",
        "fit": "متوسطة",
        "contact": "فريق المشتريات",
        "title": "تسجيل الموردين",
        "phone": "+966 12 661 5050",
        "mobile": MISSING,
        "email": "info@saharabuilding.com",
        "email_alt": MISSING,
        "why": "تسجّل الموردين ومقاولي الباطن ثم تدعو المؤهلين لتسعير الحزم. استخدام مباشر لمنظومة مناقصات مقاول.",
        "note": "العنوان: شارع مستشفى الولادة، الحمراء، جدة. الدوام الأحد إلى الخميس 8 إلى 5.",
        "source": "https://saharabuilding.com/supplier-registration/",
        "site": "https://saharabuilding.com/",
    },
    {
        "slug": "kfupm",
        "name_ar": "جامعة الملك فهد للبترول والمعادن",
        "name_en": "KFUPM",
        "city": "الظهران",
        "sector": "تعليم وبحث",
        "fit": "متوسطة",
        "contact": "وحدة إدارة الموردين",
        "title": "إدارة المشتريات",
        "phone": "+966 13 860 0000",
        "mobile": MISSING,
        "email": "vendor@kfupm.edu.sa",
        "email_alt": MISSING,
        "why": "تشغّل بوابة مناقصات iSupplier بعد الانتقال إلى Oracle Fusion، وتنشر تسجيل الموردين. الفرصة في طبقة إدارة فوق البوابة الحالية.",
        "note": "الهاتف من تذييل بوابة المناقصات. البريد من نموذج تسجيل الموردين الرسمي.",
        "source": "https://bids.kfupm.edu.sa/iSupplier.aspx",
        "site": "https://bids.kfupm.edu.sa/images/KFUPM_Vendor_Registration_Form.pdf",
    },
    {
        "slug": "mouwasat",
        "name_ar": "المواساة للخدمات الطبية",
        "name_en": "Mouwasat Medical Services",
        "city": "الدمام",
        "sector": "رعاية صحية",
        "fit": "متوسطة",
        "contact": "قناة التواصل العامة",
        "title": "مركز الاتصال",
        "phone": "920004477",
        "mobile": MISSING,
        "email": "info@mouwasat.com",
        "email_alt": MISSING,
        "why": "مجموعة مستشفيات تشتري أدوية وتجهيزات وعقود تشغيل. القناة المنشورة عامة، ويُطلب تحويلها إلى المشتريات.",
        "note": "البريد والهاتف من صفحة اتصل بنا الرسمية.",
        "source": "https://www.mouwasat.com/en/contact-us",
        "site": "https://www.mouwasat.com/",
    },
    {
        "slug": "acwa",
        "name_ar": "أكوا باور",
        "name_en": "ACWA Power",
        "city": "الرياض",
        "sector": "طاقة ومياه",
        "fit": "متوسطة",
        "contact": "مكتب الرياض",
        "title": "الهاتف العام المنشور",
        "phone": "+966 11 283 5555",
        "mobile": MISSING,
        "email": MISSING,
        "email_alt": MISSING,
        "why": "محفظة محطات طاقة وتحلية تعني شراء معدات وعقود مقاولين بشكل مستمر. الهاتف من ملحق العناوين في التقرير السنوي 2024 وليس خطاً باسم المشتريات.",
        "note": "لم يُتحقق من بريد مشتريات عام، لذلك تُرك فارغاً.",
        "source": "http://iar2024.acwapower.com/en/appendix/locations-addresses",
        "site": "https://www.acwapower.com/",
    },
    {
        "slug": "sar",
        "name_ar": "الخطوط الحديدية السعودية (سار)",
        "name_en": "Saudi Railway Company",
        "city": "الرياض",
        "sector": "نقل وسكك",
        "fit": "عالية",
        "contact": "بوابة الموردين",
        "title": "تسجيل وطلبات RFI وRFQ وRFP",
        "phone": "+966 11 525 0000",
        "mobile": MISSING,
        "email": MISSING,
        "email_alt": MISSING,
        "why": "تنشر بوابة موردين للتسجيل وطلبات المعلومات والتسعير والعروض. الهاتف لمقر الرياض من صفحة التواصل، دون بريد مشتريات مستقل في المصدر.",
        "note": "يُفتح الموضوع مع بوابة الموردين لا مع خدمة الركاب.",
        "source": "https://www.sar.com.sa/contact-us/",
        "site": "https://www.sar.com.sa/ext/vendors/",
    },
    {
        "slug": "neom",
        "name_ar": "نيوم",
        "name_en": "NEOM",
        "city": "نيوم / تبوك",
        "sector": "مشاريع كبرى",
        "fit": "عالية",
        "contact": "فريق المشتريات عبر بوابة الموردين",
        "title": "Suppliers portal",
        "phone": MISSING,
        "mobile": MISSING,
        "email": MISSING,
        "email_alt": MISSING,
        "why": "بوابة الموردين توضح أن المشتريات تدعو المسجلين إلى مناقصات وRFP وRFQ عبر منصة GEP. فرصة تكامل، مع أن صفحة البوابة لا تنشر هاتفاً أو بريداً عاماً.",
        "note": "لم يُنقل أي جوال أو بريد من رسائل معاد نشرها خارج موقع نيوم.",
        "source": "https://www.neom.com/en-us/our-business/suppliers",
        "site": "https://www.neom.com/en-us/our-business/suppliers",
    },
]


def clean(value):
    return escape(value if value else MISSING)


def tel_href(value):
    if not value or value == MISSING:
        return ""
    digits = "".join(ch for ch in value if ch.isdigit() or ch == "+")
    if digits.startswith("00"):
        digits = "+" + digits[2:]
    if not digits.startswith("+") and digits.startswith("966"):
        digits = "+" + digits
    if not digits.startswith("+") and len(digits) >= 9 and digits.startswith("5"):
        digits = "+966" + digits
    if not digits.startswith("+") and len(digits) >= 9 and digits[0] == "0":
        digits = "+966" + digits[1:]
    return digits


def contact_block(item):
    phone = item["phone"]
    mobile = item["mobile"]
    email = item["email"]
    phone_html = clean(phone)
    mobile_html = clean(mobile)
    email_html = clean(email)
    if tel_href(phone):
        phone_html = f'<a href="tel:{escape(tel_href(phone))}">{clean(phone)}</a>'
    if tel_href(mobile):
        mobile_html = f'<a href="tel:{escape(tel_href(mobile))}">{clean(mobile)}</a>'
    if email and email != MISSING and "@" in email:
        email_html = f'<a href="mailto:{escape(email)}">{clean(email)}</a>'
    return f"""
      <dl class="facts">
        <div><dt>المسؤول</dt><dd>{clean(item["contact"])}</dd></div>
        <div><dt>الصفة</dt><dd>{clean(item["title"])}</dd></div>
        <div><dt>الهاتف</dt><dd>{phone_html}</dd></div>
        <div><dt>الجوال</dt><dd>{mobile_html}</dd></div>
        <div><dt>البريد</dt><dd>{email_html}</dd></div>
        <div><dt>بريد أو رقم إضافي</dt><dd>{clean(item["email_alt"])}</dd></div>
      </dl>"""


def page(item, number, total):
    n = f"{number:02d}"
    prev_link = f'<a href="{number-1:02d}-{PROSPECTS[number-2]["slug"]}.html">السابق</a>' if number > 1 else "<span></span>"
    next_link = f'<a href="{number+1:02d}-{PROSPECTS[number]["slug"]}.html">التالي</a>' if number < total else "<span></span>"
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{n} — {escape(item["name_ar"])} | فرص مناقصات</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <div class="wrap">
    <p class="crumb"><a href="index.html">كل الفرص</a> · السجل {n} من {total:02d}</p>
    <article class="sheet">
      <header class="sheet-head">
        <span class="num">{n}</span>
        <div>
          <p class="eyebrow">{escape(item["sector"])} · {escape(item["city"])}</p>
          <h1>{escape(item["name_ar"])}</h1>
          <p class="en">{escape(item["name_en"])}</p>
        </div>
        <span class="fit fit-{escape(item["fit"])}">{escape(item["fit"])}</span>
      </header>
      {contact_block(item)}
      <section>
        <h2>لماذا قد تشتري المنظومة</h2>
        <p>{escape(item["why"])}</p>
      </section>
      <section>
        <h2>ما الذي يُراجع قبل الاتصال</h2>
        <p>{escape(item["note"])}</p>
      </section>
      <p class="sources">
        <a href="{escape(item["source"])}">مصدر بيانات التواصل</a>
        <a href="{escape(item["site"])}">صفحة ذات صلة</a>
      </p>
    </article>
    <nav class="pager">{prev_link}<a href="index.html">الفهرس</a>{next_link}</nav>
  </div>
</body>
</html>
"""


INDEX_HEAD = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>فرص عملاء منظومة إدارة المناقصات — السعودية</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <div class="wrap">
    <header class="hero">
      <p class="badge">سوق المناقصات السعودي</p>
      <h1>عملاء محتملون لشراء منظومة إدارة المناقصات</h1>
      <p class="lead">جهات تصدر مناقصات أو تدير بوابة موردين أو تشتري من مقاولين وموردين على نطاق يتسع لمنظومة. البيانات من صفحات رسمية نُشرت للعامة، وجُمعت في 6 ديسمبر 2026. الحقل غير الموجود على المصدر كُتب «غير منشور» ولم يُستكمل بالتخمين.</p>
      <ul class="stats">
        <li><strong>{count}</strong><span>فرصة مرقمة</span></li>
        <li><strong>{with_mail}</strong><span>بريد موثّق</span></li>
        <li><strong>{with_phone}</strong><span>هاتف أو جوال</span></li>
      </ul>
    </header>
    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>م</th>
            <th>الشركة</th>
            <th>المدينة</th>
            <th>المسؤول</th>
            <th>الهاتف / الجوال</th>
            <th>البريد</th>
            <th>الملاءمة</th>
          </tr>
        </thead>
        <tbody>
"""

INDEX_TAIL = """        </tbody>
      </table>
    </div>
    <section class="cards">{cards}</section>
    <footer>
      <p>أُعدّ هذا الفهرس للتعريف التجاري. يُراجع البريد والرقم على صفحة المصدر قبل أي اتصال، لأن الصفحات تتغير. لم تُنسخ دلائل موظفين كاملة ولا أرقام وردت كأمثلة داخل نماذج التسجيل.</p>
    </footer>
  </div>
</body>
</html>
"""


def row(item, number):
    n = f"{number:02d}"
    href = f"{n}-{item['slug']}.html"
    phone_bits = [b for b in (item["phone"], item["mobile"]) if b and b != MISSING]
    phone = " · ".join(phone_bits) if phone_bits else MISSING
    email = item["email"] if item["email"] != MISSING else MISSING
    return f"""          <tr>
            <td><a href="{href}">{n}</a></td>
            <td><a href="{href}">{escape(item["name_ar"])}</a><small>{escape(item["name_en"])}</small></td>
            <td>{escape(item["city"])}</td>
            <td>{escape(item["contact"])}<small>{escape(item["title"])}</small></td>
            <td>{escape(phone)}</td>
            <td>{escape(email)}</td>
            <td><span class="fit fit-{escape(item["fit"])}">{escape(item["fit"])}</span></td>
          </tr>
"""


def card(item, number):
    n = f"{number:02d}"
    href = f"{n}-{item['slug']}.html"
    return f"""
      <article class="card" id="p{n}">
        <a class="card-link" href="{href}">
          <span class="num">{n}</span>
          <h2>{escape(item["name_ar"])}</h2>
          <p>{escape(item["why"])}</p>
        </a>
      </article>"""


def main():
    css = ROOT / "css"
    css.mkdir(parents=True, exist_ok=True)
    total = len(PROSPECTS)
    for old in ROOT.glob("*.html"):
        old.unlink()
    for i, item in enumerate(PROSPECTS, start=1):
        path = ROOT / f"{i:02d}-{item['slug']}.html"
        path.write_text(page(item, i, total), encoding="utf-8")
    with_mail = sum(1 for p in PROSPECTS if p["email"] != MISSING)
    with_phone = sum(1 for p in PROSPECTS if p["phone"] != MISSING or p["mobile"] != MISSING)
    rows = "".join(row(item, i) for i, item in enumerate(PROSPECTS, start=1))
    cards = "".join(card(item, i) for i, item in enumerate(PROSPECTS, start=1))
    html = INDEX_HEAD.format(count=total, with_mail=with_mail, with_phone=with_phone) + rows + INDEX_TAIL.format(cards=cards)
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    keep = ROOT / "css" / ".keep"
    if keep.exists():
        keep.unlink()
    print(f"wrote {total} prospect pages + index")


if __name__ == "__main__":
    main()
