import base64
import html
from pathlib import Path
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

try:
    st.set_page_config(
        page_title="منصة تميز - التقرير التفصيلي الشامل لافتتاح مطل العارضة",
        page_icon="\U0001f3c6",
        layout="wide",
        initial_sidebar_state="expanded",
    )
except Exception:
    pass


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


def image_to_data_uri(uploaded_file):
    if uploaded_file is not None:
        mime = getattr(uploaded_file, "type", None) or "image/png"
        b64 = base64.b64encode(uploaded_file.getvalue()).decode("utf-8")
        return f"data:{mime};base64,{b64}"
    return None


def render_matl_award_report():
    st.page_link("app.py", label="\U0001f3e0 العودة إلى الصفحة الرئيسية لمنصة تميز", use_container_width=True)

    try:
        st.sidebar.markdown("### \U0001f9ed التنقل في منصة تميز")
        st.sidebar.page_link("app.py", label="\U0001f3e0 الصفحة الرئيسية للمنصة")
        st.sidebar.page_link("pages/01_تقرير_افتتاح_المطل.py", label="\U0001f3c6 التقرير الشامل لافتتاح المطل")
    except Exception:
        pass

    st.markdown(
        """
        <style>
            .block-container { direction: rtl; text-align: right; }
            div[data-testid="stExpander"] details summary p { font-weight: 800; font-size: 16px; }
            label, .stTextInput input, .stTextArea textarea { direction: rtl; text-align: right; font-size: 14.5px; }
            div[data-testid="stDataFrame"] { direction: ltr; }
        </style>
        <div style="background: linear-gradient(135deg, #073b22, #12613c); padding: 20px 26px; border-radius: 12px; color: white; direction: rtl; text-align: right; margin-bottom: 18px; border-bottom: 4px solid #d4af37;">
            <h3 style="margin:0; font-family: 'Tajawal', sans-serif;">\U0001f3c6 التقرير الميداني التفصيلي الشامل  ملف جائزة معالي مدير الأمن العام للتميز</h3>
            <p style="margin:6px 0 0 0; opacity: 0.95; font-size: 14.5px;">صياغة قيادية مفصلة موجهة لسعادة مدير إدارة مرور منطقة جازان (شاملة الديباجة الرسمية والمحاور السبعة)</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("\u2699\ufe0f تحرير بيانات ونصوص التقرير التفصيلي (كافة النصوص الرسمية محمّلة مسبقاً وجاهزة للطباعة)", expanded=False):
        col1, col2, col3 = st.columns(3)
        with col1:
            ref_no = st.text_input("الرقم المرجعي للتقرير", value="ت م / ع / 1448/24")
            hijri_date = st.text_input("التاريخ الهجري", value="الخميس 1448/06/24هـ")
            greg_date = st.text_input("التاريخ الميلادي", value="2026/12/03م")
        with col2:
            event_title = st.text_input(
                "عنوان المهمة / المناسبة",
                value="الافتتاح الرسمي لمشروع تطوير مطل العارضة (متنزه مطل الأمير محمد بن ناصر)",
            )
            recipient_line = st.text_input(
                "المخاطَب الرسمي بالتقرير",
                value="سعادة مدير إدارة مرور منطقة جازان",
            )
            recipient_honorific = st.text_input("عبارة التوقير", value="حفظه الله")
        with col3:
            total_patrols = st.text_input("القوة الآلية المشاركة", value="7 دوريات (6 رسمية علنية + 1 سرية)")
            density_level = st.text_input("مستوى الكثافة المرورية", value="متوسطة ومنظمة بانسيابية تامة (100%)")
            accidents_count = st.text_input("الحوادث والارتدادات المسجلة", value="صفر (0)  أمان مروري تام")

        col_s1, col_s2 = st.columns(2)
        with col_s1:
            prepared_role = st.text_input("صفة معدّ التقرير", value="إعداد وتوثيق / رئيس وحدة الحوادث بقسم مرور العارضة")
            prepared_by = st.text_input("اسم معدّ التقرير", value="رقيب / فهد بن أحمد مجرشي")
        with col_s2:
            approved_role = st.text_input("صفة المعتمد", value="يعتمد ،، مدير قسم مرور محافظة العارضة")
            approved_by = st.text_input("اسم مدير القسم", value="رئيس رقباء / سلمان بن علي دوشي")

        intro_text = st.text_area(
            "الديباجة الاستهلالية والخطاب الرسمي لسعادة مدير الإدارة",
            value=(
                "انطلاقاً من الدور المحوري والرسالة الأمنية والميدانية التي تضطلع بها منظومة الأمن العام ممثلةً في الإدارة العامة للمرور، "
                "وترجمةً لتوجيهات القيادة الرشيدة -أيدها الله- ومستهدفات رؤية المملكة (2030) الرامية إلى تعزيز جودة الحياة وتمكين الحراك السياحي "
                "والتنموي في مختلف مناطق المملكة؛ يرفع قسم مرور محافظة العارضة لسعادتكم هذا التقرير الميداني التفصيلي الشامل بشأن تنفيذ الخطة "
                "المرورية والتنظيمية لتأمين الافتتاح الرسمي لمشروع تطوير مطل العارضة (متنزه مطل الأمير محمد بن ناصر بمحافظة العارضة).\n"
                "وتكتسب هذه المهمة الميدانية أهميةً استثنائيةً بالغة؛ كونها تواكب تدشين صاحب السمو الملكي الأمير محمد بن عبدالعزيز أمير منطقة جازان، "
                "وبحضور سمو نائبه صاحب السمو الأمير ناصر بن محمد -حفظهما الله- لمشروع تطوير مطل العارضة، وإطلاق سموه لخطة إنشاء وتطوير (30) مطلاً "
                "في المحافظات الجبلية بالمنطقة لتعزيز الوجهات السياحية واستثمار المقومات الطبيعية بالتكامل مع أمانة منطقة جازان (خلال استقبال سموه لأمين المنطقة م. يحيى الغزواني)، "
                "وما صاحب يوم الافتتاح الرسمي من توافد كثيف للوفود الرسمية والأهالي والزوار والمتنزهين للاستمتاع بهذه الوجهة الجبلية البارزة، "
                "الأمر الذي استوجب استنفاراً ميدانياً منظماً وهندسةً مروريةً استباقية تضمن أقصى درجات السلامة والانسيابية المرورية منذ لحظة انطلاق الفعالية وحتى انتهائها."
            ),
            height=175,
        )

        strategic_text = st.text_area(
            "أولاً: المنطلقات الاستراتيجية والطبيعة الجغرافية للموقع",
            value=(
                "يُعد مطل العارضة أحد أبرز المعالم السياحية والواجهات الجبلية الجاذبة في منطقة جازان، حيث يتميز بموقعه المرتفع وإطلالته البانورامية "
                "التي تستقطب أعداداً كبيرة من المركبات والزوار لاسيما في المناسبات الرسمية وأيام نهاية الأسبوع. وبحكم الطبيعة الطبوغرافية الجبلية للموقع، "
                "فإن الطريق المؤدي إلى قمة المطل يتسم بالانحدار والمنعطفات المتتابعة ومحدودية المسارات مقارنةً بحجم التدفقات الوافدة في يوم الافتتاح، "
                "فضلاً عن محدودية السعة الاستيعابية للمواقف العلوية داخل المتنزه.\n"
                "وبناءً على قراءة ميدانية دقيقة لهذه المعطيات، وبمتابعة وتوجيه مباشر من سعادتكم، بادر قسم مرور محافظة العارضة إلى إعداد خطة تشغيلية "
                "استباقية ترتكز على منع نشوء نقاط الاختناق من جذورها، عبر نقل مركز الثقل التنظيمي من بوابة المتنزه فقط إلى نطاق جغرافي أوسع يبدأ من "
                "الدوارات والتقاطعات الرئيسية داخل المحافظة، مروراً بمسار الصعود الجبلي، ووصولاً إلى الساحات الداخلية ومخارج التفريغ."
            ),
            height=145,
        )

        phases_text = st.text_area(
            "ثانياً: منهجية التخطيط العملياتي ومراحل التنفيذ الثلاث (كل سطر يمثل مرحلة)",
            value=(
                "المرحلة الأولى  الاستعداد والمسح الميداني المبكر: مباشرة المواقع قبل بدء توافد الزوار بوقتٍ كافٍ، وإجراء مسح شامل لمسار الصعود الجبلي ومداخل المتنزه ومخارجه للتأكد من خلوها من أي عوائق أو مركبات متوقفة، وتوزيع الدوريات الرسمية والسرية في نقاط التمركز الحاكمة، واختبار جاهزية الربط اللاسلكي المباشر.\n"
                "المرحلة الثانية  إدارة الذروة وتأمين الوفود الرسمية والزوار: إحكام السيطرة المرورية الكاملة تزامناً مع مراسم الافتتاح وتوافد الزوار، واستيعاب الكثافة المرورية المتوسطة بانسيابية تامة، وتأمين مسارات ومواقف الوفود الرسمية، ومنع الوقوف العشوائي أو التجاوز الخاطئ على المنعطفات الجبلية.\n"
                "المرحلة الثالثة  التفريغ الآمن والعودة التدريجية المسائية: إدارة مرحلة مغادرة المتنزهين في الفترة المسائية عبر تفعيل المخرج الغربي بكامل طاقته لفصل حركة النزول عن حركة الصعود، وضبط سرعات المركبات أثناء الانحدار الجبلي لضمان عودة آمنة ومستقرة لكافة المرتادين حتى خلو الموقع تماماً."
            ),
            height=135,
        )

        st.markdown("##### \U0001f693 ثالثاً: مصفوفة الانتشار الميداني وتوزيع القوة الآلية (7 دوريات متكاملة)")
        default_patrols = pd.DataFrame(
            [
                {
                    "م": "1",
                    "المحور / نقطة التمركز": "دوار بطحان ودوار الإسكان",
                    "نوع الدورية": "رسمية علنية",
                    "الرمز الميداني": "م ر",
                    "المهام العملياتية والتنظيمية المنفذة": "نقطة الفرز والفلترة المبكرة للحركة القادمة للمحافظة، إرشاد الزوار، وتنفيذ التحويل الاستباقي المرن عند امتلاء مواقف المطل.",
                },
                {
                    "م": "2",
                    "المحور / نقطة التمركز": "إشارة العارضة الرئيسية",
                    "نوع الدورية": "رسمية علنية",
                    "الرمز الميداني": "عدل ر",
                    "المهام العملياتية والتنظيمية المنفذة": "موازنة التدفقات المرورية في التقاطع المحوري، إعطاء الأولوية الانسيابية، ومنع تراكم المركبات المتجهة نحو محور المطل.",
                },
                {
                    "م": "3",
                    "المحور / نقطة التمركز": "مسار الصعود الجبلي للمطل",
                    "نوع الدورية": "رسمية علنية",
                    "الرمز الميداني": "مساندة صعود",
                    "المهام العملياتية والتنظيمية المنفذة": "تأمين سلامة المركبات في المنعطفات المرتفعة، منع التجاوز الخاطئ أو الوقوف الجانبي العشوائي، وحفظ مسار الطوارئ مفتوحاً.",
                },
                {
                    "م": "4",
                    "المحور / نقطة التمركز": "المدخل الرئيسي للمتنزه",
                    "نوع الدورية": "رسمية علنية",
                    "الرمز الميداني": "بوابة تحكم",
                    "المهام العملياتية والتنظيمية المنفذة": "التحكم المباشر ببوابة الدخول، وتنفيذ بروتوكول الإغلاق الاحترازي المؤقت وإعادة الفتح التدريجي بنظام التفويج المنظم.",
                },
                {
                    "م": "5",
                    "المحور / نقطة التمركز": "الساحات والمواقف الداخلية",
                    "نوع الدورية": "رسمية علنية",
                    "الرمز الميداني": "تنظيم داخلي",
                    "المهام العملياتية والتنظيمية المنفذة": "تنظيم اصطفاف المركبات، تأمين مسار ومواقف الوفود الرسمية، منع إغلاق المسارات الداخلية، والرفع اللحظي بنسبة إشغال المواقف.",
                },
                {
                    "م": "6",
                    "المحور / نقطة التمركز": "المخرج الغربي للمتنزه",
                    "نوع الدورية": "رسمية علنية",
                    "الرمز الميداني": "تفريغ حركة",
                    "المهام العملياتية والتنظيمية المنفذة": "تسيير مغادرة المركبات بانسيابية مستمرة، وفصل مسار الخروج نهائياً عن مسار الدخول لمنع التعارض المروري وإشعار البوابة بالشواغر.",
                },
                {
                    "م": "7",
                    "المحور / نقطة التمركز": "نطاق المتنزه والمحاور المؤدية",
                    "نوع الدورية": "دورية سرية",
                    "الرمز الميداني": "رصد سري",
                    "المهام العملياتية والتنظيمية المنفذة": "المراقبة المرورية غير المرئية لرصد أي سلوكيات متهورة أو مخالفات مؤثرة على سلامة المتنزهين والتدخل الميداني الفوري عند اللزوم.",
                },
            ]
        )
        edited_patrols = st.data_editor(default_patrols, num_rows="dynamic", use_container_width=True)

        crowd_engineering_text = st.text_area(
            "رابعاً: هندسة إدارة الحشود وبروتوكول الإغلاق والتفويج الترددي المرن",
            value=(
                "1. الرصد اللحظي للسعة الاستيعابية: تتولى دورية الساحات الداخلية قياس معدل إشغال المواقف العلوية بصورة مستمرة، وتمرير بلاغ لاسلكي مبكر لدورية المدخل الرئيسي والمشرف الميداني فور اقتراب المواقف من طاقتها القصوى أو أثناء وصول وتحرك الوفود الرسمية.\n"
                "2. الإغلاق الاحترازي المؤقت للمدخل الرئيسي: تطبيق إغلاق تنظيمي مؤقت للمدخل الرئيسي عند اكتمال السعة الاستيعابية؛ لمنع دخول مركبات إضافية قد تؤدي إلى اختناق الساحات الداخلية أو ارتداد طوابير الانتظار على المنحدر الجبلي لطريق الصعود.\n"
                "3. الفرز والتحويل الاستباقي في المحاور السفلية: بالتزامن الفوري مع الإغلاق المؤقت، يتم توجيه دوريات الفرز في (دوار بطحان ودوار الإسكان) و(إشارة العارضة) لتهدئة الموجات القادمة وتصريفها نحو مسارات انسيابية بديلة قبل وصولها إلى سفح الجبل.\n"
                "4. إعادة الفتح التدريجي بنظام التفويج الترددي: فور إشعار دورية المخرج الغربي ودورية المواقف الداخلية بمغادرة دفعة من المركبات وتوفر شواغر فعلية، يُعاد فتح المدخل الرئيسي لتمرير أفواج متوازنة من المركبات، مما حقق توازناً هندسياً مستمراً بين معدل التدفق الداخل ومعدل التصريف الخارج."
            ),
            height=155,
        )

        kpi_narrative = st.text_area(
            "خامساً: تحليل مؤشرات القياس والأثر العملياتي والمروري المحقق",
            value=(
                "أثمر التكامل الميداني والانضباط العالي لمنسوبي قسم مرور محافظة العارضة عن تحقيق كافة المستهدفات التشغيلية للخطة بنسبة نجاح بلغت (100%)؛ "
                "حيث استقرت الكثافة المرورية طوال ساعات الذروة عند مستوى (متوسطة ومنظمة بانسيابية تامة)، ولم تُسجّل أي حادثة مرورية أو حالة احتكاك "
                "أو ارتداد مروري على مسار الصعود الجبلي (صفر حوادث / صفر اختناقات). كما أسهم الانتشار المبكر والتنسيق الفعّال مع الجهات المعنية والبلدية "
                "في تعزيز الشعور بالأمن والسلامة المرورية لدى الزوار والعائلات وإبراز الصورة الحضارية المشرقة لرجال المرور في الميدان."
            ),
            height=120,
        )

        closing_text = st.text_area(
            "الخاتمة الرسمية والرفع لسعادة مدير الإدارة",
            value=(
                "وختاماً،، يرفع قسم مرور محافظة العارضة هذا التقرير التفصيلي إلى مقام سعادتكم، توثيقاً للجهود الميدانية المبذولة في تأمين افتتاح هذا المشروع السياحي والتنموي البارز، "
                "وإبرازاً لمنهجية العمل المروري المؤسسي ضمن ملف جائزة معالي مدير الأمن العام للتميز؛ سائلين المولى عز وجل أن يديم على وطننا الغالي نعمة الأمن والأمان والازدهار "
                "في ظل قيادته الرشيدة -أيدها الله-، ومجددين العهد على مواصلة البذل والعطاء الميداني بأعلى معايير الكفاءة والانضباط وفق توجيهات معالي مدير الأمن العام ومتابعة سعادتكم الدائمة."
            ),
            height=115,
        )

    st.markdown("##### \U0001f4f8 إرفاق التوثيق الإعلامي والميداني للتقرير (اختياري  يظهر بتنسيق رسمي فاخر داخل التقرير)")
    u_col1, u_col2, u_col3 = st.columns([1, 1.3, 1.7])
    with u_col1:
        logo_file = st.file_uploader("تغيير شعار المرور (مربوط تلقائياً)", type=["png", "jpg", "jpeg"])
    with u_col2:
        emarah_photo = st.file_uploader("صورة خبر التدشين الرسمي (إمارة جازان)", type=["png", "jpg", "jpeg"])
    with u_col3:
        field_photos = st.file_uploader(
            "صور الانتشار الميداني للدوريات في المطل (حتى 4 صور)",
            type=["png", "jpg", "jpeg"],
            accept_multiple_files=True,
        )

    # تجهيز النصوص المؤمّنة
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
    html_strategic = format_paragraphs(strategic_text)
    html_kpi_narrative = format_paragraphs(kpi_narrative)
    html_closing = format_paragraphs(closing_text)

    # بناء بطاقات المراحل الثلاث
    phases_html = ""
    for line in phases_text.split("\n"):
        if not line.strip():
            continue
        if ":" in line:
            head, body = line.split(":", 1)
            phases_html += f"""
            <div class="phase-card">
                <div class="phase-head">{clean_text(head)}:</div>
                <div class="phase-body">{clean_text(body)}</div>
            </div>
            """
        else:
            phases_html += f'<div class="phase-card"><div class="phase-body">{clean_text(line)}</div></div>'

    # بناء صفوف جدول الدوريات
    rows_html = ""
    row_counter = 0
    for _, row in edited_patrols.iterrows():
        loc_val = clean_text(row.get("المحور / نقطة التمركز", ""))
        type_val = clean_text(row.get("نوع الدورية", ""))
        code_val = clean_text(row.get("الرمز الميداني", ""))
        task_val = clean_text(row.get("المهام العملياتية والتنظيمية المنفذة", ""))
        if not any([loc_val, type_val, code_val, task_val]):
            continue
        row_counter += 1
        m_val = clean_text(row.get("م", "")) or str(row_counter)
        badge_bg = "#fdf3d7" if "سرية" in type_val else "#e8f4ee"
        badge_col = "#8a6100" if "سرية" in type_val else "#073b22"
        rows_html += f"""
        <tr>
            <td style="text-align:center; font-weight:800;">{m_val}</td>
            <td style="font-weight:800; color:#073b22;">{loc_val}</td>
            <td style="text-align:center;"><span style="background:{badge_bg}; color:{badge_col}; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12.5px;">{type_val}</span></td>
            <td style="text-align:center; font-weight:700;">{code_val}</td>
            <td style="text-align:justify;">{task_val}</td>
        </tr>
        """

    # بناء خطوات التفويج وإدارة الحشود
    crowd_items_html = ""
    for line in crowd_engineering_text.split("\n"):
        if not line.strip():
            continue
        if ":" in line:
            h_part, b_part = line.split(":", 1)
            crowd_items_html += f"<li style='margin-bottom:8px;'><strong style='color:#073b22;'>{clean_text(h_part)}:</strong> {clean_text(b_part)}</li>"
        else:
            crowd_items_html += f"<li style='margin-bottom:8px;'>{clean_text(line)}</li>"

    logo_uri = image_to_data_uri(logo_file) or get_default_logo_uri()
    logo_html = (
        f'<img src="{logo_uri}" style="height:86px; object-fit:contain;" />'
        if logo_uri
        else '<div style="border:2px solid #c5a059; color:#073b22; font-weight:800; padding:10px 18px; border-radius:8px; font-size:14px;">ملف جائزة التميز<br>مرور محافظة العارضة</div>'
    )

    # بناء قسم الصور الإعلامية والميدانية إن تم إرفاقها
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
        for idx, photo in enumerate(field_photos[:4], start=1):
            p_uri = image_to_data_uri(photo)
            media_cards.append(
                f"""
                <div class="photo-card">
                    <img src="{p_uri}" style="width:100%; height:185px; object-fit:cover; border-radius:6px;" />
                    <div class="photo-cap">توثيق ميداني ({idx})  تمركز وانتشار دوريات قسم مرور محافظة العارضة بالمطل</div>
                </div>
                """
            )

    photos_section_html = ""
    if media_cards:
        cols_rule = "1fr" if len(media_cards) == 1 else "repeat(2, 1fr)"
        joined_cards = "".join(media_cards)
        photos_section_html = f"""
        <div class="section-box">
            <div class="section-title">سابعاً: ملاحق التوثيق الإعلامي والانتشار الميداني</div>
            <div style="display:grid; grid-template-columns: {cols_rule}; gap:12px; margin-top:10px;">
                {joined_cards}
            </div>
        </div>
        """

    css_and_js = """
        <meta charset="UTF-8">
        <title>التقرير الميداني التفصيلي - افتتاح مشروع تطوير مطل العارضة</title>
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
                padding: 14mm 15mm; border: 2.5px solid #073b22; border-radius: 4px;
                box-shadow: 0 8px 26px rgba(0,0,0,0.12); position: relative;
                -webkit-box-decoration-break: clone; box-decoration-break: clone;
            }
            .top-header {
                display: flex; justify-content: space-between; align-items: center;
                border-bottom: 3.5px double #c5a059; padding-bottom: 12px; margin-bottom: 14px;
            }
            .header-right, .header-left {
                font-size: 13.5px; line-height: 1.75; font-weight: 800; color: #073b22;
            }
            .header-left { text-align: left; color: #1f2937; font-weight: 700; }
            .doc-badge {
                display: inline-block; background: #fdf6e3; border: 1px solid #c5a059;
                color: #7c5810; font-size: 12px; font-weight: 800; padding: 3px 12px;
                border-radius: 20px; margin-top: 4px;
            }
            .award-banner {
                background: linear-gradient(90deg, #073b22, #125e3a, #073b22); color: #ffffff;
                text-align: center; padding: 12px 16px; border-radius: 8px; margin-bottom: 16px;
                border-bottom: 4px solid #d4af37;
            }
            .award-banner h1 { margin: 0; font-size: 18px; font-weight: 800; line-height: 1.5; }
            .award-banner p { margin: 4px 0 0 0; font-size: 13.5px; color: #f9e8b8; font-weight: 700; }

            .salutation-box {
                background: #fbfdfc; border: 1px solid #d1e0d7; border-right: 5px solid #073b22;
                border-radius: 8px; padding: 14px 18px; margin-bottom: 16px;
                page-break-inside: avoid;
            }
            .salutation-top {
                display: flex; justify-content: space-between; align-items: center;
                font-size: 16px; font-weight: 800; color: #073b22; margin-bottom: 6px;
            }
            .salam-line {
                font-size: 14.5px; font-weight: 800; color: #8c6518; margin-bottom: 8px;
            }
            .prose-p {
                font-size: 14px; font-weight: 500; line-height: 1.92; color: #111827;
                text-align: justify; margin: 0 0 8px 0;
            }
            .prose-p:last-child { margin-bottom: 0; }

            .kpi-grid {
                display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px;
                margin-bottom: 16px; page-break-inside: avoid;
            }
            .kpi-card {
                background: #f5faf7; border: 1px solid #bcd4c6; border-top: 4px solid #073b22;
                border-radius: 8px; padding: 9px 8px; text-align: center;
            }
            .kpi-label { font-size: 12px; color: #374151; font-weight: 700; }
            .kpi-val { font-size: 13.5px; color: #073b22; font-weight: 800; margin-top: 4px; }

            .section-box { margin-bottom: 16px; }
            .section-title {
                background: linear-gradient(90deg, #edf5f0, #f8fbf9);
                border-right: 5px solid #c5a059; border-bottom: 1px solid #d3e2da;
                color: #073b22; padding: 7px 12px; font-size: 15px; font-weight: 800;
                margin-bottom: 9px; border-radius: 4px;
                page-break-after: avoid; break-after: avoid;
            }

            .phase-card {
                background: #fcfdfd; border: 1px solid #d7e3dc; border-right: 4px solid #146c43;
                border-radius: 6px; padding: 9px 12px; margin-bottom: 8px;
                page-break-inside: avoid;
            }
            .phase-head { font-size: 13.8px; font-weight: 800; color: #073b22; margin-bottom: 3px; }
            .phase-body { font-size: 13.5px; font-weight: 500; line-height: 1.8; color: #111827; text-align: justify; }

            table { width: 100%; border-collapse: collapse; font-size: 13px; margin-top: 6px; }
            thead { display: table-header-group; }
            tr { page-break-inside: avoid; break-inside: avoid; }
            th {
                background: #073b22; color: #ffffff; padding: 8px 7px;
                border: 1px solid #073b22; font-weight: 800; font-size: 13px;
            }
            td {
                padding: 7px 8px; border: 1px solid #bdcfc5;
                line-height: 1.65; color: #111827; font-weight: 500;
            }
            tr:nth-child(even) { background: #f7fbf9; }

            .crowd-list {
                padding-right: 20px; margin: 6px 0; font-size: 13.8px;
                line-height: 1.88; color: #111827; font-weight: 500; text-align: justify;
            }

            .excellence-grid {
                display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin-top: 8px;
            }
            .ex-item {
                border: 1px solid #d8ccb2; background: #fffdf8; border-top: 3px solid #c5a059;
                border-radius: 7px; padding: 10px 12px; font-size: 13.2px; line-height: 1.75;
                color: #111827; font-weight: 500; text-align: justify;
                page-break-inside: avoid; break-inside: avoid;
            }
            .ex-item strong { color: #7c5810; font-size: 13.8px; display: block; margin-bottom: 4px; font-weight: 800; }

            .photo-card {
                border: 1px solid #cbd8d1; border-radius: 8px; padding: 8px;
                text-align: center; background: #fafcfb; page-break-inside: avoid;
            }
            .photo-cap { font-size: 12.5px; color: #073b22; margin-top: 6px; font-weight: 700; }

            .closing-box {
                background: #f8fbf9; border: 1px solid #c9dcd1; border-radius: 8px;
                padding: 12px 16px; margin-top: 14px; page-break-inside: avoid;
            }
            .respect-line {
                text-align: center; font-size: 14.5px; font-weight: 800;
                color: #073b22; margin-top: 10px;
            }

            .footer-sign {
                display: flex; justify-content: space-between; margin-top: 22px; padding-top: 14px;
                border-top: 2px dashed #9fb8ab; font-size: 14px;
                page-break-inside: avoid; break-inside: avoid;
            }
            .sign-box { text-align: center; width: 46%; }
            .sign-role { color: #073b22; font-weight: 800; margin-bottom: 28px; font-size: 14px; }
            .sign-name { font-weight: 800; color: #111827; font-size: 14.5px; }

            @page { size: A4 portrait; margin: 10mm 11mm; }
            @media print {
                body { background: #ffffff; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
                .toolbar { display: none !important; }
                .a4-page {
                    width: 100%; margin: 0; padding: 6mm 8mm;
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
                        setTimeout(triggerPrint, 1100);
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
            <span style="font-size:14px; color:#073b22; font-weight:800;">\U0001f4c4 المعاينة الرسمية المعتمدة (نسخة تفصيلية موسعة بمقاس A4 جاهزة للرفع والاعتماد)</span>
            <button class="print-btn" onclick="printReport()">\U0001f5a8\ufe0f طباعة / حفظ التقرير PDF الفاخر (A4)</button>
        </div>

        <div class="a4-page">
            <div class="top-header">
                <div class="header-right">
                    المملكة العربية السعودية<br>
                    وزارة الداخلية  الأمن العام<br>
                    الإدارة العامة للمرور<br>
                    إدارة مرور منطقة جازان  قسم مرور محافظة العارضة
                </div>
                <div style="text-align:center;">
                    {logo_html}<br>
                    <span class="doc-badge">وثيقة رسمية | ملف جائزة معالي مدير الأمن العام للتميز</span>
                </div>
                <div class="header-left">
                    الرقم المرجعي: {s_ref}<br>
                    التاريخ: {s_hijri}<br>
                    الموافق: {s_greg}<br>
                    نسبة إنجاز المهمة: مكتملة (100%)
                </div>
            </div>

            <div class="award-banner">
                <h1>تقرير ميداني تفصيلي شامل  {s_event}</h1>
                <p>توثيق الخطة المرورية الاستباقية وهندسة إدارة الحشود ومعايير التميز العملياتي والمؤسسي</p>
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
                    <div class="kpi-label">القوة الميدانية المشاركة</div>
                    <div class="kpi-val">{s_patrols}</div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-label">مستوى الحركة والكثافة</div>
                    <div class="kpi-val">{s_density}</div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-label">تغطية المحاور الحاكمة</div>
                    <div class="kpi-val">100% سيطرة وانضباط</div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-label">الحوادث أو الاختناقات</div>
                    <div class="kpi-val">{s_accidents}</div>
                </div>
            </div>

            <div class="section-box">
                <div class="section-title">أولاً: المنطلقات الاستراتيجية والطبيعة الجغرافية للمهمة</div>
                {html_strategic}
            </div>

            <div class="section-box">
                <div class="section-title">ثانياً: منهجية التخطيط العملياتي ومراحل التنفيذ الميداني</div>
                {phases_html}
            </div>

            <div class="section-box">
                <div class="section-title">ثالثاً: مصفوفة الانتشار الميداني وتوزيع القوة الآلية والبشرية</div>
                <p class="prose-p" style="margin-bottom:8px;">
                    اعتمدت الخطة التشغيلية على التوظيف الأمثل للقوة الآلية والبشرية بقسم مرور محافظة العارضة عبر نشر (7) دوريات مرورية متكاملة المهام، منها (6) دوريات رسمية علنية للضبط والتوجيه البصري المباشر، ودورية سرية واحدة للرصد الميداني غير المرئي، وفق التوزيع العملياتي التالي:
                </p>
                <table>
                    <thead>
                        <tr>
                            <th style="width:5%;">م</th>
                            <th style="width:22%;">المحور / نقطة التمركز</th>
                            <th style="width:14%;">نوع الدورية</th>
                            <th style="width:13%;">الرمز الميداني</th>
                            <th style="width:46%;">المهام العملياتية والتنظيمية المنفذة</th>
                        </tr>
                    </thead>
                    <tbody>
                        {rows_html}
                    </tbody>
                </table>
            </div>

            <div class="section-box">
                <div class="section-title">رابعاً: هندسة إدارة الحشود وبروتوكول الإغلاق والتفويج الترددي المرن</div>
                <p class="prose-p">
                    شكّلت منظومة التحكم الديناميكي في التدفقات المرورية الركيزة الهندسية الأبرز لمنع حدوث أي ارتداد مروري على العقبة الجبلية للمطل، حيث جرى تطبيق بروتوكول تشغيلي مرن يربط بين الطاقة الاستيعابية الفعلية للمواقف وحركة المداخل عبر أربع آليات متزامنة:
                </p>
                <ul class="crowd-list">
                    {crowd_items_html}
                </ul>
            </div>

            <div class="section-box">
                <div class="section-title">خامساً: مؤشرات القياس والأثر العملياتي والمروري المحقق (KPIs)</div>
                {html_kpi_narrative}
            </div>

            <div class="section-box">
                <div class="section-title">سادساً: المواءمة المؤسسية مع معايير جائزة معالي مدير الأمن العام للتميز</div>
                <div class="excellence-grid">
                    <div class="ex-item">
                        <strong>1. معيار التخطيط الوقائي والأمن المروري الاستباقي</strong>
                        الانتقال الفاعل من نمط المعالجة اللاحقة للازدحام إلى نمط المبادرة الاستباقية والفرز المتدرج من الدوارات والتقاطعات الرئيسية بالمحافظة قبل وصول الموجات المرورية إلى المنعطفات الجبلية الحرجة.
                    </div>
                    <div class="ex-item">
                        <strong>2. معيار الكفاءة التشغيلية وتكامل الموارد الميدانية</strong>
                        الاستثمار الأمثل للقوة المتاحة عبر المزج الذكي بين الردع العلني (6 دوريات رسمية) والرصد السلوكي غير المباشر (دورية سرية)، وتغطية رحلة الزائر كاملةً (قدوم، صعود، دخول، اصطفاف، مغادرة).
                    </div>
                    <div class="ex-item">
                        <strong>3. معيار جودة الحياة وأنسنة المشهد السياحي</strong>
                        مواكبة تدشين مشروعات تطوير المطلات الجبلية بمنطقة جازان بحضور مروري حضاري يجمع بين الحزم النظامي وحسن التوجيه والإرشاد للعائلات والزوار والوفود الرسمية بنسبة رضا وأمان تام.
                    </div>
                    <div class="ex-item">
                        <strong>4. معيار الحوكمة الرقمية وتوثيق الأداء المؤسسي</strong>
                        قياس المؤشرات الميدانية وتوثيق مخرجات المهمة رقمياً عبر منصة تميز بقسم مرور محافظة العارضة، لترسيخ منهجية العمل الأمني الموثق والمبني على البيانات الدقيقة ومؤشرات القياس.
                    </div>
                </div>
            </div>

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
        label="\U0001f4e5 تحميل التقرير التفصيلي الشامل كملف مستقل للطباعة الفورية (HTML A4)",
        data=report_html.encode("utf-8"),
        file_name="Tamayouz_Matl_Detailed_Executive_Report.html",
        mime="text/html",
        use_container_width=True,
    )

    components.html(report_html, height=1650, scrolling=True)


render_matl_award_report()