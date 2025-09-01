import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

st.title('Explore the insights and visuals')

df = pd.read_csv('Indian_Kids_Screen_Time.csv')

#filters
st.sidebar.subheader('filter options')

Gender = st.sidebar.multiselect('Gender',
                                 options= df['Gender'].unique(),
                                 default=df['Gender'].unique())

Age = st.sidebar.multiselect('Age',
                             options = df['Age'].unique(),
                             default=df['Age'].unique())
min_Avg_Daily_Screen_Time_hr, max_Avg_Daily_Screen_Time_hr = st.sidebar.slider('Avg_Daily_Screen_Time_hr',
                         min_value=int(df['Avg_Daily_Screen_Time_hr'].min()),
                         max_value=int(df['Avg_Daily_Screen_Time_hr'].max()),
                         value=(int(df['Avg_Daily_Screen_Time_hr'].min()),int(df['Avg_Daily_Screen_Time_hr'].max())))

 #Apply filters
filtered_df = df[
     (df['Gender'].isin(Gender))& #this line checks if the gender is in the selected options
     (df['Age'].isin(Age))&
     (df['Avg_Daily_Screen_Time_hr'] >= min_Avg_Daily_Screen_Time_hr)&
     (df['Avg_Daily_Screen_Time_hr'] <= max_Avg_Daily_Screen_Time_hr)
]
st.dataframe(filtered_df)

fig = px.bar(filtered_df,x='Avg_Daily_Screen_Time_hr',y='Age',title='average screen time',labels={'Avg_Daily_Screen_Timr_hr':'Avg_scr_time','Gender':'Sex'},color='Avg_Daily_Screen_Time_hr',template='plotly_dark')
st.plotly_chart(fig)
st.markdown("Analyze Average Screen Time of Age Group of Kids")

gender_counts=df["Gender"].value_counts().reset_index()
gender_counts.columns=["Gender","Count"]
fig=px.pie(gender_counts,
           names="Gender",
           values="Count",
           title="Gender Distribution",
           hole=0.3,
           color_discrete_sequence=["#1f77b4","#ff7f0e"])
st.plotly_chart(fig)
st.markdown("Analyze Gender Distribution")

urban_rural_counts=df["Urban_or_Rural"].value_counts().reset_index()
urban_rural_counts.columns=["Location","Count"]
fig=px.pie(urban_rural_counts,
           names="Location",
           values="Count",
           title="Urban vs Rural Share",
           color_discrete_sequence=["#2ca02c","#d62728"])
st.plotly_chart(fig)
st.markdown("Analyze Urban vs Rural Share")

grouped=df.groupby(["Urban_or_Rural","Exceeded_Recommended_Limit"]).size().reset_index(name="Count")
fig=px.bar(grouped,
           x="Urban_or_Rural",
           y="Count",
           color="Exceeded_Recommended_Limit",
           title="Exceeded Screen Time Limit by Urban vs rural",
           barmode="stack",
           labels={"Urban_or_Rural":"Location","Exceeded_Recommended_Limit":"Excceded Limits"},
           color_discrete_map={True:"#d62728",False:"#2ca02c"})
st.plotly_chart(fig)
st.markdown("Analyze Exceeded Limit by Urban or Rural")

fig=px.histogram(df,x="Age",nbins=10,title="Distribution of Kids by Age",labels={"Age":"Years","Count":"Number of Kids"},color_discrete_sequence=["#1f77b4"])
st.plotly_chart(fig)
st.markdown("Analyze Distribution of Kids by Age")

grouped = df.groupby(["Age","Gender"])["Avg_Daily_Screen_Time_hr"].mean().reset_index()
fig = px.bar(
    grouped,
     x="Age",
     y="Avg_Daily_Screen_Time_hr",
     color="Gender",
     barmode="group",
     title="Average Daily Screen Time by Age and Gender",
     labels={"Avg_Daily_Screen_Time_hr":"Average Screen Time (hrs)","Age":"Age of Kids"},
     color_discrete_map={"Male":"#1f77b4","Female":"#ff7f0e"})
st.plotly_chart(fig)
st.markdown("Analyze Average Screen Time by Age and Gender")

grouped=df.groupby(["Age","Urban_or_Rural"]).size().reset_index(name="Count")
fig=px.bar(
    grouped,
    x="Age",
    y="Count",
    color="Urban_or_Rural",
    barmode="stack",
    title="Urban vs Rural Breakdown by Age",
    labels={"Age":"Age of Kids","Count":"Number of Kids","Urban_or_Rural":"Location"},
    color_discrete_map={"Urban":"#1f77b4","Rural":"#ff7f0e"}
)
st.plotly_chart(fig)
st.markdown("Analyze Urban vs Rural breakdown by Age")

bins=[5,10,13,16,19]
labels=["6-10","11-13","14-16","17-18"]
df["Age_Group"]=pd.cut(df["Age"],bins=bins,labels=labels,right=True)
fig=px.box(
    df,
    x="Age_Group",
    y="Avg_Daily_Screen_Time_hr",
    color="Age_Group",
    title="Screen Time Variation",
    labels={"Age_Group":"Age Group","Avg_Daily_Screen_Time_hr":"Daily Screen Time (hrs)"},
    color_discrete_sequence=px.colors.qualitative.Set2
)
st.plotly_chart(fig)
st.markdown("Analyze Screen Time Variation across Age Groups")

