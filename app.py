import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page Design & Layout (Frontend)
st.set_page_config(page_title="Free Data Analyzer", page_icon="📈", layout="wide")
st.title("📊 Zero-Cost Universal Data Analyzer")
st.markdown("Upload any CSV or Excel file to instantly analyze it and generate charts.")

# 2. File Uploader Component
uploaded_file = st.file_uploader("Choose a file", type=['csv', 'xlsx'])

if uploaded_file is not None:
    try:
        # Backend: Processing the file
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
            
        st.success("File uploaded successfully!")
        
        # UI Tabs for clean layout
        tab1, tab2, tab3 = st.tabs(["📋 Data Preview", "📊 Analytics & Summary", "📉 Interactive Charts"])
        
        with tab1:
            st.subheader("Raw Data (First 10 Rows)")
            st.dataframe(df.head(10))
            
            st.subheader("Data Columns & Types")
            st.write(df.dtypes.astype(str))

        with tab2:
            st.subheader("Statistical Summary")
            st.write(df.describe(include='all'))
            
            st.subheader("Missing/Null Values")
            st.write(df.isnull().sum())

        with tab3:
            st.subheader("Generate Interactive Graphs")
            
            # Dropdowns to let users select columns for charts
            all_columns = df.columns.tolist()
            x_axis = st.selectbox("Select X-Axis Column:", all_columns)
            y_axis = st.selectbox("Select Y-Axis Column (Numerical):", all_columns)
            chart_type = st.selectbox("Select Chart Type:", ["Line Chart", "Bar Chart", "Scatter Plot"])
            
            if st.button("Generate Chart"):
                if chart_type == "Line Chart":
                    fig = px.line(df, x=x_axis, y=y_axis, title=f"{y_axis} vs {x_axis}")
                elif chart_type == "Bar Chart":
                    fig = px.bar(df, x=x_axis, y=y_axis, title=f"{y_axis} vs {x_axis}")
                else:
                    fig = px.scatter(df, x=x_axis, y=y_axis, title=f"{y_axis} vs {x_axis}")
                
                st.plotly_chart(fig, use_container_width=True)

    except Exception as e:
        st.error(f"Error processing file: {e}")
else:
    st.info("Please upload a CSV or Excel file to begin.")