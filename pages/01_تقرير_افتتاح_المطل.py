import base64
import html
import io
from pathlib import Path
try:
    from PIL import Image, ImageOps
    HAS_PIL = True
except Exception:
    HAS_PIL = False

MAX_FIELD_PHOTOS = 20
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

try:
    st.set_page_config(
        page_title="منصة تميز - التقرير الشامل (20 بنداً) لافتتاح مطل العارضة",
        page_icon="\U0001f3c6",
        layout="wide",
        initial_sidebar_state="expanded",
    )
except Exception:
    pass


DEFAULT_TWENTY_ITEMS = [
    (
        "أولاً",
        "المنطلقات الاستراتيجية والأهمية التنموية والسياحية للحدث",
        "يأتي تأمين الافتتاح الرسمي لمشروع تطوير مطل العارضة (متنزه مطل الأمير محمد بن ناصر) استجابةً ميدانيةً فاعلةً تواكب الحراك التنموي والسياحي المتسارع الذي تشهده منطقة جازان، وتجسيداً عملياً لمستهدفات رؤية المملكة (2030) وبرنامج جودة الحياة في تهيئة بيئة سياحية آمنة وجاذبة. وتكتسب هذه المهمة ثقلاً استراتيجياً مضاعفاً لتزامنها مع تدشين صاحب السمو الملكي الأمير محمد بن عبدالعزيز أمير منطقة جازان، وبحضور سمو نائبه صاحب السمو الأمير ناصر بن محمد -حفظهما الله- لمشروع تطوير مطل العارضة، وإطلاق سموه لخطة إنشاء وتطوير (30) مطلاً في المحافظات الجبلية بالمنطقة بالتكامل مع أمانة منطقة جازان، مما جعل الموقع قبلةً لتوافد الوفود الرسمية والأهالي والمتنزهين منذ اللحظات الأولى للافتتاح."
    ),
    (
        "ثانياً",
        "التحليل الطبوغرافي والهندسي لموقع المطل ومسارات الوصول",
        "بنى قسم مرور محافظة العارضة خطته التشغيلية على دراسة هندسية وميدانية معمقة للخصائص الطبوغرافية لموقع المتنزه؛ حيث يتربع المطل على قمة جبلية ذات إطلالة بانورامية مرتفعة، ويرتبط بشبكة الطرق السفلية عبر مسار صعود جبلي يتسم بالميول الطولية المتدرجة والمنعطفات المتتابعة ومحدودية العرض الهندسي مقارنةً بحجم التدفقات العالية في يوم التدشين. كما راعت الدراسة الحيز الجغرافي المحدد للمواقف العلوية، الأمر الذي حتّم التعامل مع المطل كمنظومة مرورية دقيقة تتطلب موازنةً مستمرة بين قدرة الطريق الناقلة وطاقة الاستيعاب العلوية."
    ),
    (
        "ثالثاً",
        "منهجية تقدير المخاطر المرورية الاستباقية وسيناريوهات المعالجة",
        "انطلقت الخطة من مصفوفة استباقية شاملة لتقدير المخاطر المرورية المحتملة وتحييدها قبل نشوئها؛ وشملت معالجة سيناريو الارتداد المروري على المنحدر الجبلي، ومنع تعارض مسارات القدوم والمغادرة عند البوابات، وتلافي مخاطر التوقف العشوائي على أكتاف المنعطفات لغرض التصوير أو الإطلالة، فضلاً عن وضع ترتيبات تدخل فوري للتعامل مع أي عطل ميكانيكي طارئ للمركبات في مسار الصعود. وقد أسهمت هذه المنهجية الوقائية في تحويل التحديات الجغرافية للمرتفع الجبلي إلى نقاط ضبط وانسيابية محكمة."
    ),
    (
        "رابعاً",
        "الهيكلة الزمنية للعمليات الميدانية ومراحل التنفيذ الثلاث",
        "قُسّمت التغطية المرورية إلى ثلاث مراحل عملياتية متكاملة لضمان إحكام السيطرة طوال اليوم؛ بدأت بـ (مرحلة المسح والانتشار الاستباقي المبكر) قبل توافد الزوار لتطهير المسارات من العوائق وتثبيت الدوريات واختبار الجاهزية، تلتها (مرحلة إدارة الذروة وتأمين مراسم الافتتاح) لاستيعاب الكثافة المرورية المتوسطة وتنظيم حركة الوفود والزوار بانسيابية مطلقة، واختُتمت بـ (مرحلة التفريغ المسائي الآمن) لتسيير مغادرة المتنزهين تدريجياً وضبط سرعات الانحدار الجبلي حتى خلو الموقع تماماً واستقرار الحركة المعتادة بالمحافظة."
    ),
    (
        "خامساً",
        "مصفوفة الانتشار الميداني وتوزيع القوة الآلية والبشرية (7 دوريات متكاملة)",
        "وظّف قسم مرور محافظة العارضة موارده الآلية والبشرية بكفاءة تشغيلية قصوى عبر نشر (7) دوريات مرورية غطت كافة الحلقات الحاكمة للمهمة، بواقع (6) دوريات رسمية علنية للضبط البصري والتوجيه الميداني المباشر، ودورية سرية واحدة للرصد الميداني غير المرئي، وذلك وفق التوزيع العملياتي الموضح في الجدول التفصيلي أدناه:"
    ),
    (
        "سادساً",
        "نطاق الفرز المبكر والتحكم الاستباقي في المداخل الحضرية للمحافظة",
        "ارتكزت العقيدة المرورية للخطة على عدم انتظار تكدس المركبات عند سفح الجبل، بل إنشاء خط فرز وتنظيم مبكر داخل النطاق الحضري للمحافظة عبر تمركز دوريات الفرز الرسمي في دوار بطحان ودوار الإسكان، ودورية الضبط المحوري في إشارة العارضة الرئيسية. وقد اضطلعت هذه النقاط بامتصاص الموجات المرورية الوافدة وتهدئة إيقاع تدفقها وتوجيهها بمرونة عالية، مما ضمن وصول المركبات إلى بداية المرتفع الجبلي بصورة متزنة ومنتظمة."
    ),
    (
        "سابعاً",
        "التأمين الهندسي والميداني لمسار الصعود والمنعطفات الجبلية الحرجة",
        "خُصصت دورية رسمية لمباشرة وتأمين مسار الصعود الجبلي للمطل على مدار الساعة، تولت ضبط إيقاع السير في المنعطفات الصاعدة، ومنع التجاوز الخاطئ في مقاطع الرؤية المحدودة منعاً باتاً، وحظر الوقوف الجانبي على أكتاف الطريق الجبلي لما يشكله من خطورة بالغة وتضييق لحارة السير. وأسهم التواجد المروري العلني في المنعطفات في تعزيز الانضباط الذاتي للسائقين وتهدئة السرعات صعوداً وهبوطاً."
    ),
    (
        "ثامناً",
        "بروتوكول تأمين الوفود الرسمية ومواكب الجهات المشاركة في الافتتاح",
        "أفردت الخطة مساراً تنظيمياً دقيقاً لتأمين وصول وحركة ومغادرة الوفود الرسمية وممثلي الإدارات الحكومية المشاركين في الفعالية؛ حيث جرى تنسيق التوقيتات لحظياً عبر الشبكة اللاسلكية لتمهيد المحاور المؤدية للمدخل الرئيسي، وتخصيص نطاق اصطفاف منظم وآمن داخل الساحات العلوية، مع تحقيق التوازن الأمثل بتأمين المواكب الرسمية بانسيابية تامة دون إيقاف مطوّل أو إرباك لحركة الأهالي والمتنزهين."
    ),
    (
        "تاسعاً",
        "هندسة إدارة الحشود المرورية وآلية الإغلاق الاحترازي المؤقت للمدخل الرئيسي",
        "طبّق القسم بروتوكول تحكم حاسم على بوابة المدخل الرئيسي للمتنزه يقضي بتنفيذ (إغلاق احترازي مؤقت ومنظم) فور تلقي إشعار اكتمال الطاقة الاستيعابية الفعلية للمواقف العلوية أو أثناء عبور الوفود الرسمية. وقد قطع هذا الإجراء الهندسي الطريق تماماً أمام دخول مركبات تفوق سعة الساحات الداخلية، وحمى طريق الصعود الجبلي من أي شلل مروري أو ارتداد لطوابير الانتظار على المنحدر."
    ),
    (
        "عاشراً",
        "نظام التفويج الترددي المرن وموازنة التدفقات الداخلة والخارجة",
        "بالتكامل العضوي مع الإغلاق المؤقت، طبّق القسم آلية (التفويج الترددي المرن) لإعادة فتح المدخل الرئيسي بصورة متدرجة ومحسوبة؛ بحيث لا يُسمح بتمرير فوج جديد من المركبات نحو القمة إلا بعد تأكيد مغادرة دفعة مماثلة عبر المخرج الغربي وتوفر شواغر فعلية في المواقف الداخلية، وهو ما أرسى توازناً ديناميكياً مستمراً بين معدل التدفق الداخل ومعدل التصريف الخارج طوال أوقات الذروة."
    ),
    (
        "حادي عشر",
        "تنظيم الساحات الداخلية وهندسة الاصطفاف واستثمار الطاقة الاستيعابية",
        "باشرت دورية الساحات والمواقف الداخلية تنظيم الحيز المكاني داخل المتنزه بأعلى درجات الدقة، عبر توجيه المركبات للاصطفاف المنظم الذي يضاعف الاستفادة من المساحات المتاحة، ومنع الوقوف المزدوج أو إغلاق ممرات الالتفاف وحلقات الدوران الداخلية، إلى جانب قيامها بدور الرصد اللحظي الذي يغذي المشرف الميداني وبوابة الدخول بنسب الإشغال الفعلية أولاً بأول."
    ),
    (
        "ثاني عشر",
        "خطة الفصل المساري وتفريغ الحركة المستقل عبر المخرج الغربي للمتنزه",
        "نجحت الخطة في إرساء مبدأ (الفصل المساري التام بين الدخول والخروج) عبر تفعيل المخرج الغربي للمتنزه كشريان مستقل وحصري لتفريغ المركبات المغادرة بإشراف دورية متمركزة؛ مما قضى جذرياً على نقاط التصادم والتقاطع العكسي عند البوابة الرئيسية، ومكّن المركبات المغادرة من الانسياب السلس والآمن نحو المحاور السفلية خاصةً خلال موجة الانصراف المسائي الكثيفة."
    ),
    (
        "ثالث عشر",
        "منظومة القيادة والسيطرة الميدانية والربط اللاسلكي اللحظي",
        "أُديرت عناصر الخطة عبر منظومة قيادة وسيطرة ميدانية مترابطة تعتمد الاتصال اللاسلكي الفوري والمستمر بين المشرف الميداني والدوريات السبع المنتشرة؛ حيث تنتقل المعلومة الميدانية في أجزاء من الثانية من دورية الساحات والمخرج الغربي إلى دورية المدخل الرئيسي ودوريات الفرز في دواري بطحان والإسكان وإشارة العارضة، مما وحّد إيقاع العمل الميداني وجعل الاستجابة للمتغيرات فوريةً واستباقية."
    ),
    (
        "رابع عشر",
        "الدور الرقابي الوقائي للدورية السرية وضبط السلوكيات المرورية",
        "عزّز قسم مرور العارضة منظومة الضبط الرسمي العلني بإسناد المهمة بدورية سرية طوافة تغطي نطاق المتنزه والمحاور المؤدية إليه، اضطلعت بمهام المراقبة غير المرئية لرصد أي سلوكيات مرورية خاطئة أو متهورة كالتجاوز الخطر، أو عرقلة السير، أو الانشغال بغير الطريق، والتعامل الفوري النظامي معها، مما حقق تكاملاً رادعاً جمع بين الهيبة المرورية العلنية والرقابة السلوكية الدقيقة."
    ),
    (
        "خامس عشر",
        "تأمين مسارات الطوارئ والإخلاء والسلامة العامة بالمتنزه",
        "وضعت الخطة متطلبات السلامة العامة وإدارة الطوارئ في صدارة أولوياتها؛ حيث جرى تأمين وحماية مسار طوارئ مفتوح وسالك على مدار الساعة يربط المحاور الرئيسية بالمحافظة بقمة المطل وساحاته الداخلية، بما يكفل وصول مركبات الهلال الأحمر أو الدفاع المدني أو فرق المساندة الفنية في زمن قياسي دون أي عوائق مرورية في حال حدوث أي طارئ صحي أو فني."
    ),
    (
        "سادس عشر",
        "التكامل الأمني والمؤسسي مع المحافظة والأمانة والجهات الشريكة",
        "عكست المهمة نموذجاً متميزاً للتكامل المؤسسي والتنسيق الميداني المشترك بين قسم مرور محافظة العارضة ومحافظة العارضة وبلدية المحافظة (أمانة منطقة جازان) والجهات الأمنية والخدمية المساندة؛ حيث تكاملت الترتيبات التنظيمية واللوحات الإرشادية وتهيئة المداخل والمواقف في منظومة عمل واحدة أخرجت حفل الافتتاح بمظهر حضاري وتنظيمي يليق بمكانة المنطقة."
    ),
    (
        "سابع عشر",
        "المرور المجتمعي وأنسنة المشهد السياحي وجودة تجربة الزائر",
        "جسّد رجال المرور في الميدان أسمى معاني الأمن الإنساني والمرور المجتمعي؛ من خلال استقبال الزوار والعائلات وكبار السن بروح المبادرة واللباقة، وتقديم الإرشاد الواضح والبدائل السلسة أثناء فترات التفويج التنظيمي، والجمع المتزن بين صرامة تطبيق النظام ومرونة التسهيل والتيسير، مما عزز الشعور بالطمأنينة ورفع مستوى الرضا العام لدى مرتادي المتنزه."
    ),
    (
        "ثامن عشر",
        "الجاهزية القياسية والانضباط المسلكي لمنسوبي قسم مرور محافظة العارضة",
        "جاء التميز الميداني في تأمين هذه الفعالية ثمرةً مباشرةً لبيئة الانضباط العسكري والمؤسسي الراسخة في قسم مرور محافظة العارضة؛ حيث التزمت القوة المشاركة بالقيافة القياسية والمظهر المشرف، والمباشرة المبكرة في نقاط التمركز دون تأخير، واليقظة التامة حتى انتهاء المهمة، محققةً نسبة انضباط سلوكي وميداني بلغت (100%) وبسجل خالٍ تماماً من أي ملاحظات مسلكية (صفر مخالفات) و(صفر حوادث مرورية)."
    ),
    (
        "تاسع عشر",
        "الإسناد الميداني التكاملي ودعم أقسام المرور المجاورة بالأفراد المتميزين",
        "تجسيداً لروح الفريق الواحد والتكامل العملياتي بين أقسام المرور التابعة لإدارة مرور منطقة جازان، وبمتابعة وتوجيه مباشر من سعادتكم؛ حظيت الخطة الميدانية لقسم مرور محافظة العارضة بإسنادٍ نوعي فاعل تمثّل في دعم القسم بعددٍ من الأفراد المتميزين من أقسام المرور المجاورة. وقد شكّلت هذه الكوادر المساندة إضافةً ميدانيةً محوريةً؛ حيث اندمج الأفراد المشاركون بسلاسةٍ تامة مع زملائهم في مرور العارضة ضمن نقاط التمركز والفرز والتفويج، وأظهروا كفاءةً ميدانيةً عاليةً وحضوراً يقظاً وانضباطاً مسلكياً مشرفاً، وكان لجهودهم المخلصة وتميزهم الميداني دورٌ كبيرٌ وملموسٌ في إحكام السيطرة المرورية واستيعاب كثافة الزوار وإنجاح تغطية حفل الافتتاح بأعلى معايير الاحترافية."
    ),
    (
        "عشرون",
        "المواءمة الشاملة مع معايير جائزة معالي مدير الأمن العام للتميز والنموذج المرجعي المستدام",
        "تُتوّج هذه المبادرة الميدانية استيفاءً كاملاً لمعايير جائزة معالي مدير الأمن العام للتميز في أبعادها القيادية والتشغيلية والوقائية والتكاملية. كما يُرسي هذا التقرير وهندسة التفويج الترددي المطبقة فيه (دليلاً تشغيلياً ونموذجاً مرجعياً قياسياً مستداماً) جاهزاً للتطبيق والتعميم في تأمين المواسم السياحية والإجازات ومشروعات تطوير المطلات الجبلية الثلاثين التي أطلقها سمو أمير منطقة جازان في المحافظات الجبلية بالمنطقة."
    ),
]


