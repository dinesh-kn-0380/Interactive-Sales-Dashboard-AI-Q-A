import streamlit as st
import pandas as pd
import plotly.express as px
from llm_query import ask_data_ai

def main():
    st.set_page_config(
        page_title="Sales Dashboard + AI",
        page_icon="📊",
        layout="wide"
    )
    
    st.title("📊 Interactive Sales Dashboard + AI Q&A")
    st.markdown("Upload your sales dataset to generate insights and ask questions via AI.")

    # Upload Data
    uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])
    
    if uploaded_file:
        try:
            df = pd.read_csv(uploaded_file)
            
            # Ensure "Date" column exists for datetime parsing
            if "Date" not in df.columns:
                st.error("The uploaded CSV must contain a 'Date' column.")
                return
                
            df["Date"] = pd.to_datetime(df["Date"])
            df["Year"] = df["Date"].dt.year
            df["Month"] = df["Date"].dt.month
            df["Quarter"] = df["Date"].dt.quarter

            # Required columns validation
            required_cols = {"Revenue", "Product"}
            if not required_cols.issubset(df.columns):
                st.error(f"The CSV is missing required columns: {required_cols - set(df.columns)}")
                return

            # Sidebar Filters
            st.sidebar.header("📊 Dashboard Filters")
            year_options = sorted(df["Year"].unique())
            quarter_options = sorted(df["Quarter"].unique())
            
            selected_years = st.sidebar.multiselect("Select Year(s)", year_options, default=year_options)
            selected_quarters = st.sidebar.multiselect("Select Quarter(s)", quarter_options, default=quarter_options)

            # Check if filters are empty
            if not selected_years or not selected_quarters:
                st.warning("Please select at least one year and one quarter.")
                return

            filtered_df = df[df["Year"].isin(selected_years) & df["Quarter"].isin(selected_quarters)]
            
            if filtered_df.empty:
                st.warning("No data matches the selected filters.")
                return

            # Charts
            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Revenue by Month")
                monthly_rev = filtered_df.groupby("Month")["Revenue"].sum().reset_index()
                fig_monthly = px.bar(
                    monthly_rev, 
                    x="Month", 
                    y="Revenue", 
                    title="Monthly Revenue Trend"
                )
                st.plotly_chart(fig_monthly, use_container_width=True)

            with col2:
                st.subheader("Top 5 Products")
                top_products = filtered_df.groupby("Product")["Revenue"].sum().nlargest(5).reset_index()
                fig_products = px.pie(
                    top_products, 
                    names="Product", 
                    values="Revenue", 
                    title="Revenue Contribution by Top Products",
                    hole=0.4
                )
                st.plotly_chart(fig_products, use_container_width=True)

            # Dynamic AI Q&A Section
            st.markdown("---")
            st.subheader("🤖 Ask AI about your data")
            st.info("Example: 'What is the highest selling product?' or 'Which month had the best performance?'")
            
            user_question = st.text_input("Type your question here:")
            
            if user_question:
                with st.spinner("Analyzing your data..."):
                    answer = ask_data_ai(filtered_df, user_question)
                st.success(answer)

        except Exception as e:
            st.error(f"An error occurred while processing the file: {e}")

if __name__ == "__main__":
    main()
