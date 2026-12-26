import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "datasets"
OUTPUT_DIR = BASE_DIR / "outputs" / "statistics"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Dataset files
datasets = {
    "Education": "education_analytics.csv",
    "Healthcare": "healthcare_analytics.csv",
    "Retail": "retail_sales.csv",
    "Banking": "banking_loan_approval.csv",
    "Agriculture": "agriculture_crop_yield.csv"
}

for name, filename in datasets.items():

    print("\n" + "=" * 60)
    print(f"{name.upper()} DATASET ANALYSIS")
    print("=" * 60)

    file_path = DATA_DIR / filename
    df = pd.read_csv(file_path)

    # 1. Dataset dimensions
    print("\n1. Dataset Dimensions")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    # 2. Data types
    print("\n2. Data Types")
    print(df.dtypes)

    # 3. Missing values
    print("\n3. Missing Values")
    print(df.isnull().sum())

    # 4. Duplicate records
    print("\n4. Duplicate Records")
    print(df.duplicated().sum())

    # 5. Descriptive statistics
    print("\n5. Descriptive Statistics")
    print(df.describe(include="all").transpose())

    # Save statistical summary
    summary = df.describe(include="all").transpose()
    output_file = OUTPUT_DIR / f"{name.lower()}_statistics.csv"
    summary.to_csv(output_file)

    print(f"\nStatistics saved to: {output_file}")

print("\nAll five datasets analysed successfully.")