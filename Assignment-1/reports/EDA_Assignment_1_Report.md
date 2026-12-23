# Exploratory Data Analysis-Based Practical Assessment

**Course:** Fundamentals of Data Science  
**Programme:** B.Tech – Artificial Intelligence and Data Science  
**Institution:** SIMATS  
**Assignment:** Assignment 1 – Exploratory Data Analysis  

**Student Name:** [Your Name]  
**Register Number:** [Your Register Number]  
**Academic Year:** 2026–2027  

---

## 1. Introduction

Exploratory Data Analysis (EDA) is an important process in data science used to understand datasets, identify patterns, detect missing values and outliers, and discover relationships between variables.

This practical assessment applies EDA techniques to five different domains: Education, Healthcare, Retail Sales, Banking Loan Approval, and Agriculture Crop Yield.

Python libraries such as Pandas, NumPy, Matplotlib, and Seaborn are used to inspect, analyse, and visualise the datasets.

**Note:** The datasets used in this assessment contain 20 synthetically generated records each. They are intended for educational and practical analysis and do not represent real-world collected data.

## 2. Objectives

- Understand the structure and characteristics of different datasets.
- Inspect rows, columns, data types, and statistical properties.
- Identify missing values and duplicate records.
- Calculate descriptive statistical measures.
- Create visualisations using different chart types.
- Analyse relationships between numerical variables.
- Identify meaningful patterns and derive conclusions.
---

## 3. Tools and Technologies Used

The following tools and Python libraries were used to perform the Exploratory Data Analysis.

| Tool / Library | Purpose |
|---|---|
| Python 3.14.7 | Programming language |
| Visual Studio Code | Development environment |
| Jupyter Notebook | Interactive data analysis |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Git and GitHub | Version control and project storage |

### 3.1 Methodology

The following steps were performed for each dataset:

1. Dataset creation and loading.
2. Inspection of the first few records.
3. Identification of rows, columns, and data types.
4. Checking for missing values and duplicate records.
5. Calculation of descriptive statistics.
6. Creation of bar charts, histograms, scatter plots, and box plots.
7. Group-wise analysis of important variables.
8. Correlation analysis between numerical variables.
9. Interpretation of findings and conclusions.
---

## 4. Dataset Description

Five datasets from different real-world application domains were created for this practical assessment. Each dataset contains 20 records.

### 4.1 Education Analytics

**Purpose:** To analyse student academic performance.

| Attribute | Description |
|---|---|
| Student_ID | Unique student identification |
| Attendance | Student attendance percentage |
| Study_Hours | Daily study hours |
| Internal_Marks | Internal examination marks |
| Result | Pass or Fail status |

### 4.2 Healthcare Analytics

**Purpose:** To explore relationships between patient characteristics and disease status.

| Attribute | Description |
|---|---|
| Patient_ID | Unique patient identification |
| Age | Patient age |
| Sugar_Level | Blood sugar level |
| BP | Blood pressure |
| BMI | Body Mass Index |
| Disease_Status | Disease status |

### 4.3 Retail Sales

**Purpose:** To analyse product sales and revenue.

| Attribute | Description |
|---|---|
| Product_ID | Unique product identification |
| Category | Product category |
| Price | Product price |
| Quantity_Sold | Number of units sold |
| Discount | Discount percentage |
| Revenue | Revenue generated after discount |

### 4.4 Banking Loan Approval

**Purpose:** To examine customer financial characteristics and loan approval status.

| Attribute | Description |
|---|---|
| Customer_ID | Unique customer identification |
| Income | Customer income |
| Credit_Score | Customer credit score |
| Loan_Amount | Requested loan amount |
| Employment_Type | Type of employment |
| Loan_Status | Loan approval status |

### 4.5 Agriculture Crop Yield

**Purpose:** To study factors that may influence agricultural crop yield.

| Attribute | Description |
|---|---|
| Farm_ID | Unique farm identification |
| Rainfall_mm | Rainfall in millimetres |
| Temperature | Temperature |
| Fertilizer_kg | Fertilizer quantity in kilograms |
| Soil_Type | Type of soil |
| Crop_Yield_kg | Crop yield in kilograms |
---

