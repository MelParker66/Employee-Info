import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(page_title="Employee Dashboard", layout="wide", initial_sidebar_state="expanded")

# Load data
@st.cache_data
def load_data():
    df = pd.read_excel('ESD.xlsx')
    return df

df = load_data()

# Sidebar with dropdowns
st.sidebar.header("📊 Dashboard Filters")

# Dropdown for metric selection
metric_type = st.sidebar.selectbox(
    "Select Metric Type",
    ["Average Salary", "Average Bonus %", "Country Count"]
)

# Dropdown for grouping dimension
group_by = st.sidebar.selectbox(
    "Group By",
    ["Department", "Gender", "Ethnicity"]
)

# Main content area
st.title("🏢 Employee Data Dashboard")

# Calculate metrics based on selections
if metric_type == "Average Salary":
    st.header("Average Salary Analysis")
    
    # Calculate average salary by selected dimension
    avg_salary = df.groupby(group_by)['Annual Salary'].mean().reset_index()
    avg_salary.columns = [group_by, 'Average Salary']
    avg_salary = avg_salary.sort_values('Average Salary', ascending=False)
    
    # Create three columns for charts
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("📊 Bar Chart")
        fig_bar = px.bar(
            avg_salary,
            x=group_by,
            y='Average Salary',
            title=f'Average Salary by {group_by}',
            color='Average Salary',
            color_continuous_scale='Blues'
        )
        fig_bar.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig_bar, use_container_width=True)
    
    with col2:
        st.subheader("📈 Line Chart")
        fig_line = px.line(
            avg_salary,
            x=group_by,
            y='Average Salary',
            title=f'Average Salary Trend by {group_by}',
            markers=True
        )
        fig_line.update_layout(height=400)
        st.plotly_chart(fig_line, use_container_width=True)
    
    with col3:
        st.subheader("🍩 Doughnut Chart")
        fig_doughnut = go.Figure(data=[go.Pie(
            labels=avg_salary[group_by],
            values=avg_salary['Average Salary'],
            hole=0.4,
            textinfo='label+percent',
            textposition='outside'
        )])
        fig_doughnut.update_layout(
            title=f'Average Salary Distribution by {group_by}',
            height=400,
            showlegend=True
        )
        st.plotly_chart(fig_doughnut, use_container_width=True)
    
    # Display data table
    st.subheader("📋 Data Table")
    st.dataframe(avg_salary, use_container_width=True)

elif metric_type == "Average Bonus %":
    st.header("Average Bonus % Analysis")
    
    # Calculate average bonus % by selected dimension
    avg_bonus = df.groupby(group_by)['Bonus %'].mean().reset_index()
    avg_bonus.columns = [group_by, 'Average Bonus %']
    avg_bonus = avg_bonus.sort_values('Average Bonus %', ascending=False)
    
    # Create three columns for charts
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("📊 Bar Chart")
        fig_bar = px.bar(
            avg_bonus,
            x=group_by,
            y='Average Bonus %',
            title=f'Average Bonus % by {group_by}',
            color='Average Bonus %',
            color_continuous_scale='Greens'
        )
        fig_bar.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig_bar, use_container_width=True)
    
    with col2:
        st.subheader("📈 Line Chart")
        fig_line = px.line(
            avg_bonus,
            x=group_by,
            y='Average Bonus %',
            title=f'Average Bonus % Trend by {group_by}',
            markers=True
        )
        fig_line.update_layout(height=400)
        st.plotly_chart(fig_line, use_container_width=True)
    
    with col3:
        st.subheader("🍩 Doughnut Chart")
        fig_doughnut = go.Figure(data=[go.Pie(
            labels=avg_bonus[group_by],
            values=avg_bonus['Average Bonus %'],
            hole=0.4,
            textinfo='label+percent',
            textposition='outside'
        )])
        fig_doughnut.update_layout(
            title=f'Average Bonus % Distribution by {group_by}',
            height=400,
            showlegend=True
        )
        st.plotly_chart(fig_doughnut, use_container_width=True)
    
    # Display data table
    st.subheader("📋 Data Table")
    st.dataframe(avg_bonus, use_container_width=True)

elif metric_type == "Country Count":
    st.header("Country Count Analysis")
    
    # Count unique countries by selected dimension
    country_count = df.groupby(group_by)['Country'].nunique().reset_index()
    country_count.columns = [group_by, 'Number of Countries']
    country_count = country_count.sort_values('Number of Countries', ascending=False)
    
    # Also show total unique countries
    total_countries = df['Country'].nunique()
    st.metric("Total Unique Countries", total_countries)
    
    # Create three columns for charts
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("📊 Bar Chart")
        fig_bar = px.bar(
            country_count,
            x=group_by,
            y='Number of Countries',
            title=f'Number of Countries by {group_by}',
            color='Number of Countries',
            color_continuous_scale='Purples'
        )
        fig_bar.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig_bar, use_container_width=True)
    
    with col2:
        st.subheader("📈 Line Chart")
        fig_line = px.line(
            country_count,
            x=group_by,
            y='Number of Countries',
            title=f'Country Count Trend by {group_by}',
            markers=True
        )
        fig_line.update_layout(height=400)
        st.plotly_chart(fig_line, use_container_width=True)
    
    with col3:
        st.subheader("🍩 Doughnut Chart")
        fig_doughnut = go.Figure(data=[go.Pie(
            labels=country_count[group_by],
            values=country_count['Number of Countries'],
            hole=0.4,
            textinfo='label+value',
            textposition='outside'
        )])
        fig_doughnut.update_layout(
            title=f'Country Count Distribution by {group_by}',
            height=400,
            showlegend=True
        )
        st.plotly_chart(fig_doughnut, use_container_width=True)
    
    # Display data table
    st.subheader("📋 Data Table")
    st.dataframe(country_count, use_container_width=True)

