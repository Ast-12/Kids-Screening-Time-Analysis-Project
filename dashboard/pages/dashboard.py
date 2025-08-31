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

