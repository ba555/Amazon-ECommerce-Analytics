import streamlit as st
import pandas as pd
import plotly.express as px

# 1. إعدادات الصفحة
st.set_page_config(page_title="Amazon Electronics Dashboard", layout="wide")
st.title("📊 لوحة تحكم وتحليل أسعار الإلكترونيات (أمازون)")
st.write("مرحباً بك في لوحة التحكم. هذا المشروع يعرض البيانات النظيفة التي تم كشطها.")

# 2. تحميل البيانات من ملف الـ CSV
@st.cache_data # لتسريع تحميل البيانات
def load_data():
    df = pd.read_csv('cleaned_amazon_laptops.csv')
    return df

df = load_data()

# 3. عمل فلاتر جانبيّة (Sidebar) ليتحكم بها المستخدم
st.sidebar.header("فلاتر البحث:")
selected_brand = st.sidebar.multiselect("اختر الماركة:", options=df['Brand'].unique(), default=df['Brand'].unique())

# تصفية البيانات بناءً على الفلتر
df_filtered = df[df['Brand'].isin(selected_brand)]

# 4. عرض إحصائيات سريعة (Metrics)
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("إجمالي المنتجات المعروضة", len(df_filtered))
with col2:
    st.metric("متوسط السعر ($)", f"{df_filtered['Cleaned_Price'].mean():.2f}")
with col3:
    st.metric("أعلى سعر ($)", f"{df_filtered['Cleaned_Price'].max():.2f}")

st.markdown("---")

# 5. رسم بياني: مقارنة متوسط الأسعار حسب الماركة
st.subheader("📈 متوسط الأسعار مقارنة بالماركة التجارية")
brand_price = df_filtered.groupby('Brand')['Cleaned_Price'].mean().reset_index()
fig_bar = px.bar(brand_price, x='Brand', y='Cleaned_Price', text_auto='.2f',
                 labels={'Cleaned_Price': 'متوسط السعر ($)', 'Brand': 'الماركة'},
                 template="plotly_dark")
st.plotly_chart(fig_bar, use_container_width=True)

# 6. عرض جدول البيانات النظيفة
st.subheader("📋 بيانات المنتجات بالتفصيل")
st.dataframe(df_filtered[['Product Name', 'Brand', 'Price']])