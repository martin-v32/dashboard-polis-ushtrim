import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from enum import Enum

st.set_page_config(
    page_title="Adult Income Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📊 Adult Income Analytics Dashboard")
st.markdown("---")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('data/adult.csv')
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("🎛️ Filters")
selected_sex = st.sidebar.multiselect(
    "Select Sex",
    options=df['sex'].unique(),
    default=df['sex'].unique()
)

selected_education = st.sidebar.multiselect(
    "Select Education",
    options=df['education'].unique(),
    default=df['education'].unique()
)

selected_income = st.sidebar.multiselect(
    "Select Income Level",
    options=df['income'].unique(),
    default=df['income'].unique()
)

# Apply filters
filtered_df = df[
    (df['sex'].isin(selected_sex)) &
    (df['education'].isin(selected_education)) &
    (df['income'].isin(selected_income))
]

st.sidebar.markdown("---")
st.sidebar.info(f"📋 Total Records: **{len(filtered_df)}** / {len(df)}")

# Key metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    total_people = len(filtered_df)
    st.metric("👥 Total People", f"{total_people:,}")

with col2:
    avg_age = filtered_df['age'].mean()
    st.metric("📅 Average Age", f"{avg_age:.1f}")

with col3:
    high_income_count = len(filtered_df[filtered_df['income'] == '>50K'])
    percentage = (high_income_count / total_people * 100) if total_people > 0 else 0
    st.metric("💰 High Income (>50K)", f"{high_income_count:,} ({percentage:.1f}%)")

with col4:
    avg_hours = filtered_df['hours.per.week'].mean()
    st.metric("⏰ Avg Hours/Week", f"{avg_hours:.1f}")

st.markdown("---")

# Charts
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["📈 Age Distribution", "🎓 Education", "💼 Occupation", "🏢 Workclass", "👨‍👩‍👧 Relationships"]
)

with tab1:
    col1, col2 = st.columns(2)
    
    with col1:
        # Age distribution histogram
        fig = px.histogram(
            filtered_df,
            x='age',
            nbins=30,
            color='income',
            title='Age Distribution by Income',
            labels={'age': 'Age', 'count': 'Count'},
            color_discrete_map={'<=50K': '#FF6B6B', '>50K': '#4ECDC4'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Age statistics box plot
        fig = px.box(
            filtered_df,
            x='sex',
            y='age',
            color='income',
            title='Age Distribution by Sex and Income',
            color_discrete_map={'<=50K': '#FF6B6B', '>50K': '#4ECDC4'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

with tab2:
    col1, col2 = st.columns(2)
    
    with col1:
        # Education distribution
        edu_counts = filtered_df['education'].value_counts()
        fig = px.bar(
            x=edu_counts.values,
            y=edu_counts.index,
            orientation='h',
            title='Education Level Distribution',
            labels={'x': 'Count', 'y': 'Education'},
            color=edu_counts.values,
            color_continuous_scale='Blues'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Education vs Income
        edu_income = filtered_df.groupby('education')['income'].apply(
            lambda x: (x == '>50K').sum() / len(x) * 100 if len(x) > 0 else 0
        ).sort_values(ascending=True)
        
        fig = px.bar(
            x=edu_income.values,
            y=edu_income.index,
            orientation='h',
            title='% High Income (>50K) by Education',
            labels={'x': 'Percentage (%)', 'y': 'Education'},
            color=edu_income.values,
            color_continuous_scale='Greens'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

with tab3:
    col1, col2 = st.columns(2)
    
    with col1:
        # Top 10 occupations
        occ_counts = filtered_df[filtered_df['occupation'] != '?']['occupation'].value_counts().head(10)
        fig = px.bar(
            x=occ_counts.values,
            y=occ_counts.index,
            orientation='h',
            title='Top 10 Occupations',
            labels={'x': 'Count', 'y': 'Occupation'},
            color=occ_counts.values,
            color_continuous_scale='Purples'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Occupation vs Income
        occ_income = filtered_df[filtered_df['occupation'] != '?'].groupby('occupation')['income'].apply(
            lambda x: (x == '>50K').sum() / len(x) * 100 if len(x) > 0 else 0
        ).sort_values(ascending=True).tail(10)
        
        fig = px.bar(
            x=occ_income.values,
            y=occ_income.index,
            orientation='h',
            title='Top 10 Occupations - % High Income',
            labels={'x': 'Percentage (%)', 'y': 'Occupation'},
            color=occ_income.values,
            color_continuous_scale='Oranges'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

with tab4:
    col1, col2 = st.columns(2)
    
    with col1:
        # Workclass distribution
        work_counts = filtered_df[filtered_df['workclass'] != '?']['workclass'].value_counts()
        fig = px.pie(
            values=work_counts.values,
            names=work_counts.index,
            title='Workclass Distribution',
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Workclass vs Income
        work_income = filtered_df[filtered_df['workclass'] != '?'].groupby('workclass').size()
        work_high_income = filtered_df[
            (filtered_df['workclass'] != '?') & 
            (filtered_df['income'] == '>50K')
        ]['workclass'].value_counts()
        
        comparison_data = pd.DataFrame({
            'Total': work_income,
            'High Income (>50K)': work_high_income
        }).fillna(0)
        
        fig = px.bar(
            comparison_data,
            title='Total vs High Income by Workclass',
            barmode='group',
            color_discrete_map={'Total': '#95E1D3', 'High Income (>50K)': '#F38181'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

with tab5:
    col1, col2 = st.columns(2)
    
    with col1:
        # Relationship distribution
        rel_counts = filtered_df['relationship'].value_counts()
        fig = px.pie(
            values=rel_counts.values,
            names=rel_counts.index,
            title='Relationship Status Distribution',
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Marital status vs Income
        mar_income = filtered_df.groupby('marital.status')['income'].apply(
            lambda x: (x == '>50K').sum() / len(x) * 100 if len(x) > 0 else 0
        ).sort_values(ascending=True)
        
        fig = px.bar(
            x=mar_income.values,
            y=mar_income.index,
            orientation='h',
            title='% High Income by Marital Status',
            labels={'x': 'Percentage (%)', 'y': 'Marital Status'},
            color=mar_income.values,
            color_continuous_scale='RdYlGn'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Data table
st.subheader("📋 Data Preview")
st.dataframe(filtered_df.head(20), use_container_width=True)

# Statistics
st.subheader("📊 Statistical Summary")
col1, col2, col3 = st.columns(3)

with col1:
    st.write("**Age Statistics**")
    st.write(filtered_df['age'].describe().to_frame())

with col2:
    st.write("**Hours per Week Statistics**")
    st.write(filtered_df['hours.per.week'].describe().to_frame())

with col3:
    st.write("**Capital Gain Statistics**")
    st.write(filtered_df['capital.gain'].describe().to_frame())

st.markdown("---")
st.caption("Dashboard created with Streamlit | Data: Adult Income Dataset")
