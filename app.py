import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Social Media Addiction Analytics",
    layout="wide",
    initial_sidebar_state="expanded"
)

PLOT_TEMPLATE = "plotly_dark"
COLOR_PRIMARY = "#b63c2f"
COLOR_SCALE = "Reds"

@st.cache_data
def load_data():
    return pd.read_csv("data/students_social_media_addiction.csv")

df = load_data()

st.sidebar.title("Filters")
st.sidebar.markdown("---")

age_range = st.sidebar.slider(
    "Age Range",
    int(df['Age'].min()),
    int(df['Age'].max()),
    (int(df['Age'].min()), int(df['Age'].max()))
)

genders = ['All'] + sorted(df['Gender'].unique().tolist())
selected_gender = st.sidebar.selectbox("Gender", genders)

levels = ['All'] + sorted(df['Academic_Level'].unique().tolist())
selected_level = st.sidebar.selectbox("Academic Level", levels)

countries = ['All'] + sorted(df['Country'].unique().tolist())
selected_country = st.sidebar.selectbox("Country", countries)

platforms = ['All'] + sorted(df['Most_Used_Platform'].unique().tolist())
selected_platform = st.sidebar.selectbox("Platform", platforms)

df_filtered = df[
    (df['Age'] >= age_range[0]) & 
    (df['Age'] <= age_range[1])
]

if selected_gender != 'All':
    df_filtered = df_filtered[df_filtered['Gender'] == selected_gender]
if selected_level != 'All':
    df_filtered = df_filtered[df_filtered['Academic_Level'] == selected_level]
if selected_country != 'All':
    df_filtered = df_filtered[df_filtered['Country'] == selected_country]
if selected_platform != 'All':
    df_filtered = df_filtered[df_filtered['Most_Used_Platform'] == selected_platform]

st.title("📱 Social Media Addiction Analytics")
st.caption(f"Analyzing behavioral patterns across **{len(df_filtered):,}** students.")

if df_filtered.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    avg_addiction = df_filtered['Addicted_Score'].mean()
    overall_addiction = df['Addicted_Score'].mean()
    st.metric(
        "Avg Addiction Score",
        f"{avg_addiction:.1f}/10",
        delta=f"{avg_addiction - overall_addiction:.2f}" if len(df_filtered) < len(df) else None
    )

with col2:
    avg_usage = df_filtered['Avg_Daily_Usage_Hours'].mean()
    overall_usage = df['Avg_Daily_Usage_Hours'].mean()
    st.metric(
        "Avg Daily Usage",
        f"{avg_usage:.1f} hrs",
        delta=f"{avg_usage - overall_usage:.2f} hrs" if len(df_filtered) < len(df) else None
    )

with col3:
    affected_pct = (df_filtered['Affects_Academic_Performance'] == 'Yes').mean() * 100
    st.metric(
        "Academic Impact",
        f"{affected_pct:.1f}%"
    )

with col4:
    avg_sleep = df_filtered['Sleep_Hours_Per_Night'].mean()
    st.metric(
        "Avg Sleep per Night",
        f"{avg_sleep:.1f} hrs",
        delta=f"{avg_sleep - 8.0:.1f} hrs vs recommended",
        delta_color="normal" if avg_sleep >= 7 else "inverse"
    )

with col5:
    avg_mental = df_filtered['Mental_Health_Score'].mean()
    st.metric(
        "Mental Health Score",
        f"{avg_mental:.1f}/10"
    )

st.markdown("---")

tab1, tab2, tab3, tab4 = st.tabs(["Executive Overview", "Deep Dive Patterns", "Geographic View", "Raw Data"])

