
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title='University Dashboard', layout='wide')

@st.cache_data
def load_data():
    return pd.read_csv('university_student_data.csv')

df = load_data()

st.title('University Student Dashboard - Activity 1')

# Filters
years = sorted(df['Year'].unique())
terms = df['Term'].unique().tolist()
depts = ['Enrolled', 'Engineering Enrolled', 'Business Enrolled', 'Arts Enrolled', 'Science Enrolled']

selected_year = st.sidebar.selectbox('Año', ['All'] + years)
selected_term = st.sidebar.selectbox('Termino', ['All'] + list(terms))
selected_dept = st.sidebar.selectbox('Departamento', ['All'] + depts)

filtered = df.copy()
if selected_year != 'All':
    filtered = filtered[filtered['Year']==selected_year]
if selected_term != 'All':
    filtered = filtered[filtered['Term']==selected_term]
if selected_dept != 'All':
    # no further filtering, used for KPI/plot selection
    pass

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric('Applications', int(filtered['Applications'].sum()))
col2.metric('Admitted', int(filtered['Admitted'].sum()))
col3.metric('Enrolled', int(filtered['Enrolled'].sum()))

# Retention trend
st.subheader('Retention Rate over Years')
ret_by_year = filtered.groupby('Year')['Retention Rate (%)'].mean().reset_index()
fig, ax = plt.subplots(figsize=(8,3))
ax.plot(ret_by_year['Year'], ret_by_year['Retention Rate (%)'], marker='o')
ax.set_xlabel('Year'); ax.set_ylabel('Retention Rate (%)')
st.pyplot(fig)

# Satisfaction by year
st.subheader('Student Satisfaction by Year')
sat_by_year = filtered.groupby('Year')['Student Satisfaction (%)'].mean().reset_index()
fig2, ax2 = plt.subplots(figsize=(8,3))
ax2.plot(sat_by_year['Year'], sat_by_year['Student Satisfaction (%)'], marker='o')
ax2.set_xlabel('Year'); ax2.set_ylabel('Student Satisfaction (%)')
st.pyplot(fig2)

# Enrolled by department (bar)
st.subheader('Enrolled by Department (sum)')
dept_cols = ['Enrolled', 'Engineering Enrolled', 'Business Enrolled', 'Arts Enrolled', 'Science Enrolled']
dept_sum = filtered[dept_cols].sum().sort_values(ascending=False)
fig3, ax3 = plt.subplots(figsize=(6,3))
ax3.bar(dept_sum.index, dept_sum.values)
ax3.set_ylabel('Enrolled')
st.pyplot(fig3)

st.markdown('---')
st.write('Data source: university_student_data.csv')
