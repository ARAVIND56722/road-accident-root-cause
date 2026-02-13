import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# Page Title
# -------------------------------
st.title("🚦 Road Accident Root Cause Analysis Dashboard")

# -------------------------------
# Load Dataset
# -------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv(r"C:\Users\akara\OneDrive\Documents\eda_project\US_Accidents.csv")
    df = df.dropna(subset=['Severity', 'Weather_Condition'])
    df['Start_Time'] = pd.to_datetime(df['Start_Time'])
    df['Hour'] = df['Start_Time'].dt.hour
    df['Day'] = df['Start_Time'].dt.day_name()
    return df

df = load_data()

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("Filter Data")

selected_state = st.sidebar.multiselect(
    "Select State",
    options=df['State'].unique(),
    default=df['State'].unique()
)

filtered_df = df[df['State'].isin(selected_state)]

# -------------------------------
# Dataset Overview
# -------------------------------
st.subheader("Dataset Overview")
st.write(filtered_df.head())

st.write("Total Accidents:", filtered_df.shape[0])

# -------------------------------
# Severity Distribution
# -------------------------------
st.subheader("Accident Severity Distribution")

fig1, ax1 = plt.subplots()
sns.countplot(x='Severity', data=filtered_df, ax=ax1)
st.pyplot(fig1)

# -------------------------------
# Accidents by Hour
# -------------------------------
st.subheader("Accidents by Hour of Day")

fig2, ax2 = plt.subplots()
sns.histplot(filtered_df['Hour'], bins=24, ax=ax2)
ax2.set_xlabel("Hour")
st.pyplot(fig2)

# -------------------------------
# Accidents by Day
# -------------------------------
st.subheader("Accidents by Day")

order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']

fig3, ax3 = plt.subplots()
sns.countplot(x='Day', data=filtered_df, order=order, ax=ax3)
plt.xticks(rotation=45)
st.pyplot(fig3)

# -------------------------------
# Weather Condition Analysis
# -------------------------------
st.subheader("Top Weather Conditions")

top_weather = filtered_df['Weather_Condition'].value_counts().head(10)

fig4, ax4 = plt.subplots()
top_weather.plot(kind='bar', ax=ax4)
st.pyplot(fig4)

# -------------------------------
# Top Accident States
# -------------------------------
st.subheader("Top Accident States")

top_states = filtered_df['State'].value_counts().head(10)

fig5, ax5 = plt.subplots()
top_states.plot(kind='bar', ax=ax5)
st.pyplot(fig5)

# -------------------------------
# Correlation Heatmap
# -------------------------------
st.subheader("Correlation Heatmap")

numeric_df = filtered_df.select_dtypes(include='number')

fig6, ax6 = plt.subplots()
sns.heatmap(numeric_df.corr(), annot=True, ax=ax6)
st.pyplot(fig6)

# -------------------------------
# Insights Section
# -------------------------------
st.subheader("Key Insights")

st.write("Top Accident Hours:")
st.write(filtered_df['Hour'].value_counts().head())

st.write("Top Accident Days:")
st.write(filtered_df['Day'].value_counts())

st.write("Top Weather Causes:")
st.write(filtered_df['Weather_Condition'].value_counts().head())