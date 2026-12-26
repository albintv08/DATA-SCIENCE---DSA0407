\# ASSIGNMENT 3 – EXPLORATORY DATA ANALYSIS



\*\*Course:\*\* Fundamentals of Data Science (DSA0407)  

\*\*Assessment:\*\* Assessment Tool 3 – Practical Assessment  

\*\*Student Name:\*\* Albin TV 

\*\*Register Number:\*\* 1924260177 

\*\*Programme:\*\* B.Tech Artificial Intelligence and Data Science  

\*\*Institution:\*\* SIMATS



\---



\## 1. Introduction



Exploratory Data Analysis (EDA) is an important process in data science used to understand datasets, identify patterns, detect data-quality issues and discover relationships between variables.



This assignment applies EDA techniques to five datasets covering education, healthcare, retail, banking and agriculture.



Python libraries such as Pandas, NumPy, Matplotlib and Seaborn are used to perform statistical analysis and create visualizations.



\## 2. Objectives



1\. Understand the structure and dimensions of each dataset.

2\. Identify data types, missing values and duplicate records.

3\. Perform data cleaning and quality assessment.

4\. Calculate descriptive statistical measures.

5\. Create appropriate data visualizations.

6\. Identify meaningful patterns and observations.

7\. Summarize the findings through conclusions.



\## 3. Tools and Technologies



| Tool / Library | Purpose |

|---|---|

| Python | Programming language |

| Pandas | Data loading and manipulation |

| NumPy | Numerical operations |

| Matplotlib | Data visualization |

| Seaborn | Statistical visualization |

| Jupyter Notebook | Interactive analysis |

| Visual Studio Code | Development environment |

| Git and GitHub | Version control and project storage |



\## 4. Dataset Overview



Five datasets containing 20 records each were used.



| Question | Dataset | Records | Columns |

|---|---|---:|---:|

| Q1 | Education Analytics | 20 | 5 |

| Q2 | Healthcare Analytics | 20 | 6 |

| Q3 | Retail Sales | 20 | 6 |

| Q4 | Banking Loan Approval | 20 | 6 |

| Q5 | Agriculture Crop Yield | 20 | 6 |



All analyses were performed using the supplied records without adding synthetic observations.



\---



\# 5. QUESTION 1 – EDUCATION ANALYTICS



\## 5.1 Aim



To analyse student academic performance and identify patterns involving attendance, study hours and internal marks.



\## 5.2 Dataset Description



The education dataset contains the following attributes:



\- Student\_ID

\- Attendance

\- Study\_Hours

\- Internal\_Marks

\- Result



The dataset contains 20 student records.



\## 5.3 Data Cleaning



The dataset was checked for missing values, duplicate records and data types.



| Data Quality Check | Result |

|---|---:|

| Total records | 20 |

| Total columns | 5 |

| Missing values | 0 |

| Duplicate records | 0 |



All records were retained because no missing or duplicate values were identified.



\## 5.4 Descriptive Statistics



| Measure | Attendance | Study Hours | Internal Marks |

|---|---:|---:|---:|

| Mean | 70.15 | 3.35 | 32.95 |

| Median | 70.00 | 3.00 | 33.50 |

| Standard Deviation | 15.94 | 1.42 | 9.09 |

| Minimum | 45 | 1 | 18 |

| Maximum | 95 | 6 | 48 |



\## 5.5 Visualization and Analysis



The following visualizations were generated:



1\. Distribution of student internal marks.

2\. Student result distribution.

3\. Study hours versus internal marks.

4\. Internal marks grouped by result.



These visualizations help examine student performance, study habits and differences between academic result groups.



\## 5.6 Observations



1\. The average student attendance is 70.15%.

2\. Students study for an average of 3.35 hours.

3\. The average internal mark is 32.95.

4\. Students who passed have average attendance of 82.45%, compared with 55.11% for students who failed.

5\. Students who passed have average study hours of 4.36 and internal marks of 40, compared with 2.11 study hours and 24.33 marks among students who failed.



