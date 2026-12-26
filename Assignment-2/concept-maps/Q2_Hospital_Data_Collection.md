
# Q2 – Hospital Data Collection Sources

## Problem Statement
A hospital collects patient information from registration forms, laboratory reports, medical devices and doctors' notes. These sources provide different types of information for healthcare analysis and decision-making.

## Concept Map

```mermaid
flowchart TD
    A["HOSPITAL DATA COLLECTION"]

    A --> B["1. Patient Registration Forms"]
    A --> C["2. Laboratory Reports"]
    A --> D["3. Medical Devices"]
    A --> E["4. Doctor's Notes"]

    B --> B1["Patient ID"]
    B --> B2["Age and Gender"]
    B --> B3["Contact Details"]
    B --> B4["Medical History"]

    C --> C1["Blood Test Results"]
    C --> C2["Urine Test Results"]
    C --> C3["Biochemistry Reports"]

    D --> D1["Heart Rate"]
    D --> D2["Blood Pressure"]
    D --> D3["Oxygen Saturation"]
    D --> D4["Temperature"]

    E --> E1["Symptoms"]
    E --> E2["Clinical Observations"]
    E --> E3["Diagnosis"]
    E --> E4["Treatment Details"]

    B --> F["Data Integration"]
    C --> F
    D --> F
    E --> F

    F --> G["Patient ID-Based Matching"]
    G --> H["Unified Patient Dataset"]

    H --> I["Data Cleaning and Preprocessing"]
    I --> J["Healthcare Data Analysis"]

    J --> K["Disease Identification"]
    J --> L["Patient Monitoring"]
    J --> M["Treatment Planning"]
    J --> N["Healthcare Decision-Making"]
```

## Explanation of the Process

1. **Patient Registration Forms:** Collect demographic information, patient identification details, contact information and medical history.
2. **Laboratory Reports:** Provide diagnostic information through blood tests, urine tests and biochemical investigations.
3. **Medical Devices:** Generate physiological measurements such as heart rate, blood pressure, body temperature and oxygen saturation.
4. **Doctor's Notes:** Contain symptoms, clinical observations, diagnoses and treatment information.
5. **Data Integration:** Combine the collected information using a unique patient ID to create a unified patient dataset.
6. **Data Analysis:** The integrated dataset supports disease identification, patient monitoring, treatment planning and healthcare decisions.

## Literature Integration

- Raghupathi and Raghupathi (2014) discuss the role of big data analytics in healthcare and the integration of diverse healthcare information.
- Belle et al. (2015) explain how healthcare data from different sources can support clinical decision-making.
- Han, Kamber and Pei (2012) describe data integration as an important preprocessing activity for combining data from multiple sources.

## References

1. Raghupathi, W., & Raghupathi, V. (2014). Big data analytics in healthcare: Promise and potential. *Health Information Science and Systems*, 2, 3.
2. Belle, A., et al. (2015). Big Data Analytics in Healthcare. *BioMed Research International*, 2015.
3. Han, J., Kamber, M., & Pei, J. (2012). *Data Mining: Concepts and Techniques*. 3rd Edition. Morgan Kaufmann.
