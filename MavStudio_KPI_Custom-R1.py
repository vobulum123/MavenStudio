import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

# ---- Custom KPI Explorer UI ----
st.title("MavenStudio-R1: Custom KPI Explorer")
st.info("Upload a CSV log or specify a folder to scan for CSVs. After loading, pick ANY parameter column(s) to plot against time or index.")

uploaded_file = st.file_uploader("Upload a CSV log", type="csv")
df_custom = None

if uploaded_file is not None:
    df_custom = pd.read_csv(uploaded_file)
    st.success("CSV loaded successfully.")
    # Robust column detection for Node, Cell, Start/End Time
    node_col = next((col for col in df_custom.columns if "node" in col.lower()), None)
    cell_col = next((col for col in df_custom.columns if "cell" in col.lower()), None)
    start_col = next((col for col in df_custom.columns if "start" in col.lower() and "time" in col.lower()), None)
    end_col = next((col for col in df_custom.columns if "end" in col.lower() and "time" in col.lower()), None)

    # Node Selection
    selected_node = None
    if node_col:
        nodes = df_custom[node_col].dropna().unique().tolist()
        selected_node = st.selectbox("Select Node", nodes)

    # Cell Selection
    selected_cell = None
    if cell_col:
        cells = df_custom[cell_col].dropna().unique().tolist()
        selected_cell = st.selectbox("Select Cell", cells)

    # Date and Time Filters
    if start_col and end_col:
        df_custom[start_col] = pd.to_datetime(df_custom[start_col], errors='coerce')
        df_custom[end_col] = pd.to_datetime(df_custom[end_col], errors='coerce')
        min_date = df_custom[start_col].min()
        max_date = df_custom[end_col].max()
        start_date = st.date_input("Start Date", value=min_date.date(), min_value=min_date.date(), max_value=max_date.date())
        end_date = st.date_input("End Date", value=max_date.date(), min_value=min_date.date(), max_value=max_date.date())
        start_time = st.time_input("Start Time", value=datetime(min_date.year, min_date.month, min_date.day, 0, 0).time())
        end_time = st.time_input("End Time", value=datetime(max_date.year, max_date.month, max_date.day, 23, 59).time())
        start_datetime = datetime.combine(start_date, start_time)
        end_datetime = datetime.combine(end_date, end_time)
        df_custom = df_custom[(df_custom[start_col] >= start_datetime) & (df_custom[end_col] <= end_datetime)]

    # Filter for Node and Cell
    if selected_node:
        df_custom = df_custom[df_custom[node_col] == selected_node]
    if selected_cell:
        df_custom = df_custom[df_custom[cell_col] == selected_cell]

    # Parameter Selection
    exclude_cols = [node_col, cell_col, start_col, end_col]
    available_params = [col for col in df_custom.columns if col not in exclude_cols]
    selected_params = st.multiselect("Select Parameters to trend", available_params)

    # Multi-parameter trend plot
    if selected_params:
        fig = go.Figure()
        x_data = df_custom[start_col] if start_col else df_custom.index
        for param in selected_params:
            color = None
            if "Attempt" in param:
                color = "blue"
            elif "Fail" in param:
                color = "red"
            elif "Success" in param:
                color = "green"
            fig.add_trace(go.Scatter(
                x=x_data,
                y=df_custom[param],
                mode="lines+markers",
                name=param,
                line=dict(color=color) if color else {}
            ))
        fig.update_layout(
            title="Trend for selected parameters",
            xaxis_title=start_col if start_col else "Index",
            yaxis_title="Value"
        )
        st.plotly_chart(fig)
        st.dataframe(df_custom[selected_params].tail(20) if not start_col else df_custom[[start_col] + selected_params].tail(20))
else:
    st.warning("Upload a CSV log to begin.")
