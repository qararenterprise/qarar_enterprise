import streamlit as st
import pandas as pd
import plotly.express as px

# إعداد الصفحة
st.set_page_config(page_title="Qarar Enterprise", layout="wide")

# اختيار اللغة
lang = st.radio("Language / اللغة", ["English", "العربية"])

if lang == "العربية":
    st.title("📊 Qarar – منصة اتخاذ القرار للشركات")
    st.write("ارفع ملف البيانات، واحصل على التحليل والتوصيات")
    upload_text = "📂 ارفع ملف CSV أو Excel"
    select_col_text = "اختر العمود المالي"
    analysis_text = "📈 التحليل"
    decision_text = "🧠 القرار الذكي"
    info_text = "📌 قرار مقترح: راقب أعلى بند إنفاق وخفّضه 10–20% هذا الشهر"
else:
    st.title("📊 Qarar – Enterprise Decision Platform")
    st.write("Upload your data and get analysis + recommendations")
    upload_text = "📂 Upload CSV or Excel file"
    select_col_text = "Select financial column"
    analysis_text = "📈 Analysis"
    decision_text = "🧠 Smart Decision"
    info_text = "📌 Suggested action: monitor top expense and reduce 10–20% this month"

# رفع الملف
uploaded_file = st.file_uploader(upload_text, type=["csv", "xlsx"])

if uploaded_file:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("🔍 Preview / معاينة البيانات")
    st.dataframe(df.head())

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) == 0:
        st.error("❌ No numeric columns found / لا توجد أعمدة رقمية")
    else:
        col = st.selectbox(select_col_text, numeric_cols)

        total = df[col].sum()
        avg = df[col].mean()
        max_val = df[col].max()

        st.subheader(analysis_text)
        st.metric("💰 Total / الإجمالي", f"{total:,.2f}")
        st.metric("📊 Average / المتوسط", f"{avg:,.2f}")
        st.metric("🔴 Max / أعلى قيمة", f"{max_val:,.2f}")

        fig = px.line(df, y=col, title="📉 Trend / التغير عبر الوقت")
        st.plotly_chart(fig, use_container_width=True)

        st.subheader(decision_text)
        if avg > (total / len(df)) * 1.2:
            st.error("⚠️ High spending / الإنفاق مرتفع")
        else:
            st.success("✅ Stable / الوضع مستقر")

        st.info(info_text)