from pathlib import Path
import nbformat as nbf

BASE_DIR = Path(__file__).resolve().parent.parent
NOTEBOOK_DIR = BASE_DIR / "notebooks"
NOTEBOOK_DIR.mkdir(parents=True, exist_ok=True)

# Dataset configurations
datasets = {
    "Education": {
        "file": "education_analytics.csv",
        "title": "Education Analytics",
        "description": "Analysis of student attendance, study hours, internal marks and academic results.",
        "id": "Student_ID",
        "numeric": ["Attendance", "Study_Hours", "Internal_Marks"],
        "categorical": ["Result"],
        "x": "Study_Hours",
        "y": "Internal_Marks",
        "group": "Result",
        "target": "Internal_Marks"
    },
    "Healthcare": {
        "file": "healthcare_analytics.csv",
        "title": "Healthcare Analytics",
        "description": "Analysis of patient age, sugar level, blood pressure, BMI and disease status.",
        "id": "Patient_ID",
        "numeric": ["Age", "Sugar_Level", "BP", "BMI"],
        "categorical": ["Disease_Status"],
        "x": "Age",
        "y": "Sugar_Level",
        "group": "Disease_Status",
        "target": "BMI"
    },
    "Retail": {
        "file": "retail_sales.csv",
        "title": "Retail Sales Analytics",
        "description": "Analysis of product categories, prices, quantities sold, discounts and revenue.",
        "id": "Product_ID",
        "numeric": ["Price", "Quantity_Sold", "Discount", "Revenue"],
        "categorical": ["Category"],
        "x": "Price",
        "y": "Quantity_Sold",
        "group": "Category",
        "target": "Revenue"
    },
    "Banking": {
        "file": "banking_loan_approval.csv",
        "title": "Banking Loan Approval Analytics",
        "description": "Analysis of customer income, credit scores, loan amounts, employment types and loan decisions.",
        "id": "Customer_ID",
        "numeric": ["Income", "Credit_Score", "Loan_Amount"],
        "categorical": ["Employment_Type", "Loan_Status"],
        "x": "Income",
        "y": "Credit_Score",
        "group": "Loan_Status",
        "target": "Income"
    },
    "Agriculture": {
        "file": "agriculture_crop_yield.csv",
        "title": "Agriculture Crop Yield Analytics",
        "description": "Analysis of rainfall, temperature, fertilizer usage, soil type and crop yield.",
        "id": "Farm_ID",
        "numeric": ["Rainfall_mm", "Temperature", "Fertilizer_kg", "Crop_Yield_kg"],
        "categorical": ["Soil_Type"],
        "x": "Rainfall_mm",
        "y": "Crop_Yield_kg",
        "group": "Soil_Type",
        "target": "Crop_Yield_kg"
    }
}

for name, config in datasets.items():

    cells = []

    # ------------------------------------------------
    # 1. Introduction
    # ------------------------------------------------
    cells.append(nbf.v4.new_markdown_cell(f"""
# {config['title']} – Exploratory Data Analysis

**Course:** Fundamentals of Data Science  
**Assessment:** Assignment 3 – Assessment Tool 3  
**Student Name:** Albin TV 08  
**Register Number:** [Enter Register Number]

## 1. Aim

To perform Exploratory Data Analysis (EDA) on the supplied dataset using Python, Pandas, Matplotlib and Seaborn.

## 2. Dataset Description

{config['description']}

The dataset contains 20 supplied records. The analysis uses these original records without adding synthetic observations.

## 3. Objectives

- Understand the dataset structure and dimensions.
- Identify data types, missing values and duplicate records.
- Perform appropriate data-quality checks.
- Calculate descriptive statistics.
- Create meaningful visualizations.
- Identify patterns and observations.
- Draw a conclusion based on the results.
"""))

    # ------------------------------------------------
    # 2. Import libraries and load dataset
    # ------------------------------------------------
    cells.append(nbf.v4.new_markdown_cell("""
## 4. Importing Libraries and Loading the Dataset

The following libraries are used:

- **Pandas:** Data loading and manipulation.
- **NumPy:** Numerical operations.
- **Matplotlib:** Data visualization.
- **Seaborn:** Statistical visualizations.
"""))

    cells.append(nbf.v4.new_code_cell(f"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

sns.set_theme(style="whitegrid")

BASE_DIR = Path.cwd()
if not (BASE_DIR / "datasets").exists():
    BASE_DIR = BASE_DIR.parent
DATA_PATH = BASE_DIR / "datasets" / "{config['file']}"

df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")
display(df.head())
"""))

    # ------------------------------------------------
    # 3. Dataset understanding
    # ------------------------------------------------
    cells.append(nbf.v4.new_markdown_cell("""
## 5. Dataset Understanding

The dataset dimensions, column names, data types and initial records are examined below.
"""))

    cells.append(nbf.v4.new_code_cell("""
print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])

print("\\nColumn names:")
print(df.columns.tolist())

print("\\nDataset information:")
df.info()

print("\\nFirst five records:")
display(df.head())
"""))

    # ------------------------------------------------
    # 4. Data quality and cleaning
    # ------------------------------------------------
    cells.append(nbf.v4.new_markdown_cell("""
## 6. Data Cleaning and Quality Assessment

The dataset is checked for:

1. Missing values.
2. Duplicate records.
3. Incorrect or unexpected data types.
4. Potentially inconsistent categorical values.

Data is not deleted unnecessarily. If no missing or duplicate records are found, the original records are retained.
"""))

    cells.append(nbf.v4.new_code_cell("""
print("Missing values in each column:")
display(df.isnull().sum().to_frame("Missing Values"))

print("\\nTotal missing values:", df.isnull().sum().sum())

print("\\nDuplicate records:", df.duplicated().sum())