# Outlier Analysis Section
st.markdown("---")
st.header("🔍 Outlier Analysis - Bonus Amount")

# Calculate actual bonus amount (Bonus = Salary * Bonus% / 100)
df['Bonus Amount'] = df['Annual Salary'] * (df['Bonus %'] / 100)

# Calculate statistics
bonus_mean = df['Bonus Amount'].mean()
bonus_median = df['Bonus Amount'].median()
# Calculate mode - handle case where there might be no mode or multiple modes
bonus_mode_values = df['Bonus Amount'].mode()
if len(bonus_mode_values) > 0:
    bonus_mode = bonus_mode_values[0]
else:
    # If no mode, use the most frequent rounded value
    bonus_mode = df['Bonus Amount'].round(-2).mode()[0] if len(df['Bonus Amount'].round(-2).mode()) > 0 else bonus_median

# Display statistics
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Mean Bonus Amount", f"${bonus_mean:,.2f}")
with col2:
    st.metric("Median Bonus Amount", f"${bonus_median:,.2f}")
with col3:
    st.metric("Mode Bonus Amount", f"${bonus_mode:,.2f}")

# Create two columns for histogram and box plot
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Histogram - Bonus Amount Distribution")
    fig_hist = px.histogram(
        df,
        x='Bonus Amount',
        nbins=30,
        title='Distribution of Bonus Amounts',
        labels={'Bonus Amount': 'Bonus Amount ($)', 'count': 'Frequency'},
        color_discrete_sequence=['#636EFA']
    )
    # Add mean, median, and mode lines
    fig_hist.add_vline(x=bonus_mean, line_dash="dash", line_color="red", 
                       annotation_text=f"Mean: ${bonus_mean:,.0f}", annotation_position="top")
    fig_hist.add_vline(x=bonus_median, line_dash="dash", line_color="green", 
                       annotation_text=f"Median: ${bonus_median:,.0f}", annotation_position="top")
    fig_hist.add_vline(x=bonus_mode, line_dash="dash", line_color="orange", 
                       annotation_text=f"Mode: ${bonus_mode:,.0f}", annotation_position="top")
    fig_hist.update_layout(height=500)
    st.plotly_chart(fig_hist, use_container_width=True)

with col2:
    st.subheader("📦 Box Plot - Bonus Amount Outliers")
    fig_box = px.box(
        df,
        y='Bonus Amount',
        title='Box Plot Showing Outliers',
        labels={'Bonus Amount': 'Bonus Amount ($)'},
        color_discrete_sequence=['#00CC96']
    )
    fig_box.update_layout(height=500, showlegend=False)
    st.plotly_chart(fig_box, use_container_width=True)

# Calculate and display outliers using IQR method
Q1 = df['Bonus Amount'].quantile(0.25)
Q3 = df['Bonus Amount'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[(df['Bonus Amount'] < lower_bound) | (df['Bonus Amount'] > upper_bound)]

st.subheader("📋 Outlier Details")
st.write(f"**Outlier Detection Method:** IQR (Interquartile Range)")
st.write(f"**Lower Bound:** ${lower_bound:,.2f} | **Upper Bound:** ${upper_bound:,.2f}")
st.write(f"**Number of Outliers:** {len(outliers)} ({len(outliers)/len(df)*100:.2f}% of data)")

if len(outliers) > 0:
    # Display outlier data
    outlier_display = outliers[['Full Name', 'Department', 'Annual Salary', 'Bonus %', 'Bonus Amount']].copy()
    outlier_display = outlier_display.sort_values('Bonus Amount', ascending=False)
    st.dataframe(outlier_display, use_container_width=True)
else:
    st.info("No outliers detected using the IQR method.")

# Additional summary statistics
st.sidebar.markdown("---")
st.sidebar.subheader("📈 Summary Statistics")
st.sidebar.metric("Total Employees", len(df))
st.sidebar.metric("Total Departments", df['Department'].nunique())
st.sidebar.metric("Total Countries", df['Country'].nunique())
st.sidebar.metric("Average Salary", f"${df['Annual Salary'].mean():,.0f}")
st.sidebar.metric("Average Bonus %", f"{df['Bonus %'].mean():.2f}%")