def clean_text(val):
    if val is None or pd.isna(val):
        return ""
    return html.escape(str(val).strip())


def format_paragraphs(val):
    if val is None:
        return ""
    blocks = [clean_text(p) for p in str(val).split("\n") if p.strip()]
    return "".join(f"<p class='prose-p'>{b}</p>" for b in blocks)


def get_default_logo_uri():
    root_dir = Path(__file__).resolve().parent.parent
    for candidate in [root_dir / "traffic_logo.png", Path("traffic_logo.png")]:
        if candidate.exists():
            b64 = base64.b64encode(candidate.read_bytes()).decode("utf-8")
            return f"data:image/png;base64,{b64}"
    return None


def image_to_data_uri(uploaded_file, max_dim=1400, jpeg_quality=85, keep_png=False):
    if uploaded_file is None:
        return None
    raw_bytes = uploaded_file.getvalue()
    if HAS_PIL:
        try:
            img = Image.open(io.BytesIO(raw_bytes))
            img = ImageOps.exif_transpose(img)
            if keep_png:
                img.thumbnail((500, 500), Image.Resampling.LANCZOS)
                buf = io.BytesIO()
                img.save(buf, format="PNG", optimize=True)
                b64 = base64.b64encode(buf.getvalue()).decode("utf-8")
                return f"data:image/png;base64,{b64}"
            if img.mode in ("RGBA", "LA", "P"):
                bg = Image.new("RGB", img.size, (255, 255, 255))
                if img.mode == "P":
                    img = img.convert("RGBA")
                bg.paste(img, mask=img.split()[-1] if img.mode in ("RGBA", "LA") else None)
                img = bg
            elif img.mode != "RGB":
                img = img.convert("RGB")
            img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            img.save(buf, format="JPEG", quality=jpeg_quality, optimize=True)
            b64 = base64.b64encode(buf.getvalue()).decode("utf-8")
            return f"data:image/jpeg;base64,{b64}"
        except Exception:
            pass
    mime = getattr(uploaded_file, "type", None) or "image/jpeg"
    b64 = base64.b64encode(raw_bytes).decode("utf-8")
    return f"data:{mime};base64,{b64}"


