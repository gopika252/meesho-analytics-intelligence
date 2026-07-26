import streamlit as st
import pandas as pd
import numpy as np

# 1. Page Configuration
st.set_page_config(page_title="Meesho Analytics & AI Engine", layout="wide")

st.title("🛒 Meesho Marketplace Intelligence Engine")
st.markdown("Analyze sales trends, return risks, and generate automated executive reports.")

# 2. Load Cleaned Dataset
@st.cache_data
def load_data():
    return pd.read_csv('cleaned_meesho_sales.csv')

df = load_data()

# 3. Sidebar Filters
st.sidebar.header("Filter Options")
selected_category = st.sidebar.multiselect(
    "Select Category", 
    options=df['category'].dropna().unique(), 
    default=df['category'].dropna().unique()
)
filtered_df = df[df['category'].isin(selected_category)]

# 4. Top-Level Key Performance Indicators (KPIs)
col1, col2, col3, col4 = st.columns(4)
total_rev = filtered_df[filtered_df['order_status'] == 'Delivered']['total_order_value'].sum()
return_rate = (filtered_df['order_status'].isin(['Returned', 'Cancelled']).sum() / len(filtered_df)) * 100 if len(filtered_df) > 0 else 0
avg_rating = filtered_df['rating'].mean()

col1.metric("Delivered Revenue", f"₹{total_rev:,.2f}")
col2.metric("Total Orders", len(filtered_df))
col3.metric("Return/Cancel Rate", f"{return_rate:.1f}%")
col4.metric("Avg Rating", f"{avg_rating:.2f} ⭐" if not pd.isna(avg_rating) else "N/A")

st.markdown("---")

# 5. CREATING THE TABS HERE (Tab 1 and Tab 2)
tab1, tab2 = st.tabs(["📊 Analytics Dashboard", "📋 Automated Executive Briefing"])

# --- TAB 1: VISUAL ANALYTICS ---
with tab1:
    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("Orders by Status")
        status_counts = filtered_df['order_status'].value_counts()
        st.bar_chart(status_counts)

    with col_right:
        st.subheader("Delivered Revenue by Category")
        cat_rev = filtered_df[filtered_df['order_status'] == 'Delivered'].groupby('category')['total_order_value'].sum()
        st.bar_chart(cat_rev)

    st.subheader("High Return/Cancel Rate Categories")
    cat_returns = filtered_df.groupby('category')['order_status'].apply(
        lambda x: (x.isin(['Returned', 'Cancelled'])).mean() * 100
    ).reset_index(name='Return_Rate_%')
    st.dataframe(cat_returns.sort_values(by='Return_Rate_%', ascending=False), use_container_width=True)

# --- TAB 2: AUTOMATED EXECUTIVE BRIEFING ---
with tab2:
    st.subheader("📋 Automated Executive Briefing")
    st.markdown("Generates instant data-driven product insights directly from dataset calculations.")

    if st.button("🚀 Generate Executive Briefing"):
        if filtered_df.empty:
            st.warning("No data available for the selected filters.")
        else:
            top_cat = filtered_df['category'].mode()[0] if not filtered_df['category'].empty else 'N/A'
            high_cancel_row = cat_returns.sort_values(by='Return_Rate_%', ascending=False).iloc[0]

            st.markdown("### 📝 Executive Summary Report")
            st.write(f"1. **Demand & Revenue Performance:** Total delivered revenue stands at **₹{total_rev:,.2f}** across **{len(filtered_df)}** orders. **{top_cat}** emerged as the top-performing category by volume.")
            st.write(f"2. **Risk & Catalog Quality Analysis:** The overall return/cancellation rate is **{return_rate:.1f}%**. Category **'{high_cancel_row['category']}'** presents the highest operational risk with a **{high_cancel_row['Return_Rate_%']:.1f}%** return/cancellation rate.")
            st.write(f"3. **Product Manager Recommendation:** Conduct a quality audit for suppliers in high-return categories (**{high_cancel_row['category']}**) and improve product detail page (PDP) sizing/description accuracy to minimize return logistics costs.")
            
    