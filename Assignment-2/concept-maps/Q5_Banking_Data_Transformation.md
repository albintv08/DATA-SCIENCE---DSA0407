
# Q5 – Banking Data Transformation for Loan Approval Prediction

## Problem Statement
A bank wants to prepare customer data for loan approval prediction. The dataset contains income, age, job type, loan amount and credit score. Appropriate data transformation techniques are required to convert raw data into a suitable format for machine learning.

## Concept Map

```mermaid id="bank5"
flowchart TD
    A["BANK LOAN APPROVAL PREDICTION"]

    A --> B["Raw Customer Dataset"]

    B --> C["Income"]
    B --> D["Age"]
    B --> E["Job Type"]
    B --> F["Loan Amount"]
    B --> G["Credit Score"]

    C --> H["Data Preprocessing"]
    D --> H
    E --> H
    F --> H
    G --> H

    H --> I["Handle Missing Values"]
    H --> J["Remove Duplicates"]
    H --> K["Validate Data Types"]

    I --> L["Data Transformation"]
    J --> L
    K --> L

    L --> M["Categorical Encoding"]
    L --> N["Numerical Normalization"]
    L --> O["Feature Scaling"]
    L --> P["Feature Engineering"]

    M --> M1["Job Type: One-Hot Encoding"]
    N --> N1["Min-Max Normalization"]
    O --> O1["Standardization"]
    P --> P1["Income-to-Loan Ratio"]

    M1 --> Q["Transformed Dataset"]
    N1 --> Q
    O1 --> Q
    P1 --> Q

    Q --> R["Feature Selection"]
    R --> S["Machine Learning Model"]
    S --> T["Loan Approval Prediction"]
    T --> U["Approved or Rejected"]
```

## Explanation of the Process

1. **Raw Data Collection:** Collect customer income, age, job type, loan amount and credit score.
2. **Data Preprocessing:** Identify missing values, remove duplicate records and validate data types.
3. **Categorical Encoding:** Convert job type into numerical features using one-hot encoding so that machine learning algorithms can process categorical information.
4. **Normalization:** Apply Min-Max normalization to numerical features where appropriate, transforming values into a common range, usually 0 to 1.
5. **Feature Scaling:** Apply standardization when suitable to give numerical features comparable scales. Scaling parameters must be calculated using training data only.
6. **Feature Engineering:** Create meaningful features such as the income-to-loan ratio to represent the relationship between a customer's income and requested loan amount.
7. **Feature Selection:** Select relevant features while avoiding unnecessary or redundant information.
8. **Machine Learning Dataset:** Prepare the transformed dataset for training and evaluating a loan approval prediction model.

**Important Note:** The loan approval outcome is the target variable, not an input feature. The target must not be used to calculate preprocessing parameters. Fit transformations on training data only to avoid data leakage.

## Literature Integration

- Han, Kamber and Pei (2012) explain data transformation techniques such as normalization, aggregation and attribute construction.
- García et al. (2015) discuss data preprocessing techniques for improving data quality before machine learning.
- Sculley et al. (2015) explain the importance of managing data dependencies and avoiding problems in machine learning systems.

## References

1. Han, J., Kamber, M., & Pei, J. (2012). *Data Mining: Concepts and Techniques*. 3rd Edition. Morgan Kaufmann.
2. García, S., Ramírez-Gallego, S., Luengo, J., Benítez, J. M., & Herrera, F. (2016). Big Data Preprocessing: Methods and Prospects. *Big Data Analytics*, 1, 9.
3. Sculley, D., et al. (2016). Hidden Technical Debt in Machine Learning Systems. *Advances in Neural Information Processing Systems*, 28.