## 5. Data Inspection and Cleaning

Each dataset was inspected using Pandas to understand its structure and identify potential data quality issues.

The following operations were performed:

- `head()` – Displayed the first five records.
- `shape` – Identified the number of rows and columns.
- `columns` – Displayed column names.
- `dtypes` – Identified data types.
- `info()` – Provided structural information.
- `isnull().sum()` – Checked for missing values.
- `duplicated().sum()` – Checked for duplicate records.

### 5.1 Data Quality Summary

| Dataset | Records | Columns | Missing Values | Duplicate Records |
|---|---:|---:|---:|---:|
| Education Analytics | 20 | 5 | 0 | 0 |
| Healthcare Analytics | 20 | 6 | 0 | 0 |
| Retail Sales | 20 | 6 | 0 | 0 |
| Banking Loan Approval | 20 | 6 | 0 | 0 |
| Agriculture Crop Yield | 20 | 6 | 0 | 0 |

### 5.2 Data Cleaning Results

All five datasets were checked for missing values and duplicate records.

The inspection found no missing values and no duplicate records in the datasets. Therefore, no missing-value imputation or duplicate removal was required.

The datasets were considered suitable for the subsequent exploratory analysis.
---

## 6. Descriptive Statistical Analysis

Descriptive statistics were calculated to understand the distribution and characteristics of numerical variables in each dataset.

The following statistical measures were used:

| Measure | Purpose |
|---|---|
| Mean | Calculates the average value |
| Median | Identifies the middle value |
| Minimum | Finds the smallest value |
| Maximum | Finds the largest value |
| Standard Deviation | Measures the spread of values |

The Pandas `describe()` function was used to calculate these measures.

### 6.1 Education Analytics

Numerical attributes analysed:
- Attendance
- Study_Hours
- Internal_Marks

### 6.2 Healthcare Analytics

Numerical attributes analysed:
- Age
- Sugar_Level
- BP
- BMI

### 6.3 Retail Sales

Numerical attributes analysed:
- Price
- Quantity_Sold
- Discount
- Revenue

### 6.4 Banking Loan Approval

Numerical attributes analysed:
- Income
- Credit_Score
- Loan_Amount

### 6.5 Agriculture Crop Yield

Numerical attributes analysed:
- Rainfall_mm
- Temperature
- Fertilizer_kg
- Crop_Yield_kg

These statistical measures provide an overview of central tendency, range, and variability within each dataset.
---

## 7. Data Visualization

Data visualisation was performed using Matplotlib and Seaborn to identify patterns, distributions, and relationships within the datasets.

Four types of visualisations were created for each dataset.

### 7.1 Education Analytics

1. Bar chart – Distribution of Pass and Fail results.
2. Scatter plot – Relationship between study hours and internal marks.
3. Histogram – Distribution of student attendance.
4. Box plot – Comparison of internal marks by result.

### 7.2 Healthcare Analytics

1. Bar chart – Distribution of disease status.
2. Scatter plot – Relationship between patient age and sugar level.
3. Histogram – Distribution of BMI.
4. Box plot – Comparison of blood pressure by disease status.

### 7.3 Retail Sales

1. Bar chart – Revenue by product category.
2. Scatter plot – Relationship between product price and quantity sold.
3. Histogram – Distribution of revenue.
4. Box plot – Comparison of revenue by product category.

### 7.4 Banking Loan Approval

1. Bar chart – Distribution of loan approval status.
2. Scatter plot – Relationship between income and credit score.
3. Histogram – Distribution of credit scores.
4. Box plot – Comparison of credit scores by loan status.

### 7.5 Agriculture Crop Yield

1. Bar chart – Average crop yield by soil type.
2. Scatter plot – Relationship between rainfall and crop yield.
3. Histogram – Distribution of crop yield.
4. Box plot – Comparison of crop yield by soil type.

A total of 20 visualisations were created to support the exploratory analysis.
---

## 8. Correlation Analysis

Correlation analysis was performed to examine the relationships between numerical variables in all five datasets.