\## 5.7 Conclusion



The analysis indicates an association between attendance, study hours and academic performance in the supplied dataset. Students with higher attendance and study hours generally obtained higher internal marks.



These observations describe the sample and do not establish that attendance or study hours alone cause better academic results.



\---



\# 6. QUESTION 2 – HEALTHCARE ANALYTICS



\## 6.1 Aim



To analyse patient health indicators and identify patterns associated with disease status.



\## 6.2 Dataset Description



The healthcare dataset contains:



\- Patient\_ID

\- Age

\- Sugar\_Level

\- BP

\- BMI

\- Disease\_Status



The dataset contains 20 patient records.



\## 6.3 Data Cleaning



| Data Quality Check | Result |

|---|---:|

| Total records | 20 |

| Total columns | 6 |

| Missing values | 0 |

| Duplicate records | 0 |



No missing or duplicate records were found.



\## 6.4 Descriptive Statistics



| Measure | Age | Sugar Level | BP | BMI |

|---|---:|---:|---:|---:|

| Mean | 43.20 | 138.65 | 129.75 | 27.30 |

| Median | 43.50 | 137.50 | 129.00 | 27.50 |

| Standard Deviation | 11.32 | 40.33 | 14.52 | 4.26 |

| Minimum | 27 | 88 | 108 | 21 |

| Maximum | 62 | 210 | 155 | 35 |



\## 6.5 Visualization and Analysis



The following charts were generated:



1\. Distribution of blood sugar levels.

2\. Disease status distribution.

3\. BMI grouped by disease status.

4\. Age versus blood sugar level.



The visualizations help compare health indicators and examine differences between patients with and without the recorded disease status.



\## 6.6 Observations



1\. The average patient age is 43.20 years.

2\. The average sugar level is 138.65.

3\. The average blood pressure is 129.75.

4\. Patients marked Disease\_Status = Yes have an average sugar level of 174, compared with 103.3 for patients marked No.

5\. Patients marked Yes have average BP of 142.1 and BMI of 30.9, compared with 117.4 and 23.7 respectively for patients marked No.



\## 6.7 Conclusion



The analysis shows differences in sugar levels, blood pressure, BMI and age between the two disease-status groups in the supplied sample.



These patterns are useful for exploratory understanding but cannot independently establish a medical diagnosis or prove that any particular factor causes disease.



\---



\# 7. QUESTION 3 – RETAIL SALES ANALYTICS



\## 7.1 Aim



To analyse product sales and revenue patterns and identify high-selling product categories.



\## 7.2 Dataset Description



The retail dataset contains:



\- Product\_ID

\- Category

\- Price

\- Quantity\_Sold

\- Discount

\- Revenue



The dataset contains 20 product records.



\## 7.3 Data Cleaning



| Data Quality Check | Result |

|---|---:|

| Total records | 20 |

| Total columns | 6 |

| Missing values | 0 |

| Duplicate records | 0 |



All supplied records were retained.



\## 7.4 Descriptive Statistics



| Measure | Price | Quantity Sold | Discount | Revenue |

|---|---:|---:|---:|---:|

| Mean | 54.00 | 24.00 | 4.00 | 1114.00 |

| Median | 50.00 | 21.00 | 4.00 | 1050.00 |

| Standard Deviation | 22.80 | 9.67 | 1.56 | 221.42 |

| Minimum | 20 | 10 | 2 | 810 |

| Maximum | 100 | 45 | 7 | 1540 |



\## 7.5 Category Analysis



| Category | Average Quantity Sold | Average Revenue |

|---|---:|---:|

| Dairy | 16.75 | 887.50 |

| Fruits | 21.25 | 1495.00 |

| Grocery | 14.25 | 1070.00 |

| Snacks | 38.00 | 1017.50 |

| Vegetables | 29.75 | 1100.00 |



\## 7.6 Visualization and Analysis



The following charts were generated:



1\. Total revenue by product category.

2\. Total quantity sold by category.

3\. Distribution of product revenue.