def render_matl_award_report():
    st.page_link("app.py", label="\U0001f3e0 العودة إلى الصفحة الرئيسية لمنصة تميز", use_container_width=True)

    try:
        st.sidebar.markdown("### \U0001f9ed التنقل في منصة تميز")
        st.sidebar.page_link("app.py", label="\U0001f3e0 الصفحة الرئيسية للمنصة")
        st.sidebar.page_link("pages/01_تقرير_افتتاح_المطل.py", label="\U0001f3c6 التقرير الشامل (20 بنداً)")
    except Exception:
        pass

    st.markdown(
        """
        <style>
            .block-container { direction: rtl; text-align: right; }
            div[data-testid="stExpander"] details summary p { font-weight: 800; font-size: 16px; }
            label, .stTextInput input, .stTextArea textarea { direction: rtl; text-align: right; font-size: 14px; }
            div[data-testid="stDataFrame"] { direction: ltr; }
        </style>
        <div style="background: linear-gradient(135deg, #073b22, #12613c); padding: 20px 26px; border-radius: 12px; color: white; direction: rtl; text-align: right; margin-bottom: 18px; border-bottom: 4px solid #d4af37;">
            <h3 style="margin:0; font-family: 'Tajawal', sans-serif;">\U0001f3c6 التقرير الميداني والمؤسسي الشامل (20 بنداً تفصيلياً)  ملف جائزة معالي مدير الأمن العام</h3>
            <p style="margin:6px 0 0 0; opacity: 0.95; font-size: 14.5px;">نسخة قيادية موسعة موجهة لسعادة مدير إدارة مرور منطقة جازان (شاملة إسناد الأقسام المجاورة وبدون رموز ميدانية)</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("\u2699\ufe0f تحرير بيانات التقرير والبنود العشرين المفصلة (محمّلة مسبقاً بالكامل وجاهزة للطباعة)", expanded=False):
        t_basic, t_patrols, t_b1, t_b2, t_b3, t_b4 = st.tabs([
            "\U0001f4cb البيانات والديباجة",
            "\U0001f693 جدول الدوريات (7)",
            "\U0001f4d1 البنود (1 - 5)",
            "\U0001f4d1 البنود (6 - 10)",
            "\U0001f4d1 البنود (11 - 15)",
            "\U0001f4d1 البنود (16 - 20)",
        ])

        with t_basic:
            col1, col2, col3 = st.columns(3)
            with col1:
                ref_no = st.text_input("الرقم المرجعي للتقرير", value="ت م / ع / 1448/24", key="v3_ref")
                hijri_date = st.text_input("التاريخ الهجري", value="الخميس 1448/06/24هـ", key="v3_hijri")
                greg_date = st.text_input("التاريخ الميلادي", value="2026/12/03م", key="v3_greg")
            with col2:
                event_title = st.text_input(
                    "عنوان المهمة / المناسبة",
                    value="الافتتاح الرسمي لمشروع تطوير مطل العارضة (متنزه مطل الأمير محمد بن ناصر)",
                    key="v3_event",
                )
                recipient_line = st.text_input(
                    "المخاطَب الرسمي بالتقرير",
                    value="سعادة مدير إدارة مرور منطقة جازان",
                    key="v3_recip",
                )
                recipient_honorific = st.text_input("عبارة التوقير", value="حفظه الله", key="v3_hon")
            with col3:
                total_patrols = st.text_input("القوة الآلية المشاركة", value="7 دوريات (6 رسمية علنية + 1 سرية)", key="v3_patrols")
                density_level = st.text_input("مستوى الكثافة المرورية", value="متوسطة ومنظمة بانسيابية تامة (100%)", key="v3_density")
                accidents_count = st.text_input("الحوادث والارتدادات المسجلة", value="صفر (0)  أمان مروري تام", key="v3_acc")

            col_s1, col_s2 = st.columns(2)
            with col_s1:
                prepared_role = st.text_input("صفة معدّ التقرير", value="إعداد وتوثيق / رئيس وحدة الحوادث بقسم مرور العارضة", key="v3_prole")
                prepared_by = st.text_input("اسم معدّ التقرير", value="رقيب / فهد بن أحمد مجرشي", key="v3_pby")
            with col_s2:
                approved_role = st.text_input("صفة المعتمد", value="يعتمد ،، مدير قسم مرور محافظة العارضة", key="v3_arole")
                approved_by = st.text_input("اسم مدير القسم", value="رئيس رقباء / سلمان بن علي دوشي", key="v3_aby")

            intro_text = st.text_area(
                "الديباجة الاستهلالية والخطاب الرسمي لسعادة مدير الإدارة",
                value=(
                    "انطلاقاً من الدور المحوري والرسالة الأمنية والميدانية التي تضطلع بها منظومة الأمن العام ممثلةً في الإدارة العامة للمرور، "
                    "وترجمةً لتوجيهات القيادة الرشيدة -أيدها الله- ومستهدفات رؤية المملكة (2030) الرامية إلى تعزيز جودة الحياة وتمكين الحراك السياحي "
                    "والتنموي في مختلف مناطق المملكة؛ يرفع قسم مرور محافظة العارضة إلى مقام سعادتكم هذا التقرير الميداني والمؤسسي التفصيلي الشامل (المكوّن من عشرين بنداً تخصصياً) "
                    "بشأن تنفيذ الخطة المرورية والتنظيمية لتأمين الافتتاح الرسمي لمشروع تطوير مطل العارضة (متنزه مطل الأمير محمد بن ناصر بمحافظة العارضة).\n"
                    "وتكتسب هذه المهمة الميدانية أهميةً استثنائيةً بالغة؛ كونها تواكب تدشين صاحب السمو الملكي الأمير محمد بن عبدالعزيز أمير منطقة جازان، "
                    "وبحضور سمو نائبه صاحب السمو الأمير ناصر بن محمد -حفظهما الله- لمشروع تطوير مطل العارضة، وإطلاق سموه لخطة إنشاء وتطوير (30) مطلاً "
                    "في المحافظات الجبلية بالمنطقة لتعزيز الوجهات السياحية واستثمار المقومات الطبيعية بالتكامل مع أمانة منطقة جازان (خلال استقبال سموه لأمين المنطقة م. يحيى الغزواني)، "
                    "وما صاحب يوم الافتتاح الرسمي من توافد كثيف للوفود الرسمية والأهالي والزوار والمتنزهين للاستمتاع بهذه الوجهة الجبلية البارزة، "
                    "الأمر الذي استوجب استنفاراً ميدانياً منظماً وإسناداً تكاملياً متميزاً وهندسةً مروريةً استباقية تضمن أقصى درجات السلامة والانسيابية المرورية منذ لحظة انطلاق الفعالية وحتى انتهائها."
                ),
                height=175,
                key="v3_intro",
            )

            closing_text = st.text_area(
                "الخاتمة الرسمية والرفع لسعادة مدير الإدارة",
                value=(
                    "وختاماً،، يرفع قسم مرور محافظة العارضة هذا التقرير الميداني والمؤسسي المتكامل بعشرين بنداً تفصيلياً إلى مقام سعادتكم، توثيقاً للجهود الميدانية المبذولة من منسوبي القسم والأفراد المساندين من أقسام المرور المجاورة في تأمين افتتاح هذا المشروع السياحي والتنموي البارز، "
                    "وإبرازاً لمنهجية العمل المروري الاحترافي ضمن ملف جائزة معالي مدير الأمن العام للتميز؛ سائلين المولى عز وجل أن يديم على وطننا الغالي نعمة الأمن والأمان والازدهار "
                    "في ظل قيادته الرشيدة -أيدها الله-، ومجددين العهد على مواصلة البذل والعطاء الميداني بأعلى معايير الكفاءة والانضباط وفق توجيهات معالي مدير الأمن العام ومتابعة سعادتكم الدائمة."
                ),
                height=115,
                key="v3_closing",
            )

        with t_patrols:
            default_patrols = pd.DataFrame(
                [
                    {
                        "م": "1",
                        "المحور / نقطة التمركز": "دوار بطحان ودوار الإسكان",
                        "نوع الدورية": "رسمية علنية",
                        "المهام العملياتية والتنظيمية المنفذة": "نقطة الفرز والفلترة المبكرة للحركة القادمة للمحافظة، إرشاد الزوار، وتنفيذ التحويل الاستباقي المرن عند امتلاء مواقف المطل.",
                    },
                    {
                        "م": "2",
                        "المحور / نقطة التمركز": "إشارة العارضة الرئيسية",
                        "نوع الدورية": "رسمية علنية",
                        "المهام العملياتية والتنظيمية المنفذة": "موازنة التدفقات المرورية في التقاطع المحوري، إعطاء الأولوية الانسيابية، ومنع تراكم المركبات المتجهة نحو محور المطل.",
                    },
                    {
                        "م": "3",
                        "المحور / نقطة التمركز": "مسار الصعود الجبلي للمطل",
                        "نوع الدورية": "رسمية علنية",
                        "المهام العملياتية والتنظيمية المنفذة": "تأمين سلامة المركبات في المنعطفات المرتفعة، منع التجاوز الخاطئ أو الوقوف الجانبي العشوائي، وحفظ مسار الطوارئ مفتوحاً.",
                    },
                    {
                        "م": "4",
                        "المحور / نقطة التمركز": "المدخل الرئيسي للمتنزه",
                        "نوع الدورية": "رسمية علنية",
                        "المهام العملياتية والتنظيمية المنفذة": "التحكم المباشر ببوابة الدخول، وتنفيذ بروتوكول الإغلاق الاحترازي المؤقت وإعادة الفتح التدريجي بنظام التفويج المنظم.",
                    },
                    {
                        "م": "5",
                        "المحور / نقطة التمركز": "الساحات والمواقف الداخلية",
                        "نوع الدورية": "رسمية علنية",
                        "المهام العملياتية والتنظيمية المنفذة": "تنظيم اصطفاف المركبات، تأمين مسار ومواقف الوفود الرسمية، منع إغلاق المسارات الداخلية، والرفع اللحظي بنسبة إشغال المواقف.",
                    },
                    {
                        "م": "6",
                        "المحور / نقطة التمركز": "المخرج الغربي للمتنزه",
                        "نوع الدورية": "رسمية علنية",
                        "المهام العملياتية والتنظيمية المنفذة": "تسيير مغادرة المركبات بانسيابية مستمرة، وفصل مسار الخروج نهائياً عن مسار الدخول لمنع التعارض المروري وإشعار البوابة بالشواغر.",
                    },
                    {
                        "م": "7",
                        "المحور / نقطة التمركز": "نطاق المتنزه والمحاور المؤدية",
                        "نوع الدورية": "دورية سرية",
                        "المهام العملياتية والتنظيمية المنفذة": "المراقبة المرورية غير المرئية لرصد أي سلوكيات متهورة أو مخالفات مؤثرة على سلامة المتنزهين والتدخل الميداني الفوري عند اللزوم.",
                    },
                ]
            )
            edited_patrols = st.data_editor(
                default_patrols,
                num_rows="dynamic",
                use_container_width=True,
                key="v3_patrols_editor",
            )

        user_items = []
        group_tabs = [(t_b1, 0, 5), (t_b2, 5, 10), (t_b3, 10, 15), (t_b4, 15, 20)]
        for tab_obj, start_i, end_i in group_tabs:
            with tab_obj:
                for idx in range(start_i, end_i):
                    ord_ar, def_title, def_body = DEFAULT_TWENTY_ITEMS[idx]
                    num_label = idx + 1
                    st.markdown(f"**البند ({num_label:02d})  {ord_ar}:**")
                    it_title = st.text_input(
                        f"عنوان البند {num_label}",
                        value=def_title,
                        key=f"matl_v3_title_{num_label}",
                    )
                    it_body = st.text_area(
                        f"نص البند {num_label}",
                        value=def_body,
                        height=105,
                        key=f"matl_v3_body_{num_label}",
                    )
                    user_items.append((num_label, ord_ar, it_title, it_body))

    st.markdown("##### \U0001f4f8 إرفاق التوثيق الإعلامي والميداني للتقرير (اختياري  يُدرج كملحق بصري فاخر)")
    u_col1, u_col2, u_col3 = st.columns([1, 1.3, 1.7])
    with u_col1:
        logo_file = st.file_uploader("تغيير شعار المرور (مربوط تلقائياً)", type=["png", "jpg", "jpeg"])
    with u_col2:
        emarah_photo = st.file_uploader("صورة خبر التدشين الرسمي (إمارة جازان)", type=["png", "jpg", "jpeg"])
    with u_col3:
        field_photos = st.file_uploader(
            "صور الانتشار الميداني للدوريات في المطل (يقبل حتى 20 صورة ميدانية)",
            type=["png", "jpg", "jpeg", "webp"],
            accept_multiple_files=True,
        )
        if field_photos:
            shown_cnt = min(len(field_photos), MAX_FIELD_PHOTOS)
            extra_note = f"  تم اعتماد أول {MAX_FIELD_PHOTOS} صورة" if len(field_photos) > MAX_FIELD_PHOTOS else ""
            st.caption(f"\u2705 تم إرفاق ({shown_cnt}) صورة ميدانية جاهزة للدمج والطباعة{extra_note}")

    s_ref = clean_text(ref_no)
    s_hijri = clean_text(hijri_date)
    s_greg = clean_text(greg_date)
    s_event = clean_text(event_title)
    s_recipient = clean_text(recipient_line)
    s_honorific = clean_text(recipient_honorific)
    s_patrols = clean_text(total_patrols)
    s_density = clean_text(density_level)
    s_accidents = clean_text(accidents_count)
    s_prep_role = clean_text(prepared_role)
    s_prep_by = clean_text(prepared_by)
    s_app_role = clean_text(approved_role)
    s_app_by = clean_text(approved_by)

    html_intro = format_paragraphs(intro_text)
    html_closing = format_paragraphs(closing_text)

    # بناء جدول الدوريات السبع (بدون عمود الرموز الميدانية) لإدراجه داخل البند الخامس
    rows_html = ""
    row_counter = 0
    for _, row in edited_patrols.iterrows():
        loc_val = clean_text(row.get("المحور / نقطة التمركز", ""))
        type_val = clean_text(row.get("نوع الدورية", ""))
        task_val = clean_text(row.get("المهام العملياتية والتنظيمية المنفذة", ""))
        if not any([loc_val, type_val, task_val]):
            continue
        row_counter += 1
        m_val = clean_text(row.get("م", "")) or str(row_counter)
        badge_bg = "#fdf3d7" if "سرية" in type_val else "#e8f4ee"
        badge_col = "#8a6100" if "سرية" in type_val else "#073b22"
        rows_html += f"""
        <tr>
            <td style="text-align:center; font-weight:800;">{m_val}</td>
            <td style="font-weight:800; color:#073b22;">{loc_val}</td>
            <td style="text-align:center;"><span style="background:{badge_bg}; color:{badge_col}; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">{type_val}</span></td>
            <td style="text-align:justify;">{task_val}</td>
        </tr>
        """

    patrol_table_html = f"""
    <table style="margin-top:10px;">
        <thead>
            <tr>
                <th style="width:7%;">م</th>
                <th style="width:26%;">المحور / نقطة التمركز</th>
                <th style="width:16%;">نوع الدورية</th>
                <th style="width:51%;">المهام العملياتية والتنظيمية المنفذة</th>
            </tr>
        </thead>
        <tbody>
            {rows_html}
        </tbody>
    </table>
    """

    excellence_pillars_html = """
    <div class="excellence-grid">
        <div class="ex-item">
            <strong>1. ركيزة التخطيط الوقائي والأمن الاستباقي</strong>
            الانتقال من رد الفعل إلى المبادرة الهندسية عبر الفرز المبكر في دواري بطحان والإسكان وإشارة العارضة قبل وصول الكثافات إلى المنعطفات الجبلية.
        </div>
        <div class="ex-item">
            <strong>2. ركيزة التكامل الميداني وإسناد الأقسام المجاورة</strong>
            التناغم العملياتي المشرف بين منسوبي مرور العارضة والأفراد المتميزين المساندين من أقسام المرور المجاورة بنظام التفويج الترددي والفصل المساري التام.
        </div>
        <div class="ex-item">
            <strong>3. ركيزة جودة الحياة وأنسنة المشهد السياحي</strong>
            مواكبة مشروعات تطوير المطلات الجبلية بمنطقة جازان بحضور مروري حضاري يجمع بين الحزم النظامي ورفعة التعامل الإنساني مع الزوار.
        </div>
        <div class="ex-item">
            <strong>4. ركيزة كفاءة الأداء واستدامة الأثر العملياتي</strong>
            تحقيق (100% انضباط وسيطرة ميدانية) و(صفر حوادث أو ارتدادات) وتوثيق الخطة كمنهجية مرجعية مستدامة لتأمين الفعاليات والمطلات الجبلية بالمنطقة.
        </div>
    </div>
    """

    # بناء البنود العشرين بالكامل بتصميم رسمي متناسق
    twenty_items_html = ""
    for num_label, ord_ar, it_title, it_body in user_items:
        s_title = clean_text(it_title)
        s_body_html = format_paragraphs(it_body)
        extra_block = ""
        avoid_cls = "item-card avoid-break"
        if num_label == 5:
            extra_block = patrol_table_html
            avoid_cls = "item-card"
        elif num_label == 20:
            extra_block = excellence_pillars_html
            avoid_cls = "item-card"

        twenty_items_html += f"""
        <div class="{avoid_cls}">
            <div class="item-header">
                <span class="item-badge">البند {num_label:02d}</span>
                <span class="item-title-text">{ord_ar}: {s_title}</span>
            </div>
            <div class="item-body">
                {s_body_html}
                {extra_block}
            </div>
        </div>
        """

    logo_uri = image_to_data_uri(logo_file, keep_png=True) or get_default_logo_uri()
    logo_html = (
        f'<img src="{logo_uri}" style="height:86px; object-fit:contain;" />'
        if logo_uri
        else '<div style="border:2px solid #c5a059; color:#073b22; font-weight:800; padding:10px 18px; border-radius:8px; font-size:14px;">ملف جائزة التميز<br>مرور محافظة العارضة</div>'
    )

    media_cards = []
    if emarah_photo is not None:
        e_uri = image_to_data_uri(emarah_photo)
        media_cards.append(
            f"""
            <div class="photo-card">
                <img src="{e_uri}" style="width:100%; height:185px; object-fit:contain; background:#f8faf9; border-radius:6px;" />
                <div class="photo-cap">التوثيق الرسمي لتدشين سمو أمير منطقة جازان وسمو نائبه لمشروع تطوير مطل العارضة</div>
            </div>
            """
        )
    if field_photos:
        for idx, photo in enumerate(field_photos[:MAX_FIELD_PHOTOS], start=1):
            p_uri = image_to_data_uri(photo)
            media_cards.append(
                f"""
                <div class="photo-card">
                    <img src="{p_uri}" style="width:100%; height:190px; object-fit:cover; border-radius:6px;" />
                    <div class="photo-cap">توثيق ميداني ({idx})  تمركز وانتشار دوريات قسم مرور محافظة العارضة بالمطل</div>
                </div>
                """
            )

    photos_section_html = ""
    if media_cards:
        rows_chunks = []
        for i in range(0, len(media_cards), 2):
            pair = media_cards[i:i + 2]
            if len(pair) == 1:
                rows_chunks.append(f'<div class="photo-row single-photo">{pair[0]}</div>')
            else:
                rows_chunks.append(f'<div class="photo-row">{pair[0]}{pair[1]}</div>')
        joined_rows = "".join(rows_chunks)
        photos_section_html = f"""
        <div class="item-card photos-section-card">
            <div class="item-header">
                <span class="item-badge">ملحق بصري ({len(media_cards)} صور)</span>
                <span class="item-title-text">الملاحق التوثيقية والإعلامية للانتشار الميداني بمطل العارضة</span>
            </div>
            <div class="item-body">
                {joined_rows}
            </div>
        </div>
        """

    css_and_js = """
        <meta charset="UTF-8">
        <title>التقرير الميداني والمؤسسي الشامل (20 بنداً) - افتتاح مطل العارضة</title>
        <link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">
        <style>
            * { box-sizing: border-box; font-family: 'Tajawal', sans-serif; }
            body { margin: 0; padding: 14px; background: #e6ece8; direction: rtl; color: #111827; }
            .toolbar {
                max-width: 210mm; margin: 0 auto 14px auto;
                display: flex; justify-content: space-between; align-items: center;
                background: #ffffff; padding: 10px 16px; border-radius: 10px;
                border: 1px solid #c5d8ce; box-shadow: 0 2px 8px rgba(0,0,0,0.08);
            }
            .print-btn {
                background: linear-gradient(135deg, #073b22, #146c43); color: #ffffff;
                border: 2px solid #d4af37; padding: 10px 24px; border-radius: 8px;
                font-size: 15px; font-weight: 800; cursor: pointer;
                box-shadow: 0 3px 10px rgba(7,59,34,0.25);
            }
            .print-btn:hover { opacity: 0.93; }
            .a4-page {
                width: 210mm; margin: 0 auto; background: #ffffff;
                padding: 13mm 14mm; border: 2.5px solid #073b22; border-radius: 4px;
                box-shadow: 0 8px 26px rgba(0,0,0,0.12); position: relative;
                -webkit-box-decoration-break: clone; box-decoration-break: clone;
            }
            .top-header {
                display: flex; justify-content: space-between; align-items: center; gap: 14px;
                border-bottom: 3.5px double #c5a059; padding-bottom: 12px; margin-bottom: 14px;
            }
            .header-right {
                width: 35%; font-size: 13.2px; line-height: 1.75; font-weight: 800; color: #073b22;
            }
            .header-center { width: 30%; text-align: center; }
            .header-left {
                width: 35%; text-align: left; font-size: 13px; line-height: 1.75; color: #1f2937; font-weight: 700;
            }
            .doc-badge {
                display: inline-block; background: #fdf6e3; border: 1px solid #c5a059;
                color: #7c5810; font-size: 11.5px; font-weight: 800; padding: 3px 10px;
                border-radius: 20px; margin-top: 4px;
            }
            .award-banner {
                background: linear-gradient(90deg, #073b22, #125e3a, #073b22); color: #ffffff;
                text-align: center; padding: 12px 16px; border-radius: 8px; margin-bottom: 15px;
                border-bottom: 4px solid #d4af37;
            }
            .award-banner h1 { margin: 0; font-size: 17.5px; font-weight: 800; line-height: 1.5; }
            .award-banner p { margin: 4px 0 0 0; font-size: 13px; color: #f9e8b8; font-weight: 700; }

            .salutation-box {
                background: #fbfdfc; border: 1px solid #cddfd4; border-right: 5px solid #073b22;
                border-radius: 8px; padding: 14px 18px; margin-bottom: 15px;
                page-break-inside: avoid; break-inside: avoid;
            }
            .salutation-top {
                display: flex; justify-content: space-between; align-items: center;
                font-size: 16px; font-weight: 800; color: #073b22; margin-bottom: 6px;
            }
            .salam-line {
                font-size: 14.5px; font-weight: 800; color: #8c6518; margin-bottom: 8px;
            }
            .prose-p {
                font-size: 13.6px; font-weight: 500; line-height: 1.88; color: #111827;
                text-align: justify; margin: 0 0 7px 0;
            }
            .prose-p:last-child { margin-bottom: 0; }

            .kpi-grid {
                display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px;
                margin-bottom: 16px; page-break-inside: avoid; break-inside: avoid;
            }
            .kpi-card {
                background: #f5faf7; border: 1px solid #bcd4c6; border-top: 4px solid #073b22;
                border-radius: 8px; padding: 9px 8px; text-align: center;
            }
            .kpi-label { font-size: 11.8px; color: #374151; font-weight: 700; }
            .kpi-val { font-size: 13.2px; color: #073b22; font-weight: 800; margin-top: 4px; }

            .item-card {
                border: 1px solid #d4e2da; border-radius: 8px; background: #ffffff;
                margin-bottom: 12px; overflow: hidden;
            }
            .avoid-break {
                page-break-inside: avoid; break-inside: avoid;
            }
            .item-header {
                display: flex; align-items: center; gap: 10px;
                background: linear-gradient(90deg, #edf5f0, #f9fbfa);
                border-bottom: 1px solid #d4e2da; border-right: 5px solid #c5a059;
                padding: 7px 12px;
                page-break-after: avoid; break-after: avoid;
            }
            .item-badge {
                background: #073b22; color: #f9e8b8; border: 1px solid #c5a059;
                font-size: 12px; font-weight: 800; padding: 2px 10px; border-radius: 14px;
                white-space: nowrap;
            }
            .item-title-text {
                color: #073b22; font-size: 14.5px; font-weight: 800; line-height: 1.45;
            }
            .item-body {
                padding: 10px 14px;
            }

            table { width: 100%; border-collapse: collapse; font-size: 12.8px; }
            thead { display: table-header-group; }
            tr { page-break-inside: avoid; break-inside: avoid; }
            th {
                background: #073b22; color: #ffffff; padding: 8px 7px;
                border: 1px solid #073b22; font-weight: 800; font-size: 12.8px;
            }
            td {
                padding: 7px 8px; border: 1px solid #bdcfc5;
                line-height: 1.62; color: #111827; font-weight: 500;
            }
            tr:nth-child(even) { background: #f7fbf9; }

            .excellence-grid {
                display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin-top: 10px;
            }
            .ex-item {
                border: 1px solid #d8ccb2; background: #fffdf8; border-top: 3px solid #c5a059;
                border-radius: 7px; padding: 9px 11px; font-size: 12.8px; line-height: 1.72;
                color: #111827; font-weight: 500; text-align: justify;
                page-break-inside: avoid; break-inside: avoid;
            }
            .ex-item strong { color: #7c5810; font-size: 13.3px; display: block; margin-bottom: 3px; font-weight: 800; }

            .photos-section-card { overflow: visible !important; }
            .photo-row {
                display: flex; justify-content: space-between; gap: 12px;
                margin-bottom: 12px; page-break-inside: avoid; break-inside: avoid;
            }
            .photo-row:last-child { margin-bottom: 0; }
            .photo-row .photo-card { width: calc(50% - 6px); flex: 0 0 calc(50% - 6px); }
            .photo-row.single-photo { justify-content: center; }
            .photo-row.single-photo .photo-card { width: 62%; flex: 0 0 62%; }
            .photo-card {
                border: 1px solid #cbd8d1; border-radius: 8px; padding: 8px;
                text-align: center; background: #fafcfb; page-break-inside: avoid; break-inside: avoid;
            }
            .photo-cap { font-size: 12.2px; color: #073b22; margin-top: 6px; font-weight: 700; }

            .closing-box {
                background: #f8fbf9; border: 1.5px solid #bfd5c8; border-right: 5px solid #073b22;
                border-radius: 8px; padding: 13px 16px; margin-top: 14px;
                page-break-inside: avoid; break-inside: avoid;
            }
            .respect-line {
                text-align: center; font-size: 14.5px; font-weight: 800;
                color: #073b22; margin-top: 10px;
            }

            .footer-sign {
                display: flex; justify-content: space-between; margin-top: 20px; padding-top: 14px;
                border-top: 2px dashed #9fb8ab; font-size: 14px;
                page-break-inside: avoid; break-inside: avoid;
            }
            .sign-box { text-align: center; width: 46%; }
            .sign-role { color: #073b22; font-weight: 800; margin-bottom: 28px; font-size: 13.8px; }
            .sign-name { font-weight: 800; color: #111827; font-size: 14.5px; }

            @page { size: A4 portrait; margin: 10mm 11mm; }
            @media print {
                body { background: #ffffff; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
                .toolbar { display: none !important; }
                .a4-page {
                    width: 100%; margin: 0; padding: 5mm 7mm;
                    box-shadow: none; border: 2px solid #073b22;
                }
            }
        </style>
        <script>
            function printReport() {
                if (window.self !== window.top) {
                    var printWin = window.open('', '_blank');
                    if (printWin) {
                        var printed = false;
                        var triggerPrint = function() {
                            if (printed) return;
                            printed = true;
                            printWin.focus();
                            printWin.print();
                        };
                        printWin.document.open();
                        printWin.document.write('<!DOCTYPE html><html lang="ar" dir="rtl">' + document.documentElement.innerHTML + '</html>');
                        printWin.document.close();
                        if (printWin.document.fonts && printWin.document.fonts.ready) {
                            printWin.document.fonts.ready.then(function() {
                                setTimeout(triggerPrint, 300);
                            });
                        }
                        setTimeout(triggerPrint, 1600);
                        return;
                    }
                }
                window.print();
            }
        </script>
    """

    report_html = f"""<!DOCTYPE html>
    <html lang="ar" dir="rtl">
    <head>
        {css_and_js}
    </head>
    <body>
        <div class="toolbar">
            <span style="font-size:14px; color:#073b22; font-weight:800;">\U0001f4d1 المعاينة الرسمية المعتمدة  (20 بنداً تفصيلياً شاملاً بمقاس A4 جاهزة للطباعة والرفع)</span>
            <button class="print-btn" onclick="printReport()">\U0001f5a8\ufe0f طباعة / حفظ التقرير PDF الفاخر (20 بنداً - A4)</button>
        </div>

        <div class="a4-page">
            <div class="top-header">
                <div class="header-right">
                    المملكة العربية السعودية<br>
                    وزارة الداخلية  الأمن العام<br>
                    الإدارة العامة للمرور<br>
                    إدارة مرور منطقة جازان  قسم مرور محافظة العارضة
                </div>
                <div class="header-center">
                    {logo_html}<br>
                    <span class="doc-badge">ملف جائزة معالي مدير الأمن العام للتميز</span>
                </div>
                <div class="header-left">
                    الرقم المرجعي: {s_ref}<br>
                    التاريخ: {s_hijri}<br>
                    الموافق: {s_greg}<br>
                    نطاق التوثيق: 20 بنداً تخصصياً شاملاً
                </div>
            </div>

            <div class="award-banner">
                <h1>تقرير ميداني ومؤسسي تفصيلي شامل  {s_event}</h1>
                <p>توثيق الخطة المرورية الاستباقية والإسناد الميداني التكاملي وهندسة إدارة الحشود (عشرون بنداً تفصيلياً)</p>
            </div>

            <div class="salutation-box">
                <div class="salutation-top">
                    <span>{s_recipient}</span>
                    <span>{s_honorific}</span>
                </div>
                <div class="salam-line">السلام عليكم ورحمة الله وبركاته،، وبعد:</div>
                {html_intro}
            </div>

            <div class="kpi-grid">
                <div class="kpi-card">
                    <div class="kpi-label">القوة الميدانية والإسناد</div>
                    <div class="kpi-val">{s_patrols}</div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-label">مستوى الحركة والكثافة</div>
                    <div class="kpi-val">{s_density}</div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-label">شمولية التغطية والتوثيق</div>
                    <div class="kpi-val">20 بنداً | 100% انضباط</div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-label">الحوادث أو الاختناقات</div>
                    <div class="kpi-val">{s_accidents}</div>
                </div>
            </div>

            {twenty_items_html}

            {photos_section_html}

            <div class="closing-box">
                {html_closing}
                <div class="respect-line">وتقبلوا سعادتكم خالص التحية وفائق التقدير والاحترام،،،</div>
            </div>

            <div class="footer-sign">
                <div class="sign-box">
                    <div class="sign-role">{s_prep_role}</div>
                    <div class="sign-name">{s_prep_by}</div>
                </div>
                <div class="sign-box">
                    <div class="sign-role">{s_app_role}</div>
                    <div class="sign-name">{s_app_by}</div>
                </div>
            </div>
        </div>
    </body>
    </html>
    """

    st.download_button(
        label="\U0001f4e5 تحميل التقرير الشامل (20 بنداً) كملف مستقل للطباعة الفورية (HTML A4)",
        data=report_html.encode("utf-8"),
        file_name="Tamayouz_Matl_20_Items_Executive_Report.html",
        mime="text/html",
        use_container_width=True,
    )

    preview_h = min(2400 + ((len(media_cards) + 1) // 2) * 245, 5500)
    components.html(report_html, height=preview_h, scrolling=True)


render_matl_award_report()