The Pandas `corr()` function was used to calculate correlation coefficients.

Correlation coefficients range from -1 to +1:

- **Positive correlation:** Both variables tend to increase together.
- **Negative correlation:** One variable tends to decrease as the other increases.
- **Zero or near-zero correlation:** Little or no linear relationship is observed.

The following numerical variables were included:

| Dataset | Variables Analysed |
|---|---|
| Education | Attendance, Study_Hours, Internal_Marks |
| Healthcare | Age, Sugar_Level, BP, BMI |
| Retail | Price, Quantity_Sold, Discount, Revenue |
| Banking | Income, Credit_Score, Loan_Amount |
| Agriculture | Rainfall_mm, Temperature, Fertilizer_kg, Crop_Yield_kg |

Correlation analysis helps identify possible relationships between variables. However, correlation does not establish causation.
---

## 9. Observations and Findings

### 9.1 Education Analytics

1. Students who passed had an average attendance of 84.64%, while students who failed had an average attendance of 57.17%.
2. Students who passed studied an average of 4.57 hours, compared with 1.50 hours for students who failed.
3. The average internal marks of passed students were 79.93, compared with 40.00 for failed students.
4. The results suggest an association between attendance, study hours, and academic performance.
5. Students with higher attendance and study hours generally achieved better academic results in this sample.

### 9.2 Healthcare Analytics

The dataset was analysed using age, sugar level, blood pressure, BMI, and disease status. Group-wise averages were calculated to examine differences between patients with different disease statuses.

### 9.3 Retail Sales

The dataset was analysed to compare product categories based on quantity sold and average revenue. The analysis helps identify differences in sales performance between categories.

### 9.4 Banking Loan Approval

Income, credit score, and loan amount were compared across loan approval statuses. This analysis helps explore possible relationships between customer financial characteristics and loan decisions.

### 9.5 Agriculture Crop Yield

Rainfall, temperature, fertilizer usage, soil type, and crop yield were analysed. Group-wise averages were used to compare agricultural outcomes across soil types.

**Note:** Detailed numerical findings for Healthcare, Retail, Banking, and Agriculture should be added from the corresponding notebook outputs before final submission.
---

## 10. Conclusion

This practical assessment successfully demonstrated Exploratory Data Analysis using Python across five different application domains: Education, Healthcare, Retail Sales, Banking Loan Approval, and Agriculture Crop Yield.

The datasets were inspected for structure, data types, missing values, and duplicate records. Descriptive statistical measures such as mean, median, minimum, maximum, and standard deviation were calculated.

A total of 20 visualisations were created using bar charts, histograms, scatter plots, and box plots. Group-wise analysis and correlation analysis were also performed to identify patterns and relationships between variables.

The analysis demonstrated how EDA can help understand data distributions, compare categories, identify trends, and generate meaningful observations.

### 10.1 Learning Outcomes

Through this practical assessment, the following skills were developed:

1. Understanding different types of datasets.
2. Using Pandas for data manipulation and analysis.
3. Applying NumPy for numerical operations.
4. Creating visualisations using Matplotlib and Seaborn.
5. Calculating descriptive statistics.
6. Performing group-wise and correlation analysis.
7. Interpreting data and communicating findings.

### 10.2 Limitations

- Each dataset contains only 20 records.
- The datasets are synthetically generated for educational purposes.
- The findings may not represent real-world populations.
- Correlation and group-wise comparisons do not establish causation.
- Larger real-world datasets would be required for stronger conclusions.

### 10.3 Final Outcome

The assessment provided practical experience in the complete EDA workflow, from dataset inspection and cleaning to statistical analysis, visualisation, and interpretation.
---

## 11. References

1. Python Software Foundation – Python Documentation: https://docs.python.org/3/
2. Pandas Documentation – https://pandas.pydata.org/docs/
3. NumPy Documentation – https://numpy.org/doc/
4. Matplotlib Documentation – https://matplotlib.org/stable/
5. Seaborn Documentation – https://seaborn.pydata.org/
6. Jupyter Documentation – https://docs.jupyter.org/