4\. Product price versus quantity sold.



These visualizations help compare category performance, product demand and revenue distribution.



\## 7.7 Observations



1\. The average product price is 54.

2\. The average quantity sold is 24 units.

3\. The average revenue per product record is 1114.

4\. Snacks have the highest average quantity sold at 38 units, while Vegetables have the second-highest average at 29.75 units.

5\. Fruits have the highest average revenue per product record at 1495, while Dairy has the lowest at 887.50.



\## 7.8 Conclusion



The analysis indicates that sales volume and average revenue vary across product categories. Snacks show the highest average sales quantity, while Fruits show the highest average revenue per product record.



The findings can help identify category-level sales patterns. Further analysis would be required to understand profitability, discounts and customer demand.



\---



\# 8. QUESTION 4 – BANKING LOAN APPROVAL ANALYTICS



\## 8.1 Aim



To analyse loan approval patterns using customer income, credit score, loan amount and employment type.



\## 8.2 Dataset Description



The banking dataset contains:



\- Customer\_ID

\- Income

\- Credit\_Score

\- Loan\_Amount

\- Employment\_Type

\- Loan\_Status



The dataset contains 20 customer records.



\## 8.3 Data Cleaning



| Data Quality Check | Result |

|---|---:|

| Total records | 20 |

| Total columns | 6 |

| Missing values | 0 |

| Duplicate records | 0 |



No missing or duplicate records were found.



\## 8.4 Descriptive Statistics



| Measure | Income | Credit Score | Loan Amount |

|---|---:|---:|---:|

| Mean | 43000.00 | 664.00 | 223250.00 |

| Median | 40000.00 | 660.00 | 200000.00 |

| Standard Deviation | 17923.82 | 85.53 | 83733.21 |

| Minimum | 22000 | 555 | 120000 |

| Maximum | 75000 | 790 | 400000 |



\## 8.5 Loan Status Group Comparison



| Loan Status | Average Income | Average Credit Score | Average Loan Amount |

|---|---:|---:|---:|

| Approved | 58800 | 743.5 | 292000 |

| Rejected | 27200 | 584.5 | 154500 |



\## 8.6 Visualization and Analysis



The following charts were generated:



1\. Loan approval status distribution.

2\. Income grouped by loan status.

3\. Credit score grouped by loan status.

4\. Income versus credit score by loan status.



These visualizations help examine differences between approved and rejected applications.



\## 8.7 Observations



1\. The average customer income is 43,000.

2\. The average credit score is 664.

3\. The average loan amount is 223,250.

4\. Approved applicants have an average income of 58,800, compared with 27,200 among rejected applicants.

5\. Approved applicants have an average credit score of 743.5, compared with 584.5 among rejected applicants.



\## 8.8 Conclusion



The supplied dataset shows that approved applications are associated with higher average income and credit scores than rejected applications.



These findings illustrate patterns in the sample. They do not establish that income or credit score alone determines a loan decision.



\---



\# 9. QUESTION 5 – AGRICULTURE CROP YIELD ANALYTICS



\## 9.1 Aim



To analyse agricultural factors and identify patterns associated with crop yield.



\## 9.2 Dataset Description



The agriculture dataset contains:



\- Farm\_ID

\- Rainfall\_mm

\- Temperature

\- Fertilizer\_kg

\- Soil\_Type

\- Crop\_Yield\_kg



The dataset contains 20 farm records.



\## 9.3 Data Cleaning



| Data Quality Check | Result |

|---|---:|

| Total records | 20 |

| Total columns | 6 |

| Missing values | 0 |

| Duplicate records | 0 |



No missing or duplicate records were found.



\## 9.4 Descriptive Statistics



| Measure | Rainfall (mm) | Temperature | Fertilizer (kg) | Crop Yield (kg) |

|---|---:|---:|---:|---:|

| Mean | 743.00 | 29.55 | 54.75 | 2820.00 |

| Median | 770.00 | 29.00 | 54.50 | 2975.00 |