with tab1:
    c1, c2 = st.columns(2)
    
    with c1:
        platform_data = df_filtered.groupby('Most_Used_Platform')['Addicted_Score'].mean().reset_index()
        fig_platform = px.bar(
            platform_data.sort_values('Addicted_Score', ascending=True),
            y='Most_Used_Platform',
            x='Addicted_Score',
            orientation='h',
            title="Avg Addiction Score by Platform",
            color='Addicted_Score',
            color_continuous_scale=COLOR_SCALE,
            template=PLOT_TEMPLATE,
            text_auto='.1f'
        )
        fig_platform.update_layout(height=350, margin=dict(l=10, r=10, t=40, b=10), coloraxis_showscale=False)
        st.plotly_chart(fig_platform, use_container_width=True)
        
    with c2:
        fig_dist = px.histogram(
            df_filtered,
            x='Addicted_Score',
            nbins=10,
            title="Addiction Score Distribution",
            labels={'Addicted_Score': 'Addiction Score'},
            color_discrete_sequence=[COLOR_PRIMARY],
            template=PLOT_TEMPLATE
        )
        fig_dist.update_layout(height=350, margin=dict(l=10, r=10, t=40, b=10), bargap=0.15)
        st.plotly_chart(fig_dist, use_container_width=True)

    c3, c4 = st.columns(2)
    
    with c3:
        fig_scatter = px.scatter(
            df_filtered,
            x='Avg_Daily_Usage_Hours',
            y='Addicted_Score',
            color='Affects_Academic_Performance',
            size='Mental_Health_Score',
            title="Usage Hours vs. Addiction Score",
            labels={
                'Avg_Daily_Usage_Hours': 'Daily Usage (hrs)',
                'Addicted_Score': 'Addiction Score',
                'Affects_Academic_Performance': 'Academic Impact'
            },
            color_discrete_map={'Yes': '#e74c3c', 'No': '#2ecc71'},
            opacity=0.7,
            template=PLOT_TEMPLATE
        )
        fig_scatter.update_layout(height=350, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig_scatter, use_container_width=True)

    with c4:
        level_data = df_filtered.groupby('Academic_Level')['Addicted_Score'].mean().reset_index()
        fig_level = px.bar(
            level_data.sort_values('Addicted_Score', ascending=False),
            x='Academic_Level',
            y='Addicted_Score',
            title="Avg Addiction Score by Academic Level",
            color='Addicted_Score',
            color_continuous_scale=COLOR_SCALE,
            template=PLOT_TEMPLATE,
            text_auto='.1f'
        )
        fig_level.update_layout(height=350, margin=dict(l=10, r=10, t=40, b=10), coloraxis_showscale=False)
        st.plotly_chart(fig_level, use_container_width=True)

with tab2:
    c1, c2 = st.columns(2)
    
    with c1:
        age_data = df_filtered.groupby('Age')['Addicted_Score'].mean().reset_index()
        fig_age = px.line(
            age_data,
            x='Age',
            y='Addicted_Score',
            title="Addiction Score Trend across Ages",
            markers=True,
            template=PLOT_TEMPLATE
        )
        fig_age.update_traces(line_color=COLOR_PRIMARY, line_width=3)
        fig_age.update_layout(height=350, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig_age, use_container_width=True)

    with c2:
        fig_gender = px.box(
            df_filtered,
            x='Gender',
            y='Addicted_Score',
            color='Gender',
            title='Addiction Score Distribution by Gender',
            template=PLOT_TEMPLATE
        )
        fig_gender.update_layout(height=350, margin=dict(l=10, r=10, t=40, b=10), showlegend=False)
        st.plotly_chart(fig_gender, use_container_width=True)

    c3, c4 = st.columns(2)
    
    with c3:
        rel_data = df_filtered.groupby('Relationship_Status')['Addicted_Score'].mean().reset_index()
        fig_rel = px.bar(
            rel_data.sort_values('Addicted_Score', ascending=False),
            x='Relationship_Status',
            y='Addicted_Score',
            title="Avg Addiction by Relationship Status",
            color='Addicted_Score',
            color_continuous_scale=COLOR_SCALE,
            template=PLOT_TEMPLATE,
            text_auto='.1f'
        )
        fig_rel.update_layout(height=350, margin=dict(l=10, r=10, t=40, b=10), coloraxis_showscale=False)
        st.plotly_chart(fig_rel, use_container_width=True)


with tab3:
    country_data = df_filtered.groupby('Country').agg({
        'Addicted_Score': 'mean',
        'Student_ID': 'count'
    }).reset_index().rename(columns={'Student_ID': 'Students_Count'})
    
    fig_map = px.choropleth(
        country_data,
        locations='Country',
        locationmode='country names',
        color='Addicted_Score',
        hover_name='Country',
        hover_data={'Addicted_Score': ':.2f', 'Students_Count': True},
        color_continuous_scale=COLOR_SCALE,
        title='Global Addiction Score Heatmap',
        template=PLOT_TEMPLATE
    )
    fig_map.update_layout(
        height=500,
        margin=dict(l=0, r=0, t=40, b=0),
        geo=dict(showframe=False, showcoastlines=True, bgcolor='rgba(0,0,0,0)')
    )
    st.plotly_chart(fig_map, use_container_width=True)
    
    st.markdown("### Top 10 High-Risk Countries")
    top_countries = country_data.nlargest(10, 'Addicted_Score')
    st.dataframe(
        top_countries.style.background_gradient(subset=['Addicted_Score'], cmap='Reds'),
        use_container_width=True,
        hide_index=True
    )

with tab4:
    st.subheader("Explore Dataset")
    st.dataframe(df_filtered, use_container_width=True)
    
    csv = df_filtered.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Filtered CSV",
        data=csv,
        file_name='social_media_addiction_filtered.csv',
        mime='text/csv',
    )