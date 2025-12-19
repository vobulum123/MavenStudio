{\rtf1\ansi\ansicpg1252\cocoartf2867
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 # MavenStudio-R1: Custom KPI Explorer\
\
MavenStudio-R1: Custom KPI Explorer is a Streamlit-based web app for quickly exploring network KPI logs from CSV files.  \
It auto-detects common node/cell/time columns, lets you filter by date/time and topology, and plots any selected KPI columns using Plotly line charts.\
\
## Features\
\
- CSV upload for KPI or performance logs.\
- Automatic detection of common columns:\
  - Node (e.g., `Node`, `node`, `NodeB`).\
  - Cell (e.g., `Cell`, `cellId`).\
  - Start and end time columns (e.g., `Start Time`, `End Time`).\
- Interactive filters:\
  - Node selection.\
  - Cell selection.\
  - Start/end date and time range.\
- Multi-parameter trend plots:\
  - Select any numeric columns to visualize over time or by row index.\
  - Automatic color hints for columns containing `Attempt`, `Fail`, and `Success`.\
- Data inspection:\
  - View the last N rows of the filtered dataset for the selected parameters.\
\
## Requirements\
\
- Python 3.9+ (recommended)\
- Python packages:\
  - `streamlit`\
  - `pandas`\
  - `plotly`\
\
}