
# Q3 – E-commerce Data Cleaning

## Problem Statement
An online shopping company identifies missing customer details, duplicate orders, incorrect product entries and unusual purchase amounts in its dataset. Data cleaning is required to improve data quality before analysis.

## Concept Map

```mermaid id="m7f3q2"
flowchart TD
    A["E-COMMERCE DATASET"]

    A --> B["Data Quality Problems"]

    B --> C["Missing Customer Details"]
    B --> D["Duplicate Orders"]
    B --> E["Incorrect Product Entries"]
    B --> F["Unusual Purchase Amounts"]

    C --> C1["Identify Missing Values"]
    C1 --> C2["Impute Suitable Values"]
    C2 --> C3["Use Unknown Category or Flag if Necessary"]

    D --> D1["Identify Repeated Order IDs"]
    D1 --> D2["Check Duplicate Records"]
    D2 --> D3["Remove Confirmed Duplicates"]

    E --> E1["Detect Spelling Errors"]
    E1 --> E2["Standardize Product Names"]
    E2 --> E3["Validate Product Categories"]

    F --> F1["Detect Outliers"]
    F1 --> F2["Check Valid Purchase Range"]
    F2 --> F3["Correct Errors or Retain Valid Extreme Values"]

    C3 --> G["Data Validation"]
    D3 --> G
    E3 --> G
    F3 --> G

    G --> H["Check Completeness"]
    G --> I["Check Consistency"]
    G --> J["Check Accuracy"]

    H --> K["Cleaned E-commerce Dataset"]
    I --> K
    J --> K

    K --> L["Exploratory Data Analysis"]
    K --> M["Sales Analysis"]
    K --> N["Customer Behaviour Analysis"]
    K --> O["Business Decision-Making"]
```

## Explanation of the Process

1. **Missing Value Handling:** Identify missing customer details and use suitable methods such as mean, median or mode imputation for appropriate fields. For unknown categorical information, use an explicit unknown category or missing-value flag.
2. **Duplicate Removal:** Identify repeated order IDs, examine whether records are genuine duplicates and remove confirmed duplicate entries.
3. **Product Entry Correction:** Correct spelling mistakes, standardize product names and validate product categories against a reference list.
4. **Outlier Detection:** Identify unusual purchase amounts using statistical methods such as the Interquartile Range (IQR). Investigate extreme values before correcting or removing them because unusually large purchases may be genuine.
5. **Data Validation:** Check completeness, accuracy, consistency and validity after cleaning.
6. **Cleaned Dataset:** Produce reliable data suitable for exploratory analysis, sales forecasting and customer behaviour analysis.

## Literature Integration

- Rahm and Do (2000) discuss data cleaning problems and methods for improving data quality.
- Han, Kamber and Pei (2012) explain data cleaning, missing-value handling and outlier detection.
- Batini et al. (2009) examine methodologies for assessing and improving data quality.

## References

1. Rahm, E., & Do, H. H. (2000). Data Cleaning: Problems and Current Approaches. *IEEE Data Engineering Bulletin*, 23(4), 3–13.
2. Han, J., Kamber, M., & Pei, J. (2012). *Data Mining: Concepts and Techniques*. 3rd Edition. Morgan Kaufmann.
3. Batini, C., Cappiello, C., Francalanci, C., & Maurino, A. (2009). Methodologies for Data Quality Assessment and Improvement. *ACM Computing Surveys*, 41(3).
