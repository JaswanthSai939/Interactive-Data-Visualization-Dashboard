import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Data Visualization Dashboard",
    layout="wide"
)

# ---------------- TITLE ---------------- #

st.title("Data Visualization Dashboard")

st.write(
    "This application helps users visualize and analyze data using interactive graphs."
)

# ---------------- LOAD DATASET ---------------- #

try:

    # Load Dataset
    df = pd.read_csv(
        "Sample-Superstore.csv",
        encoding="latin1"
    )

    st.success("Dataset Loaded Successfully")

    # ---------------- DATASET PREVIEW ---------------- #

    st.subheader("Dataset Preview")

    st.dataframe(df.head())

    # ---------------- BASIC INFORMATION ---------------- #

    st.subheader("Dataset Information")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Rows", df.shape[0])

    with col2:
        st.metric("Columns", df.shape[1])

    # ---------------- USEFUL COLUMNS ---------------- #

    numeric_columns = [
        "Sales",
        "Profit",
        "Quantity",
        "Discount"
    ]

    category_columns = [
        "Category",
        "Sub-Category",
        "Region",
        "Segment",
        "Ship Mode",
        "State"
    ]

    # ---------------- SIDEBAR ---------------- #

    st.sidebar.header("Graph Settings")

    graph = st.sidebar.selectbox(
        "Select Graph",
        [
            "Bar Chart",
            "Line Chart",
            "Pie Chart",
            "Scatter Plot",
            "Histogram",
            "Box Plot",
            "Heatmap"
        ]
    )

    x_column = st.sidebar.selectbox(
        "Select Category",
        category_columns
    )

    y_column = st.sidebar.selectbox(
        "Select Numeric Value",
        numeric_columns
    )

    # ---------------- BAR CHART ---------------- #

    if graph == "Bar Chart":

        st.subheader("Bar Chart")

        st.write(
            f"This graph compares {y_column} across different {x_column} categories."
        )

        fig = px.bar(
            df,
            x=x_column,
            y=y_column,
            color=x_column
        )

        st.plotly_chart(fig, width='stretch')

    # ---------------- LINE CHART ---------------- #

    elif graph == "Line Chart":

        st.subheader("Line Chart")

        st.write(
            f"This graph shows trends of {y_column}."
        )

        fig = px.line(
            df,
            x=x_column,
            y=y_column,
            markers=True
        )

        st.plotly_chart(fig, width='stretch')

    # ---------------- PIE CHART ---------------- #

    elif graph == "Pie Chart":

        st.subheader("Pie Chart")

        st.write(
            f"This chart shows percentage contribution of {x_column}."
        )

        fig = px.pie(
            df,
            names=x_column,
            values=y_column
        )

        st.plotly_chart(fig, width='stretch')

    # ---------------- SCATTER PLOT ---------------- #

    elif graph == "Scatter Plot":

        st.subheader("Scatter Plot")

        st.write(
            "This graph shows the relationship between two variables."
        )

        fig = px.scatter(
            df,
            x="Sales",
            y="Profit",
            color=x_column,
            size="Quantity"
        )

        st.plotly_chart(fig, width='stretch')

    # ---------------- HISTOGRAM ---------------- #

    elif graph == "Histogram":

        st.subheader("Histogram")

        st.write(
            f"This graph shows distribution of {y_column}."
        )

        fig = px.histogram(
            df,
            x=y_column,
            color=x_column
        )

        st.plotly_chart(fig, width='stretch')

    # ---------------- BOX PLOT ---------------- #

    elif graph == "Box Plot":

        st.subheader("Box Plot")

        st.write(
            f"This graph helps identify outliers in {y_column}."
        )

        fig = px.box(
            df,
            x=x_column,
            y=y_column,
            color=x_column
        )

        st.plotly_chart(fig, width='stretch')

    # ---------------- HEATMAP ---------------- #

    elif graph == "Heatmap":

        st.subheader("Correlation Heatmap")

        st.write(
            "This heatmap shows correlation between numeric columns."
        )

        correlation = df[
            ["Sales", "Profit", "Quantity", "Discount"]
        ].corr()

        fig, ax = plt.subplots(figsize=(8, 5))

        sns.heatmap(
            correlation,
            annot=True,
            cmap="coolwarm",
            ax=ax
        )

        st.pyplot(fig)

    # ---------------- SUMMARY ---------------- #

    st.subheader("Statistical Summary")

    st.dataframe(
        df[numeric_columns].describe()
    )

except FileNotFoundError:

    st.error(
        "Dataset file not found. Please check the CSV file."
    )

except Exception as e:

    st.error(f"Error: {e}")