| Standard Deviation | 144.34 | 2.76 | 10.51 | 681.41 |

| Minimum | 500 | 25 | 40 | 1800 |

| Maximum | 960 | 34 | 75 | 3900 |



\## 9.5 Soil Type Comparison



| Soil Type | Average Rainfall (mm) | Average Fertilizer (kg) | Average Crop Yield (kg) |

|---|---:|---:|---:|

| Clay | 761.67 | 54.50 | 2941.67 |

| Loamy | 892.86 | 66.00 | 3514.29 |

| Sandy | 577.14 | 43.71 | 2021.43 |



\## 9.6 Visualization and Analysis



The following charts were generated:



1\. Distribution of crop yield.

2\. Rainfall versus crop yield.

3\. Fertilizer usage versus crop yield.

4\. Crop yield grouped by soil type.



These visualizations help examine the distribution of yield and possible relationships with rainfall, fertilizer and soil type.



\## 9.7 Observations



1\. The average crop yield is 2820 kg.

2\. The average rainfall is 743 mm.

3\. The average fertilizer usage is 54.75 kg.

4\. Loamy soil has the highest average crop yield at 3514.29 kg.

5\. Sandy soil has the lowest average yield at 2021.43 kg, while clay soil has an average yield of 2941.67 kg.



\## 9.8 Conclusion



The analysis shows differences in crop yield across soil types. Loamy soil has the highest average yield in the supplied dataset, followed by clay and sandy soil.



Rainfall, fertilizer usage and soil type show patterns worth investigating further. The results describe the supplied sample and do not prove individual causal effects.



\---



\# 10. Overall Findings



The five datasets were successfully analysed using exploratory data analysis techniques.



| Dataset | Main Finding |

|---|---|

| Education | Higher attendance and study hours are associated with higher average marks among students who passed. |

| Healthcare | The disease-status groups show differences in average sugar level, BP and BMI. |

| Retail | Snacks have the highest average quantity sold, while Fruits have the highest average revenue per product record. |

| Banking | Approved applicants have higher average income and credit scores. |

| Agriculture | Loamy soil has the highest average crop yield in the sample. |



\## 11. Overall Conclusion



This assignment demonstrates how Exploratory Data Analysis can be applied to different real-world problem domains.



The five datasets were examined using Pandas and NumPy for data understanding and statistical calculations. Matplotlib and Seaborn were used to generate visualizations that make patterns and relationships easier to interpret.



All five datasets contained 20 records each. No missing values or duplicate records were identified during the initial data-quality checks.



The analysis produced useful observations in education, healthcare, retail, banking and agriculture. It also demonstrated the importance of combining descriptive statistics with visual representations when interpreting data.



Overall, the assignment improved practical understanding of data loading, cleaning, descriptive statistics, visualization and evidence-based interpretation using Python.



\## 12. Project Deliverables



The following deliverables were created:



\- Five original CSV datasets.

\- Five executed Jupyter EDA notebooks.

\- One reusable statistical analysis Python script.

\- One visualization generation Python script.

\- One notebook generation Python script.

\- Twenty visualization charts.

\- Five statistical summary CSV files.

\- This consolidated assignment report.



\## 13. References



1\. McKinney, W. (2022). \*Python for Data Analysis: Data Wrangling with pandas, NumPy, and Jupyter\*. 3rd Edition. O'Reilly Media.

2\. Pandas Documentation. https://pandas.pydata.org/docs/

3\. NumPy Documentation. https://numpy.org/doc/

4\. Matplotlib Documentation. https://matplotlib.org/stable/

5\. Seaborn Documentation. https://seaborn.pydata.org/

6\. Project dataset files and practical assessment instructions supplied for Fundamentals of Data Science.



\## 14. Academic Integrity Declaration



I declare that this assignment has been prepared for academic learning and assessment purposes. The analysis is based on the supplied datasets, and the reported results are derived from the executed Python analysis. The tools and references used have been acknowledged.



\*\*Student Name:\*\* Albin TV 

\*\*Register Number:\*\* 1924260177