avg_trend=df.groupby("Age")["Avg_Daily_Screen_Time_hr"].mean().reset_index()
fig=px.line(
    avg_trend,
    x="Age",
    y="Avg_Daily_Screen_Time_hr",
    markers=True,
    title="Average Daily Screen Time Trend across Ages",
    labels={"Age":"Age of Kids","Avg_Daily_Screen_Time_hr":"Average Screen Time (hrs)"}
)
st.plotly_chart(fig)
st.markdown("Analyze Average Daily Screen Time Trend across Ages")

fig=px.box(
    df,
    x="Gender",
    y="Avg_Daily_Screen_Time_hr",
    color="Gender",
    title="Screen Time Spread by Gender",
    labels={"Gender":"Gender","Avg_Daily_Screen_Time_hr":"Average Screen Time (hrs)"},
    color_discrete_map={"Male":"#1f77b4","Female":"#ff7f0e"}
)
st.plotly_chart(fig)
st.markdown("Analyze Screen Time spread by Gender")

exceed_counts=df["Exceeded_Recommended_Limit"].value_counts().reset_index()
exceed_counts.columns=["Exceeded Limit","Count"]
fig=px.pie(exceed_counts,
           names="Exceeded Limit",
           values="Count",
           title="Exceeded vs Not Exceeded",
           hole=0.3,
           color_discrete_sequence=["#1f77b4","#ff7f0e"])
st.plotly_chart(fig)
st.markdown("Analyze Exceeded vs Not Exceeded")

fig=px.scatter(df,
               x="Age",
               y="Avg_Daily_Screen_Time_hr",
               color="Gender",
               title="Age vs Screen Time",
               labels={"Age":"Age of Kids","Avg_Daily_Screen_Time_hr":"Daily Screen Time (hrs)"},
               color_discrete_map={"Male":"#1f77b4","Female":"#ff7f0e"},
               opacity=0.7,
               size_max=10
)
st.plotly_chart(fig)
st.markdown("Analyze Age vs Screen Time")

devices_counts=df["Primary_Device"].value_counts().reset_index()
devices_counts.columns=["Device","Count"]
fig=px.bar(
    devices_counts,
    x="Device",
    y="Count",
    color="Device",
    title="Common Primary Devices by Kids",
    labels={"Device":"Primary Device","Count":"Number of Kids"},
    text="Count"
)
st.plotly_chart(fig)
st.markdown("Analyze Most Common Primary Devices")

device_split=df.groupby(["Primary_Device","Urban_or_Rural"]).size().reset_index(name="Count")
fig=px.bar(device_split,
           x="Primary_Device",
           y="Count",
           color="Urban_or_Rural",
           title="Device Usage Split by Urban vs Rural",
           labels={"Primary_Device":"Primary Devices","Count":"Number of Kids","Urban_or_Rural":"Area"},
           text="Count",
           barmode="stack"
)
st.plotly_chart(fig)
st.markdown("Analyze Device Usage split by Urban vs Rural")

device_gender=df.groupby(["Primary_Device","Gender"]).size().reset_index(name="Count")
fig=px.bar(device_gender,
           x="Primary_Device",
           y="Count",
           color="Gender",
           title="Device Usage Split by Gender",
           labels={"Primary_Device":"Primary_Device","Count":"Number of Kids"},
           text="Count",
           barmode="group"
)
st.plotly_chart(fig)
st.markdown("Analyze Device Usage split by Gender")

health_counts = df["Health_Impacts"].value_counts().reset_index()
health_counts.columns=["Health_Impacts","Count"]
fig=px.bar(
    health_counts,
    x="Health_Impacts",
    y="Count",
    color="Health_Impacts",
    title="Frequency of Reported Health Issues",
    labels={"Health_Impacts":"Health Issues","Count":"Number of Kids"},
    text="Count"
)
st.plotly_chart(fig)
st.markdown("Analyze Frequency of Reported Health Issues")

health_area = df.groupby(["Health_Impacts","Urban_or_Rural"]).size().reset_index(name="Count")
fig=px.bar(
    health_area,
    x="Health_Impacts",
    y="Count",
    color="Urban_or_Rural",
    title="Reported Health Issues by Urban vs Rural",
    labels={"Health_Impacts":"Health Issues","Count":"Number of Kids","Urban_or_Rural":"Area"},
    text="Count",
    barmode="stack"
)
st.plotly_chart(fig)
st.markdown("Analyze Health Issues by Urban bs Rural")

health_gender = df.groupby(["Health_Impacts","Gender"]).size().reset_index(name="Count")
fig=px.bar(
    health_gender,
    x="Health_Impacts",
    y="Count",
    color="Gender",
    title="Reported Health Issues by Gender",
    labels={"Health_Impacts":"Health_Issues","Counts":"Number of Kids"},
    text="Count",
    barmode="group"
)
st.plotly_chart(fig)
st.markdown("Analyze Health Issues by Gender")