import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "datasets"
CHART_DIR = BASE_DIR / "outputs" / "charts"

sns.set_theme(style="whitegrid")


def save_chart(filename, folder):
    """Save the current chart in its dataset folder."""
    output_folder = CHART_DIR / folder
    output_folder.mkdir(parents=True, exist_ok=True)

    plt.tight_layout()
    plt.savefig(output_folder / filename, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Saved: {folder}/{filename}")


# Load datasets
education = pd.read_csv(DATA_DIR / "education_analytics.csv")
healthcare = pd.read_csv(DATA_DIR / "healthcare_analytics.csv")
retail = pd.read_csv(DATA_DIR / "retail_sales.csv")
banking = pd.read_csv(DATA_DIR / "banking_loan_approval.csv")
agriculture = pd.read_csv(DATA_DIR / "agriculture_crop_yield.csv")


# ============================================================
# 1. EDUCATION ANALYTICS
# ============================================================

print("\nCreating Education charts...")

plt.figure(figsize=(8, 5))
sns.histplot(data=education, x="Internal_Marks", bins=8, kde=True)
plt.title("Distribution of Student Internal Marks")
plt.xlabel("Internal Marks")
plt.ylabel("Number of Students")
save_chart("marks_distribution.png", "Education")

plt.figure(figsize=(7, 5))
sns.countplot(data=education, x="Result")
plt.title("Student Result Distribution")
plt.xlabel("Result")
plt.ylabel("Number of Students")
save_chart("result_distribution.png", "Education")

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=education,
    x="Study_Hours",
    y="Internal_Marks",
    hue="Result",
    s=90
)
plt.title("Study Hours vs Internal Marks")
plt.xlabel("Study Hours")
plt.ylabel("Internal Marks")
save_chart("study_hours_vs_marks.png", "Education")

plt.figure(figsize=(8, 5))
sns.boxplot(data=education, x="Result", y="Internal_Marks")
plt.title("Internal Marks by Result")
plt.xlabel("Result")
plt.ylabel("Internal Marks")
save_chart("marks_by_result.png", "Education")


# ============================================================
# 2. HEALTHCARE ANALYTICS
# ============================================================

print("\nCreating Healthcare charts...")

plt.figure(figsize=(8, 5))
sns.histplot(data=healthcare, x="Sugar_Level", bins=8, kde=True)
plt.title("Distribution of Blood Sugar Levels")
plt.xlabel("Sugar Level")
plt.ylabel("Number of Patients")
save_chart("sugar_distribution.png", "Healthcare")

plt.figure(figsize=(7, 5))
sns.countplot(data=healthcare, x="Disease_Status")
plt.title("Disease Status Distribution")
plt.xlabel("Disease Status")
plt.ylabel("Number of Patients")
save_chart("disease_distribution.png", "Healthcare")

plt.figure(figsize=(8, 5))
sns.boxplot(data=healthcare, x="Disease_Status", y="BMI")
plt.title("BMI by Disease Status")
plt.xlabel("Disease Status")
plt.ylabel("BMI")
save_chart("bmi_by_disease.png", "Healthcare")

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=healthcare,
    x="Age",
    y="Sugar_Level",
    hue="Disease_Status",
    s=90
)
plt.title("Age vs Blood Sugar Level")
plt.xlabel("Age")
plt.ylabel("Sugar Level")
save_chart("age_vs_sugar.png", "Healthcare")


# ============================================================
# 3. RETAIL SALES ANALYTICS
# ============================================================

print("\nCreating Retail charts...")

category_revenue = (
    retail.groupby("Category")["Revenue"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(9, 5))
sns.barplot(data=category_revenue, x="Category", y="Revenue")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue")
plt.xticks(rotation=20)
save_chart("revenue_by_category.png", "Retail")

category_quantity = (
    retail.groupby("Category")["Quantity_Sold"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(9, 5))
sns.barplot(data=category_quantity, x="Category", y="Quantity_Sold")
plt.title("Total Quantity Sold by Category")
plt.xlabel("Product Category")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=20)
save_chart("quantity_by_category.png", "Retail")

plt.figure(figsize=(8, 5))
sns.histplot(data=retail, x="Revenue", bins=8, kde=True)
plt.title("Distribution of Product Revenue")
plt.xlabel("Revenue")
plt.ylabel("Number of Products")
save_chart("revenue_distribution.png", "Retail")

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=retail,
    x="Price",
    y="Quantity_Sold",
    hue="Category",
    s=90
)
plt.title("Product Price vs Quantity Sold")
plt.xlabel("Price")
plt.ylabel("Quantity Sold")
save_chart("price_vs_quantity.png", "Retail")


# ============================================================
# 4. BANKING LOAN APPROVAL ANALYTICS
# ============================================================

print("\nCreating Banking charts...")

plt.figure(figsize=(7, 5))
sns.countplot(data=banking, x="Loan_Status")
plt.title("Loan Approval Status Distribution")
plt.xlabel("Loan Status")
plt.ylabel("Number of Customers")
save_chart("loan_status_distribution.png", "Banking")

plt.figure(figsize=(8, 5))
sns.boxplot(data=banking, x="Loan_Status", y="Income")
plt.title("Customer Income by Loan Status")
plt.xlabel("Loan Status")
plt.ylabel("Income")
save_chart("income_by_loan_status.png", "Banking")

plt.figure(figsize=(8, 5))
sns.boxplot(data=banking, x="Loan_Status", y="Credit_Score")
plt.title("Credit Score by Loan Status")
plt.xlabel("Loan Status")
plt.ylabel("Credit Score")
save_chart("credit_score_by_status.png", "Banking")

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=banking,
    x="Income",
    y="Credit_Score",
    hue="Loan_Status",
    s=90
)
plt.title("Income vs Credit Score by Loan Status")
plt.xlabel("Income")
plt.ylabel("Credit Score")
save_chart("income_vs_credit_score.png", "Banking")


# ============================================================
# 5. AGRICULTURE CROP YIELD ANALYTICS
# ============================================================

print("\nCreating Agriculture charts...")

plt.figure(figsize=(8, 5))
sns.histplot(data=agriculture, x="Crop_Yield_kg", bins=8, kde=True)
plt.title("Distribution of Crop Yield")
plt.xlabel("Crop Yield (kg)")
plt.ylabel("Number of Farms")
save_chart("yield_distribution.png", "Agriculture")

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=agriculture,
    x="Rainfall_mm",
    y="Crop_Yield_kg",
    hue="Soil_Type",
    s=90
)
plt.title("Rainfall vs Crop Yield")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Crop Yield (kg)")
save_chart("rainfall_vs_yield.png", "Agriculture")

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=agriculture,
    x="Fertilizer_kg",
    y="Crop_Yield_kg",
    hue="Soil_Type",
    s=90
)
plt.title("Fertilizer Usage vs Crop Yield")
plt.xlabel("Fertilizer (kg)")
plt.ylabel("Crop Yield (kg)")
save_chart("fertilizer_vs_yield.png", "Agriculture")

plt.figure(figsize=(8, 5))
sns.boxplot(data=agriculture, x="Soil_Type", y="Crop_Yield_kg")
plt.title("Crop Yield by Soil Type")
plt.xlabel("Soil Type")
plt.ylabel("Crop Yield (kg)")
save_chart("yield_by_soil_type.png", "Agriculture")


print("\n" + "=" * 55)
print("ALL VISUALIZATIONS CREATED SUCCESSFULLY!")
print("=" * 55)