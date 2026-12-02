#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 02-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "02-12-2026 -- 08-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "AWS AgentCore Payments Arabic · OpenAI AWS re:Invent Arabic · "
    "Gemini 4 Neon Arabic · Microsoft Copilot GPT-6.2 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — AWS AgentCore Payments Arabic، OpenAI AWS re:Invent Arabic، Gemini 4 Neon Arabic، Microsoft Copilot GPT-6.2 Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 2 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI العالمية</span>
      <h1>من AWS AgentCore Payments Arabic الذي يُكمّل الشراء داخل المحادثة دون إرسال الزبون لصفحة دفع معزولة، إلى OpenAI AWS re:Invent Arabic الذي يُدخل نماذج الأمن Daybreak وبرنامج هندسة مشتركة داخل بيئة AWS التي تثق بها، ومن Gemini 4 Neon Arabic الذي يُنجز مهام هندسة برمجيات ومعرفة بنافذة سياق مليون رمز، إلى Microsoft Copilot GPT-6.2 Arabic الذي يُفكّر فوق ملفاتك واجتماعاتك عبر Work IQ — أربع قصص صباحية في 2 ديسمبر 2026 لمن يريد دخلًا من تجارة الوكلاء والإنتاج المؤسسي ونماذج الحافة!</h1>
      <p class="hero-sub">صباح المدفوعات والإنتاج والذكاء: دفع آمن عبر Stripe وPayPal وAmazon Pay، شراكة OpenAI وAWS لفرق الأمن والتسليم، نموذج Gemini سريع قابل للتوجيه، وCopilot يعتمد سياق عملك الحقيقي. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 2 ديسمبر 2026</span>
        <span>☀️ 08 صباحاً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>AWS AgentCore Payments Arabic: وكيل المتجر يُنهي الطلب — والعميل لم يغادر الدردشة!</h2>
      <p class="article-lead">«الوكيل يساعد على اختيار المنتج، ثم يُخرج الزبون لرابط دفع طويل». في 29 نوفمبر 2026، أطلقت <strong>AWS</strong> <strong>AWS AgentCore Payments Arabic</strong> ضمن Amazon Bedrock AgentCore: واجهات تُمكّن وكلاء التسوّق من إتمام الدفع داخل المحادثة مع Stripe وPayPal وAmazon Pay، مع موافقة المشتري على الأصناف والمجموع قبل كل خصم، وسجلّ موقع لا يستطيع الوكيل تعديله، ونموذج دفع آمن من مزوّد الدفع بحيث لا تصل بيانات البطاقة إلى الوكيل، وحدود إنفاق عبر سياسات AgentCore، ومراقبة كاملة في Observability — إضافة إلى مدفوعات مصغّرة للوكلاء عبر محافظ Coinbase CDP أو Stripe Privy لشراء واجهات API وخوادم MCP ومحتوى مدفوع. متوفر في فيرجينيا وأوهايو وأوريغون وأيرلندا وباريس.</p>
      <p>المشكلة التي حلّتها: كل مزوّد دفع له واجهة مختلفة؛ Payments يوحّد النية والموافقة والالتقاط؛ واجهات التجارة بلا رسوم إضافية من AgentCore — تدفع رسوم المزوّد فقط؛ الوكلاء يمكنهم أيضًا الدفع مقابل الذكاء حسب الاستخدام بدل اشتراكات متعددة.</p>
      <p>القدرات الأساسية: دفع داخل المحادثة؛ ثلاثة مزوّدين؛ موافقة إلزامية؛ مدفوعات مصغّرة؛ سياسات ومراقبة.</p>
      <p>للمبدعين العرب: استوديو «وكلاء متاجر» — من يُربط وكيلًا عربيًا بـAgentCore Payments ويختبر السياسات بـ1400–11800 دولار إعدادًا + 350–1400 دولار/شهر للصيانة يخدم تجار إلكترونيين يريدون مبيعات محادثة حقيقية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من AWS AgentCore Payments Arabic؟</h3>
        <ul>
          <li><strong>ربط مزوّد دفع + وكيل تسوّق + اختبار موافقات:</strong> 7–18 يومًا — 1400–11800 دولار/عميل.</li>
          <li><strong>مراجعة المعاملات وضبط حدود الإنفاق شهريًا:</strong> — 350–1400 دولار/عميل/شهر.</li>
          <li><strong>حزمة قوالب سياسات دفع لمتجر إلكتروني:</strong> — 72–288 دولار/حزمة.</li>
          <li><strong>ورش «تجارة الوكلاء بالعربية»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">AWS</span>
        <span class="tag">AgentCore</span>
        <span class="tag">Payments</span>
        <span class="tag">Commerce</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>OpenAI AWS re:Invent Arabic: Daybreak للأمن — و25 مليون دولار اعتمادات للفرق الجادة!</h2>
      <p class="article-lead">«نريد نماذج OpenAI داخل AWS — ونريدها تُختبر على تطبيقاتنا قبل المهاجمين». في 1 ديسمبر 2026، وسّعت <strong>OpenAI</strong> شراكتها مع <strong>AWS</strong> في <strong>OpenAI AWS re:Invent Arabic</strong>: إتاحة نماذج Cyber عبر Daybreak على Amazon Bedrock لاكتشاف ثغرات قابلة للاستغلال، وقريبًا GPT‑6.2 Cyber بأداء أعلى، وربط AWS Continuum بثغرات الكود لترتيب الأولويات، وبرنامج هندسة مشتركة Forward Deployed Engineering يعمل داخل بيئة العميل على AWS مع بياناته وأنظمته، واعتمادات OpenAI بقيمة تصل إلى 25 مليون دولار — 50 ألف دولار لكل عميل مؤهل في قطاعات أساسية حتى 31 مارس 2027، إضافة إلى ChatGPT Enterprise عبر AWS Marketplace وCodex على Bedrock ووكلاء OpenAI المُدارة في معاينة عامة.</p>
      <p>المشكلة التي حلّتها: فرق الأمن والهندسة تعمل في صوامع منفصلة؛ Daybreak يُختبر الدفاعات؛ FDE يُسرّع الإنتاج؛ الاعتمادات تُخفّض مخاطرة التجربة للمؤسسات العربية المنظّمة.</p>
      <p>القدرات الأساسية: Daybreak؛ Cyber على Bedrock؛ FDE مشترك؛ اعتمادات؛ Codex ووكلاء مُدارة.</p>
      <p>للمبدعين العرب: مكتب «نشر AI مؤسسي على AWS» — من يُسجّل العميل للاعتمادات ويُصمّم مسار Daybreak + وكيل إنتاجي بـ2200–18200 دولار إعدادًا + 550–2200 دولار/شهر للمتابعة يبيع سرعة وامتثالًا معًا.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من OpenAI AWS re:Invent Arabic؟</h3>
        <ul>
          <li><strong>تقييم أهلية اعتمادات + مسار Daybreak + وكيل إنتاج:</strong> 12–28 يومًا — 2200–18200 دولار/عميل.</li>
          <li><strong>جلسات FDE شهرية ومراجعة ثغرات:</strong> — 550–2200 دولار/عميل/شهر.</li>
          <li><strong>حزمة تقرير أمني تنفيذي بالعربية:</strong> — 85–340 دولار/حزمة.</li>
          <li><strong>ورش «من المعاينة إلى الإنتاج على Bedrock»:</strong> — 60–240 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">OpenAI</span>
        <span class="tag">AWS</span>
        <span class="tag">Daybreak</span>
        <span class="tag">Security</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Gemini 4 Neon Arabic: مليون رمز — ومهام معرفة تُنجز من البداية للنهاية بسرعة!</h2>
      <p class="article-lead">«النموذج يتوقف عند الخطوة الثالثة من خمس عشرة». في 18 نوفمبر 2026، أتاحت <strong>Google</strong> <strong>Gemini 4 Neon Arabic</strong> بشكل عام عبر Gemini API وGoogle AI Studio وAntigravity وتطبيق Gemini للمشتركين Pro وUltra: ذكاء من مستوى الحافة مع إنجاز سريع لمهام هندسة برمجيات وعمل معرفي وعلومي من الطرف للطرف، بنافذة سياق موحّدة مليون رمز ومستويات تفكير متعددة بما فيها xhigh، وتسعير 3 دولارات لكل مليون رمز إدخال و15 دولارًا لكل مليون رمز إخراج مع خصم 95% للإدخال المخزّن مؤقتًا، وأداء قوي في التوجيه منتصف المهمة وتقليل معدل الاختلاق — مناسب لفرق العربية التي تُفوّض مهام طويلة للوكلاء دون خوف من فقدان السياق.</p>
      <p>المشكلة التي حلّتها: النماذج السابقة تتعثر في المهام متعددة الخطوات؛ Neon يوازن السرعة والذكاء؛ يدعم مستندات Office مباشرة وتقطيع الملفات لدفع فقط مقابل الجزء المطلوب؛ انتقال من أسعار تعريفية إلى تسعير قياسي لCarbon وArgon يُذكّر المطورين العرب بمراجعة الميزانيات.</p>
      <p>القدرات الأساسية: 1M سياق؛ تفكير xhigh؛ إنجاز سريع؛ تكامل API؛ Antigravity.</p>
      <p>للمبدعين العرب: خدمة «وكلاء Neon» — من يُصمّم 3–6 مهام إنتاج بـNeon ويُحسّن التقطيع بـ1250–10400 دولار إعدادًا + 310–1240 دولار/شهر للضبط يخدم شركات تقارير وقانون وتقنية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Gemini 4 Neon Arabic؟</h3>
        <ul>
          <li><strong>تصميم مهام + تقطيع ملفات + مراقبة تكلفة:</strong> 8–20 يومًا — 1250–10400 دولار/عميل.</li>
          <li><strong>ضبط مستويات التفكير ومراجعة الجودة شهريًا:</strong> — 310–1240 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 قوالب مهمة (كود، تقارير، بحث):</strong> — 68–272 دولار/حزمة.</li>
          <li><strong>ورش «Neon للوكلاء بالعربية»:</strong> — 52–208 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Gemini</span>
        <span class="tag">Neon</span>
        <span class="tag">Agents</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Microsoft Copilot GPT-6.2 Arabic: Sol وAstra داخل مكتبك — Work IQ يُغذّي الإجابة بملفاتك!</h2>
      <p class="article-lead">«النموذج يكتب ببلاغة — لكنه لا يعرف عقدنا ولا اجتماع أمس». منذ 20 نوفمبر 2026، يتوفر <strong>Microsoft Copilot GPT-6.2 Arabic</strong> عالميًا للمستخدمين المؤهلين: <strong>GPT‑6.2 Sol</strong> في Copilot Chat وCowork وStudio وExcel وPowerPoint وWord، و<strong>GPT‑6.2 Astra</strong> في Cowork وStudio وللمستخدمين المتقدمين في Chat والتطبيقات المكتبية، مع <strong>Work IQ</strong> الذي يُؤصّل النموذج في ملفاتك واجتماعاتك ومحادثاتك وبيانات العمل ضمن الصلاحيات الحالية — فيصبح التفويض إلى الذكاء الاصطناعي أقرب إلى تسليم لزميل يعرف سياق الشركة، لا لروبوت عام.</p>
      <p>المشكلة التي حلّتها: جودة المخرجات تعتمد على السياق لا النموذج وحده؛ Sol للمهام المكتبية اليومية وAstra للتفويض المعقّد؛ المدراء يضبطون الإتاحة عبر مركز Microsoft 365؛ فرق العربية في المؤسسات الهجينة تستفيد من نموذجين حسب نوع العمل.</p>
      <p>القدرات الأساسية: Sol وAstra؛ Work IQ؛ صلاحيات؛ تكامل Office؛ Copilot Cowork.</p>
      <p>للمبدعين العرب: استشارة «Copilot جاهز للعمل» — من يُدقّق الصلاحيات ويُصمّم playbooks عربية بـ1100–9200 دولار إعدادًا + 275–1100 دولار/شهر للتحديث يخدم مديري تقنية المعلومات والعمليات.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Microsoft Copilot GPT-6.2 Arabic؟</h3>
        <ul>
          <li><strong>تدقيق صلاحيات + playbooks + تدريب فرق:</strong> 6–16 يومًا — 1100–9200 دولار/عميل.</li>
          <li><strong>مراجعة استخدام النماذج وتحديث الأدلة شهريًا:</strong> — 275–1100 دولار/عميل/شهر.</li>
          <li><strong>حزمة 12 مطالبة جاهزة لإدارة المشاريع بالعربية:</strong> — 58–232 دولار/حزمة.</li>
          <li><strong>ورش «تفويض آمن إلى Copilot»:</strong> — 45–180 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Microsoft</span>
        <span class="tag">Copilot</span>
        <span class="tag">GPT-6.2</span>
        <span class="tag">Work IQ</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 02-12-2026 -- 08-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="02-12-2026 -- 08-AM.html">
          📰 2 ديسمبر 2026 — 08 صباحاً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "02-12-2026 -- 08-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/02-12-2026 -- 08-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/02-12-2026%20--%2008-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
        f"(4 أخبار + أفكار ربح من AI)"
    )
    lines = content.splitlines()
    for i, line in enumerate(lines):
        if "أحدث إصدار" in line and "news/" in line:
            if new in line:
                print(f"README already points to latest: {README}")
                return
            lines[i] = new_line
            break
    else:
        raise SystemExit("ERROR: could not find README latest edition line")
    with open(README, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Written: {README}")


def validate_output():
    data = OUTPUT.read_bytes()
    if b"\x00" in data:
        raise SystemExit("ERROR: null bytes found in output")
    if data[:3] == b"\xef\xbb\xbf":
        raise SystemExit("ERROR: BOM found in output")
    text = OUTPUT.read_text(encoding="utf-8")
    if "article-4" not in text:
        raise SystemExit("ERROR: missing article-4")
    if text.count('class="article"') != 4:
        raise SystemExit(f"ERROR: expected 4 articles, found {text.count('class=\"article\"')}")
    if not text.startswith("<!DOCTYPE html>"):
        raise SystemExit("ERROR: invalid HTML start")
    if not text.rstrip().endswith("</html>"):
        raise SystemExit("ERROR: invalid HTML end")
    bad_patterns = [
        "dollar",
        "mlions",
        "millones",
        "bringing",
        "الLlatin",
        "أfكar",
        "dolار",
        "البروtokol",
        "أktober",
        "disappoint",
        "Arabs:",
        "القدrات",
        "frighten",
        "simulates",
        "المشkلة",
        "mezclar",
        "prefe r",
        "الإصrador",
        "يبni",
        "عArabية",
        "أكtober",
        "ت TECH",
    ]
    for pat in bad_patterns:
        if pat in text:
            raise SystemExit(f"ERROR: mixed-script typo found: {pat}")
    if re.search(r"[yY][\u064B-\u0652\u0670]", text):
        raise SystemExit("ERROR: Latin y with Arabic diacritic found")
    if "\u00fc" in text or "yü" in text:
        raise SystemExit("ERROR: Latin ü found — use Arabic يُ")
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        raise SystemExit("ERROR: file is not valid UTF-8")
    if data[1:2] == b"\x00":
        raise SystemExit("ERROR: possible UTF-16 encoding detected")
    print("Validation passed: UTF-8, no null bytes, 4 articles, valid HTML structure")


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(HTML)
    print(f"Written: {OUTPUT}")
    print(f"Size: {OUTPUT.stat().st_size} bytes")
    validate_output()
    update_index()
    update_readme()


if __name__ == "__main__":
    main()