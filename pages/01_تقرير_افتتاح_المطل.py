import base64
import html
from pathlib import Path
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

try:
    st.set_page_config(
        page_title="منصة تميز - تقرير افتتاح متنزه مطل الأمير محمد بن ناصر",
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
    try:
        st.sidebar.markdown("### \U0001f9ed التنقل في منصة تميز")
        st.sidebar.page_link("app.py", label="\U0001f3e0 العودة للصفحة الرئيسية")
        st.sidebar.page_link("pages/01_تقرير_افتتاح_المطل.py", label="\U0001f3c6 تقرير افتتاح متنزه المطل")
    except Exception:
        pass

    st.markdown(
        """
        <style>
            .block-container { direction: rtl; text-align: right; }
            div[data-testid="stExpander"] details summary p { font-weight: 700; font-size: 16px; }
            label, .stTextInput input, .stTextArea textarea { direction: rtl; text-align: right; }
            div[data-testid="stDataFrame"] { direction: ltr; }
        </style>
        <div style="background: linear-gradient(135deg, #0b4f32, #146c43); padding: 18px 24px; border-radius: 12px; color: white; direction: rtl; text-align: right; margin-bottom: 20px; border-bottom: 4px solid #c5a059;">
            <h3 style="margin:0; font-family: 'Tajawal', sans-serif;">\U0001f3c6 منصة تميز  مولّد التقارير التفصيلية لجائزة معالي مدير الأمن العام</h3>
            <p style="margin:5px 0 0 0; opacity: 0.9; font-size: 14px;">توثيق الخطة والتغطية المرورية لافتتاح متنزه مطل الأمير محمد بن ناصر بمحافظة العارضة</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("\u2699\ufe0f تعديل بيانات التقرير والمؤشرات الميدانية (محمّلة مسبقاً وجاهزة)", expanded=True):
        col1, col2, col3 = st.columns(3)
        with col1:
            hijri_date = st.text_input("التاريخ الهجري", value="الخميس 1448/06/24هـ")
            greg_date = st.text_input("التاريخ الميلادي", value="2026/12/03م")
            density_level = st.text_input("مستوى الكثافة المرورية", value="متوسطة ومنظمة بانسيابية تامة")
        with col2:
            event_title = st.text_input(
                "عنوان المناسبة / المهمة",
                value="الافتتاح الرسمي لمتنزه مطل الأمير محمد بن ناصر بمحافظة العارضة",
            )
            total_patrols = st.text_input("إجمالي الدوريات المشاركة", value="7 دوريات (6 رسمية علنية + 1 سرية)")
            accidents_count = st.text_input("الحوادث أو الاختناقات المسجلة", value="صفر (0)")
        with col3:
            recipient_title = st.text_input(
                "الجهة المرفوع لها التقرير",
                value="سعادة مدير إدارة مرور منطقة جازان / ملف جائزة معالي مدير الأمن العام للتميز",
            )
            prepared_by = st.text_input("إعداد وتوثيق", value="رقيب / فهد بن أحمد مجرشي")
            approved_by = st.text_input("اعتماد مدير القسم", value="رئيس رقباء / سلمان بن علي دوشي")

        st.markdown("##### \U0001f693 مصفوفة توزيع الدوريات الميدانية (قابلة للتعديل المباشر)")
        default_patrols = pd.DataFrame(
            [
                {
                    "م": "1",
                    "المحور / نقطة التمركز": "دوار بطحان ودوار الإسكان",
                    "نوع الدورية": "رسمية علنية",
                    "الرمز الميداني": "م ر",
                    "المهام العملياتية المنفذة": "فرز مبكر للحركة القادمة، توجيه الزوار، وتنفيذ التحويل الاستباقي عند الذروة.",
                },
                {
                    "م": "2",
                    "المحور / نقطة التمركز": "إشارة العارضة",
                    "نوع الدورية": "رسمية علنية",
                    "الرمز الميداني": "عدل ر",
                    "المهام العملياتية المنفذة": "تنظيم التدفق المروري بالتقاطع المحوري ومنع تكدس المركبات المتجهة للمطل.",
                },
                {
                    "م": "3",
                    "المحور / نقطة التمركز": "مسار الصعود للمطل",
                    "نوع الدورية": "رسمية علنية",
                    "الرمز الميداني": "مساندة صعود",
                    "المهام العملياتية المنفذة": "تأمين سلامة المركبات في المنعطفات الجبلية ومنع التجاوز أو الوقوف العشوائي.",
                },
                {
                    "م": "4",
                    "المحور / نقطة التمركز": "المدخل الرئيسي للمتنزه",
                    "نوع الدورية": "رسمية علنية",
                    "الرمز الميداني": "بوابة تحكم",
                    "المهام العملياتية المنفذة": "إدارة الدخول وتطبيق الإغلاق المؤقت وإعادة الفتح التدريجي بنظام التفويج.",
                },
                {
                    "م": "5",
                    "المحور / نقطة التمركز": "الساحات والمواقف الداخلية",
                    "نوع الدورية": "رسمية علنية",
                    "الرمز الميداني": "تنظيم داخلي",
                    "المهام العملياتية المنفذة": "تنظيم الاصطفاف، تأمين مسار ومواقف الوفود الرسمية، ورصد الإشغال لحظياً.",
                },
                {
                    "م": "6",
                    "المحور / نقطة التمركز": "المخرج الغربي للمتنزه",
                    "نوع الدورية": "رسمية علنية",
                    "الرمز الميداني": "تفريغ حركة",
                    "المهام العملياتية المنفذة": "تسهيل مغادرة المركبات بانسيابية وفصل مسار الخروج عن مسار الدخول.",
                },
                {
                    "م": "7",
                    "المحور / نقطة التمركز": "نطاق المتنزه والمحاور المؤدية",
                    "نوع الدورية": "دورية سرية",
                    "الرمز الميداني": "رصد سري",
                    "المهام العملياتية المنفذة": "متابعة السلوكيات المرورية ورصد المخالفات المؤثرة على السلامة بصورة غير مرئية.",
                },
            ]
        )
        edited_patrols = st.data_editor(default_patrols, num_rows="dynamic", use_container_width=True)

        summary_text = st.text_area(
            "الملخص التنفيذي للمهمة",
            value=(
                "نفّذ قسم مرور محافظة العارضة خطة مرورية وتنظيمية متكاملة لتأمين حفل الافتتاح الرسمي "
                "لمتنزه مطل الأمير محمد بن ناصر، مراعياً الطبيعة الجبلية لمسار الصعود والطاقة الاستيعابية "
                "للمواقف، عبر الانتشار الاستباقي وتطبيق نظام التفويج الترددي بالربط اللاسلكي المباشر، "
                "مما حقق انسيابية تامة واستقراراً للحركة دون تسجيل أي حوادث أو اختناقات مرورية."
            ),
            height=90,
        )

        closure_mechanism = st.text_area(
            "آلية الإغلاق الاحترازي والتفويج المروري",
            value=(
                "1. الإغلاق المؤقت للمدخل الرئيسي فور اكتمال الطاقة الاستيعابية للمواقف أو أثناء مرور الوفود الرسمية لمنع الارتداد المروري على مسار الصعود.\n"
                "2. توجيه وتحويل الحركة استباقياً عبر دوريات الفرز في دوار بطحان ودوار الإسكان وإشارة العارضة.\n"
                "3. إعادة فتح المدخل الرئيسي تدريجياً بنظام التفويج عبر التنسيق اللاسلكي المباشر مع دورية المواقف الداخلية والمخرج الغربي فور توفر شواغر."
            ),
            height=100,
        )

        st.markdown("##### \U0001f4f8 المرفقات البصرية (شعار المرور مربوط تلقائياً من المشروع)")
        u_col1, u_col2 = st.columns([1, 2])
        with u_col1:
            logo_file = st.file_uploader("تغيير الشعار (اختياري)", type=["png", "jpg", "jpeg"])
        with u_col2:
            field_photos = st.file_uploader(
                "إرفاق صور التوثيق الميداني للدوريات في المطل (حتى 4 صور)",
                type=["png", "jpg", "jpeg"],
                accept_multiple_files=True,
            )

    s_hijri = clean_text(hijri_date)
    s_greg = clean_text(greg_date)
    s_density = clean_text(density_level)
    s_event = clean_text(event_title)
    s_patrols = clean_text(total_patrols)
    s_accidents = clean_text(accidents_count)
    s_recipient = clean_text(recipient_title)
    s_prepared = clean_text(prepared_by)
    s_approved = clean_text(approved_by)
    s_summary = clean_text(summary_text).replace("\n", "<br>")

    rows_html = ""
    row_counter = 0
    for _, row in edited_patrols.iterrows():
        loc_val = clean_text(row.get("المحور / نقطة التمركز", ""))
        type_val = clean_text(row.get("نوع الدورية", ""))
        code_val = clean_text(row.get("الرمز الميداني", ""))
        task_val = clean_text(row.get("المهام العملياتية المنفذة", ""))
        if not any([loc_val, type_val, code_val, task_val]):
            continue
        row_counter += 1
        m_val = clean_text(row.get("م", "")) or str(row_counter)
        rows_html += f"""
        <tr>
            <td style="text-align:center; font-weight:bold;">{m_val}</td>
            <td style="font-weight:bold; color:#0b4f32;">{loc_val}</td>
            <td style="text-align:center;">{type_val}</td>
            <td style="text-align:center;">{code_val}</td>
            <td>{task_val}</td>
        </tr>
        """

    logo_uri = image_to_data_uri(logo_file) or get_default_logo_uri()
    logo_html = (
        f'<img src="{logo_uri}" style="height:78px; object-fit:contain;" />'
        if logo_uri
        else '<div style="border:2px solid #c5a059; color:#0b4f32; font-weight:800; padding:8px 16px; border-radius:8px; font-size:13px;">ملف جائزة التميز<br>مرور محافظة العارضة</div>'
    )

    photos_html = ""
    if field_photos:
        cards = ""
        for idx, photo in enumerate(field_photos[:4], start=1):
            p_uri = image_to_data_uri(photo)
            cards += f"""
            <div style="border:1px solid #d5ddd8; border-radius:8px; padding:6px; text-align:center; background:#fafcfb;">
                <img src="{p_uri}" style="width:100%; height:145px; object-fit:cover; border-radius:5px;" />
                <div style="font-size:11px; color:#444; margin-top:4px; font-weight:600;">توثيق ميداني ({idx})  انتشار دوريات مرور العارضة</div>
            </div>
            """
        photos_html = f"""
        <div class="section-box" style="page-break-inside: avoid;">
            <div class="section-title">رابعاً: التوثيق البصري للانتشار الميداني</div>
            <div style="display:grid; grid-template-columns: repeat(2, 1fr); gap:10px; margin-top:8px;">
                {cards}
            </div>
        </div>
        """

    excellence_order = "خامساً" if field_photos else "رابعاً"

    closure_lines = "".join(
        f"<li style='margin-bottom:5px;'>{clean_text(line)}</li>"
        for line in closure_mechanism.split("\n")
        if line.strip()
    )

    css_and_js = """
        <meta charset="UTF-8">
        <title>تقرير افتتاح متنزه مطل الأمير محمد بن ناصر</title>
        <link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">
        <style>
            * { box-sizing: border-box; font-family: 'Tajawal', sans-serif; }
            body { margin: 0; padding: 12px; background: #eef2f0; direction: rtl; color: #1e2923; }
            .toolbar {
                max-width: 210mm; margin: 0 auto 12px auto; text-align: left;
                display: flex; justify-content: space-between; align-items: center;
            }
            .print-btn {
                background: linear-gradient(135deg, #0b4f32, #157347); color: #fff;
                border: 2px solid #c5a059; padding: 10px 22px; border-radius: 8px;
                font-size: 15px; font-weight: 700; cursor: pointer; box-shadow: 0 3px 8px rgba(0,0,0,0.15);
            }
            .print-btn:hover { opacity: 0.92; }
            .a4-page {
                width: 210mm; min-height: 297mm; margin: 0 auto; background: #ffffff;
                padding: 12mm 14mm; border: 2px solid #0b4f32; border-radius: 4px;
                box-shadow: 0 6px 20px rgba(0,0,0,0.10); position: relative;
                -webkit-box-decoration-break: clone; box-decoration-break: clone;
            }
            .top-header {
                display: flex; justify-content: space-between; align-items: center;
                border-bottom: 3px double #c5a059; padding-bottom: 10px; margin-bottom: 12px;
            }
            .header-right, .header-left { font-size: 12.5px; line-height: 1.65; font-weight: 700; color: #0b4f32; }
            .header-left { text-align: left; color: #2c3e35; }
            .award-banner {
                background: linear-gradient(90deg, #0b4f32, #136a43, #0b4f32); color: #ffffff;
                text-align: center; padding: 9px 14px; border-radius: 6px; margin-bottom: 12px;
                border-bottom: 3px solid #c5a059;
            }
            .award-banner h1 { margin: 0; font-size: 16.5px; font-weight: 800; }
            .award-banner p { margin: 3px 0 0 0; font-size: 12px; color: #f5e6c8; }
            .kpi-grid {
                display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-bottom: 12px;
            }
            .kpi-card {
                background: #f6faf8; border: 1px solid #c5d8ce; border-top: 3px solid #0b4f32;
                border-radius: 6px; padding: 7px 8px; text-align: center;
            }
            .kpi-label { font-size: 11px; color: #556b60; font-weight: 600; }
            .kpi-val { font-size: 13px; color: #0b4f32; font-weight: 800; margin-top: 3px; }
            .section-box { margin-bottom: 11px; page-break-inside: avoid; }
            .section-title {
                background: #f0f5f2; border-right: 4px solid #c5a059; color: #0b4f32;
                padding: 5px 10px; font-size: 13.5px; font-weight: 800; margin-bottom: 6px;
            }
            .section-text { font-size: 12.3px; line-height: 1.7; text-align: justify; margin: 0; }
            table { width: 100%; border-collapse: collapse; font-size: 11.5px; margin-top: 4px; }
            tr { page-break-inside: avoid; }
            th { background: #0b4f32; color: #ffffff; padding: 6px; border: 1px solid #0b4f32; }
            td { padding: 5px 7px; border: 1px solid #cbd8d1; line-height: 1.45; }
            tr:nth-child(even) { background: #f9fbfa; }
            .excellence-grid {
                display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 5px;
            }
            .ex-item {
                border: 1px solid #dcd3be; background: #fffdf9; border-radius: 6px; padding: 7px;
                font-size: 11.3px; line-height: 1.5;
            }
            .ex-item strong { color: #8c6928; display: block; margin-bottom: 2px; }
            .footer-sign {
                display: flex; justify-content: space-between; margin-top: 18px; padding-top: 10px;
                border-top: 1.5px dashed #b8c9c0; font-size: 12.5px; page-break-inside: avoid;
            }
            .sign-box { text-align: center; width: 44%; }
            .sign-role { color: #0b4f32; font-weight: 800; margin-bottom: 22px; }
            .sign-name { font-weight: 700; color: #1e2923; }

            @page { size: A4 portrait; margin: 8mm; }
            @media print {
                body { background: #ffffff; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
                .toolbar { display: none !important; }
                .a4-page { width: 100%; min-height: auto; box-shadow: none; margin: 0; padding: 8mm 10mm; }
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
                                setTimeout(triggerPrint, 250);
                            });
                        }
                        setTimeout(triggerPrint, 1000);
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
            <span style="font-size:13px; color:#0b4f32; font-weight:700;">معاينة التقرير الرسمي المعتمد (مقاس A4)</span>
            <button class="print-btn" onclick="printReport()">\U0001f5a8\ufe0f طباعة / حفظ PDF الفاخر (A4)</button>
        </div>

        <div class="a4-page">
            <div class="top-header">
                <div class="header-right">
                    المملكة العربية السعودية<br>
                    وزارة الداخلية  الأمن العام<br>
                    إدارة مرور منطقة جازان<br>
                    قسم مرور محافظة العارضة
                </div>
                <div style="text-align:center;">{logo_html}</div>
                <div class="header-left">
                    التاريخ: {s_hijri}<br>
                    الموافق: {s_greg}<br>
                    التصنيف: ملف جائزة التميز<br>
                    حالة المهمة: مكتملة بنجاح (100%)
                </div>
            </div>

            <div class="award-banner">
                <h1>تقرير تفصيلي  {s_event}</h1>
                <p>مرفوع إلى: {s_recipient}</p>
            </div>

            <div class="kpi-grid">
                <div class="kpi-card">
                    <div class="kpi-label">القوة الميدانية المشاركة</div>
                    <div class="kpi-val">{s_patrols}</div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-label">الكثافة المرورية</div>
                    <div class="kpi-val">{s_density}</div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-label">تغطية المحاور الحرجة</div>
                    <div class="kpi-val">100% انضباط ميداني</div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-label">الحوادث والاختناقات</div>
                    <div class="kpi-val">{s_accidents}</div>
                </div>
            </div>

            <div class="section-box">
                <div class="section-title">أولاً: الملخص التنفيذي والأثر المروري</div>
                <p class="section-text">{s_summary}</p>
            </div>

            <div class="section-box" style="page-break-inside: auto;">
                <div class="section-title">ثانياً: مصفوفة الانتشار الميداني وتوزيع الدوريات</div>
                <table>
                    <thead>
                        <tr>
                            <th style="width:6%;">م</th>
                            <th style="width:23%;">المحور / نقطة التمركز</th>
                            <th style="width:14%;">نوع الدورية</th>
                            <th style="width:13%;">الرمز الميداني</th>
                            <th style="width:44%;">المهام العملياتية المنفذة</th>
                        </tr>
                    </thead>
                    <tbody>
                        {rows_html}
                    </tbody>
                </table>
            </div>

            <div class="section-box">
                <div class="section-title">ثالثاً: هندسة إدارة الحشود وآلية الإغلاق والتفويج المرن</div>
                <ul class="section-text" style="padding-right:18px; margin:4px 0;">
                    {closure_lines}
                </ul>
            </div>

            {photos_html}

            <div class="section-box">
                <div class="section-title">{excellence_order}: المواءمة مع معايير جائزة معالي مدير الأمن العام للتميز</div>
                <div class="excellence-grid">
                    <div class="ex-item">
                        <strong>1. التخطيط الوقائي الاستباقي</strong>
                        حماية مسار الصعود الجبلي من الارتداد المروري عبر الفرز المبكر في دوار بطحان ودوار الإسكان وإشارة العارضة.
                    </div>
                    <div class="ex-item">
                        <strong>2. التكامل العملياتي الميداني</strong>
                        مزج الضبط العلني (6 دوريات رسمية) بالرصد غير المباشر (دورية سرية) مع ربط لاسلكي لحظي بين الدخول والمواقف والمخرج.
                    </div>
                    <div class="ex-item">
                        <strong>3. الحوكمة والتوثيق الرقمي</strong>
                        قياس المؤشرات وتوثيق النتائج رقمياً عبر منصة تميز بقسم مرور العارضة بتحقيق (0) حوادث و(100%) كفاءة تشغيلية.
                    </div>
                </div>
            </div>

            <div class="footer-sign">
                <div class="sign-box">
                    <div class="sign-role">إعداد وتوثيق التقرير</div>
                    <div class="sign-name">{s_prepared}</div>
                </div>
                <div class="sign-box">
                    <div class="sign-role">يعتمد ،، مدير قسم مرور محافظة العارضة</div>
                    <div class="sign-name">{s_approved}</div>
                </div>
            </div>
        </div>
    </body>
    </html>
    """

    st.download_button(
        label="\U0001f4e5 تحميل ملف التقرير المستقل للطباعة الفورية (HTML A4)",
        data=report_html.encode("utf-8"),
        file_name="Tamayouz_Matl_Opening_Report.html",
        mime="text/html",
        use_container_width=True,
    )

    components.html(report_html, height=1180, scrolling=True)


render_matl_award_report()