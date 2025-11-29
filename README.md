# Employee Data Dashboard

An interactive Streamlit dashboard for analyzing employee data from ESD.xlsx.

## Features

- **Average Salary Analysis**: View average salaries grouped by Department, Gender, or Ethnicity
- **Average Bonus % Analysis**: View average bonus percentages grouped by Department, Gender, or Ethnicity
- **Country Count Analysis**: View the number of unique countries grouped by Department, Gender, or Ethnicity

## Visualizations

Each metric includes three types of interactive charts:
- 📊 Bar Charts
- 📈 Line Charts
- 🍩 Doughnut Charts

## Installation

1. Install the required packages:
```bash
pip install -r requirements.txt
```

## Usage

1. Navigate to the EmployeeTest directory:
```bash
cd C:\Users\Doug\Documents\EmployeeTest
```

2. Run the Streamlit dashboard:
```bash
streamlit run EmployeeTest.py
```

3. The dashboard will open in your default web browser at `http://localhost:8501`

## Data Source

The dashboard reads data from `ESD.xlsx` in the EmployeeTest folder

## Dashboard Controls

- **Select Metric Type**: Choose between Average Salary, Average Bonus %, or Country Count
- **Group By**: Select how to group the data (Department, Gender, or Ethnicity)

## Summary Statistics

The sidebar displays:
- Total Employees
- Total Departments
- Total Countries
- Overall Average Salary
- Overall Average Bonus %