print("\\nData types:")
display(df.dtypes.to_frame("Data Type"))

print("\\nUnique values in categorical columns:")
for column in df.select_dtypes(include="object").columns:
    print(f"\\n{column}:")
    print(df[column].unique())

# Retain original data because the supplied dataset
# is checked before any cleaning operation.
cleaned_df = df.copy()

print("\\nData quality assessment completed.")
print("Records retained:", len(cleaned_df))
"""))

    # ------------------------------------------------
    # 5. Descriptive statistics
    # ------------------------------------------------
    cells.append(nbf.v4.new_markdown_cell("""
## 7. Descriptive Statistical Analysis

The following measures are calculated for numerical columns:

- Mean
- Median
- Minimum
- Maximum
- Standard deviation

These measures help understand the distribution and variation of the data.
"""))

    cells.append(nbf.v4.new_code_cell("""
statistics = cleaned_df.describe().T

statistics["median"] = cleaned_df.median(numeric_only=True)

statistics = statistics[
    ["count", "mean", "median", "std", "min", "max"]
]

display(statistics.round(2))
"""))

    cells.append(nbf.v4.new_code_cell("""
print("Categorical frequency distributions:")

for column in cleaned_df.select_dtypes(include="object").columns:
    print(f"\\n{column}:")
    display(cleaned_df[column].value_counts().to_frame("Count"))
"""))

    # ------------------------------------------------
    # 6. Visualizations
    # ------------------------------------------------
    cells.append(nbf.v4.new_markdown_cell("""
## 8. Data Visualization

Visualizations are used to identify distributions, comparisons and relationships between variables.
"""))

    cells.append(nbf.v4.new_code_cell("""
# Numerical variable distributions

numeric_columns = cleaned_df.select_dtypes(include=np.number).columns

for column in numeric_columns:
    plt.figure(figsize=(7, 4))
    sns.histplot(data=cleaned_df, x=column, kde=True, bins=8)
    plt.title(f"Distribution of {column}")
    plt.xlabel(column)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()
"""))

    cells.append(nbf.v4.new_code_cell("""
# Categorical variable distributions

categorical_columns = cleaned_df.select_dtypes(include="object").columns

for column in categorical_columns:
    if column != "{config['id']}":
        plt.figure(figsize=(7, 4))
        sns.countplot(data=cleaned_df, x=column)
        plt.title(f"Distribution of {column}")
        plt.xlabel(column)
        plt.ylabel("Count")
        plt.xticks(rotation=20)
        plt.tight_layout()
        plt.show()
"""))

    cells.append(nbf.v4.new_code_cell(f"""
# Relationship between two numerical variables

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=cleaned_df,
    x="{config['x']}",
    y="{config['y']}",
    hue="{config['group']}",
    s=90
)
plt.title("{config['x']} vs {config['y']}")
plt.xlabel("{config['x']}")
plt.ylabel("{config['y']}")
plt.tight_layout()
plt.show()
"""))

    cells.append(nbf.v4.new_code_cell(f"""
# Comparison of numerical values across groups

plt.figure(figsize=(8, 5))
sns.boxplot(
    data=cleaned_df,
    x="{config['group']}",
    y="{config['target']}"
)
plt.title("{config['target']} by {config['group']}")
plt.xlabel("{config['group']}")
plt.ylabel("{config['target']}")
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()
"""))

    # ------------------------------------------------
    # 7. Observations
    # ------------------------------------------------
    cells.append(nbf.v4.new_markdown_cell("""
## 9. Observations and Findings

The following code calculates evidence-based observations from the supplied records. Interpret these results as patterns within this sample, not proof of causation or universal trends.
"""))

    cells.append(nbf.v4.new_code_cell(f"""
print("OBSERVATIONS AND FINDINGS")
print("=" * 55)

print(f"1. The dataset contains {{len(cleaned_df)}} records and {{cleaned_df.shape[1]}} columns.")

print(
    f"2. There are {{cleaned_df.isnull().sum().sum()}} missing values "
    "in the dataset."
)

print(
    f"3. There are {{cleaned_df.duplicated().sum()}} duplicate records."
)

group_means = cleaned_df.groupby("{config['group']}")["{config['target']}"].mean()

print(
    f"4. Mean {config['target']} by {config['group']}:"
)
display(group_means.round(2).to_frame("Mean"))

highest_group = group_means.idxmax()
lowest_group = group_means.idxmin()

print(
    f"5. The highest mean {config['target']} is for "
    f"{{highest_group}}, while the lowest is for {{lowest_group}}."
)

print("\\nNumerical correlation matrix:")
display(cleaned_df.select_dtypes(include=np.number).corr().round(2))
"""))

    # ------------------------------------------------
    # 8. Conclusion
    # ------------------------------------------------
    cells.append(nbf.v4.new_markdown_cell(f"""
## 10. Conclusion

Exploratory Data Analysis was performed on the supplied {config['title']} dataset using Python libraries.

The analysis examined the dataset structure, data quality, descriptive statistics and relationships between selected variables. Histograms, count plots, scatter plots and box plots were used to understand distributions and patterns.

The findings provide an overview of the supplied sample and help identify possible relationships between the variables. These observations should not be interpreted as proof of causation.

**Result:** The objectives of the exploratory data analysis were completed successfully.

---

## 11. Tools and Libraries Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

**End of {config['title']} EDA.**
"""))

    # Create notebook
    notebook = nbf.v4.new_notebook()
    notebook["cells"] = cells
    notebook["metadata"] = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3"
        }
    }

    output_path = NOTEBOOK_DIR / f"{name}_EDA.ipynb"

    nbf.write(notebook, output_path)

    print(f"Created: {output_path.name}")

print("\\nAll five Jupyter notebooks created successfully!")