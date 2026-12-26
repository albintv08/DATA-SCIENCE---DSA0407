
from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "datasets"
DATA_DIR.mkdir(parents=True, exist_ok=True)

datasets = {
    "education_analytics.csv": [
        ["S01",92,5,45,"Pass"],["S02",55,2,24,"Fail"],
        ["S03",78,4,38,"Pass"],["S04",60,3,28,"Fail"],
        ["S05",88,5,42,"Pass"],["S06",47,1,20,"Fail"],
        ["S07",95,6,48,"Pass"],["S08",72,3,35,"Pass"],
        ["S09",50,2,22,"Fail"],["S10",83,4,40,"Pass"],
        ["S11",66,3,30,"Fail"],["S12",90,5,44,"Pass"],
        ["S13",58,2,25,"Fail"],["S14",76,4,36,"Pass"],
        ["S15",62,3,29,"Fail"],["S16",85,5,41,"Pass"],
        ["S17",45,1,18,"Fail"],["S18",80,4,39,"Pass"],
        ["S19",68,3,32,"Pass"],["S20",53,2,23,"Fail"]
    ],
    "healthcare_analytics.csv": [
        ["P01",45,145,130,28,"Yes"],["P02",32,98,118,23,"No"],
        ["P03",55,180,145,31,"Yes"],["P04",28,90,110,22,"No"],
        ["P05",60,200,150,34,"Yes"],["P06",40,120,125,26,"No"],
        ["P07",52,165,140,30,"Yes"],["P08",35,105,120,24,"No"],
        ["P09",48,155,135,29,"Yes"],["P10",30,95,115,23,"No"],
        ["P11",62,210,155,35,"Yes"],["P12",38,115,122,25,"No"],
        ["P13",50,170,142,30,"Yes"],["P14",27,88,108,21,"No"],
        ["P15",58,190,148,33,"Yes"],["P16",42,130,128,27,"No"],
        ["P17",46,150,132,28,"Yes"],["P18",34,100,116,24,"No"],
        ["P19",53,175,144,31,"Yes"],["P20",29,92,112,22,"No"]
    ],
    "retail_sales.csv": [
        ["PR01","Grocery",50,20,5,1000],
        ["PR02","Snacks",30,35,3,1050],
        ["PR03","Dairy",45,18,2,810],
        ["PR04","Fruits",60,25,5,1500],
        ["PR05","Vegetables",40,30,4,1200],
        ["PR06","Grocery",80,15,6,1200],
        ["PR07","Snacks",25,40,3,1000],
        ["PR08","Dairy",55,16,2,880],
        ["PR09","Fruits",70,22,5,1540],
        ["PR10","Vegetables",35,28,4,980],
        ["PR11","Grocery",90,12,6,1080],
        ["PR12","Snacks",20,45,2,900],
        ["PR13","Dairy",65,14,3,910],
        ["PR14","Fruits",75,20,5,1500],
        ["PR15","Vegetables",45,26,4,1170],
        ["PR16","Grocery",100,10,7,1000],
        ["PR17","Snacks",35,32,3,1120],
        ["PR18","Dairy",50,19,2,950],
        ["PR19","Fruits",80,18,6,1440],
        ["PR20","Vegetables",30,35,3,1050]
    ],
    "banking_loan_approval.csv": [
        ["C01",45000,720,200000,"Salaried","Approved"],
        ["C02",25000,580,150000,"Self-employed","Rejected"],
        ["C03",60000,750,300000,"Salaried","Approved"],
        ["C04",22000,560,120000,"Unemployed","Rejected"],
        ["C05",50000,710,250000,"Salaried","Approved"],
        ["C06",30000,600,180000,"Self-employed","Rejected"],
        ["C07",70000,780,350000,"Salaried","Approved"],
        ["C08",28000,590,160000,"Self-employed","Rejected"],
        ["C09",55000,730,270000,"Salaried","Approved"],
        ["C10",24000,570,130000,"Unemployed","Rejected"],
        ["C11",65000,760,320000,"Salaried","Approved"],
        ["C12",35000,620,200000,"Self-employed","Rejected"],
        ["C13",48000,700,240000,"Salaried","Approved"],
        ["C14",26000,585,140000,"Unemployed","Rejected"],
        ["C15",75000,790,400000,"Salaried","Approved"],
        ["C16",32000,610,190000,"Self-employed","Rejected"],
        ["C17",52000,725,260000,"Salaried","Approved"],
        ["C18",27000,575,150000,"Self-employed","Rejected"],
        ["C19",68000,770,330000,"Salaried","Approved"],
        ["C20",23000,555,125000,"Unemployed","Rejected"]
    ],
    "agriculture_crop_yield.csv": [
        ["F01",850,28,60,"Loamy",3200],
        ["F02",600,32,45,"Sandy",2100],
        ["F03",900,27,65,"Loamy",3500],
        ["F04",500,34,40,"Sandy",1800],
        ["F05",780,29,55,"Clay",3000],
        ["F06",650,31,48,"Sandy",2300],
        ["F07",920,26,70,"Loamy",3700],
        ["F08",720,30,52,"Clay",2800],
        ["F09",550,33,42,"Sandy",1900],
        ["F10",800,28,58,"Loamy",3100],
        ["F11",880,27,62,"Loamy",3400],
        ["F12",620,32,46,"Sandy",2200],
        ["F13",760,29,54,"Clay",2950],
        ["F14",940,26,72,"Loamy",3800],
        ["F15",580,33,44,"Sandy",2000],
        ["F16",820,28,60,"Clay",3150],
        ["F17",700,30,50,"Clay",2700],
        ["F18",960,25,75,"Loamy",3900],
        ["F19",540,34,41,"Sandy",1850],
        ["F20",790,29,56,"Clay",3050]
    ]
}

columns = {
    "education_analytics.csv":
        ["Student_ID","Attendance","Study_Hours","Internal_Marks","Result"],
    "healthcare_analytics.csv":
        ["Patient_ID","Age","Sugar_Level","BP","BMI","Disease_Status"],
    "retail_sales.csv":
        ["Product_ID","Category","Price","Quantity_Sold","Discount","Revenue"],
    "banking_loan_approval.csv":
        ["Customer_ID","Income","Credit_Score","Loan_Amount","Employment_Type","Loan_Status"],
    "agriculture_crop_yield.csv":
        ["Farm_ID","Rainfall_mm","Temperature","Fertilizer_kg","Soil_Type","Crop_Yield_kg"]
}

for filename, rows in datasets.items():
    df = pd.DataFrame(rows, columns=columns[filename])
    df.to_csv(DATA_DIR / filename, index=False)
    print(f"Created {filename}: {df.shape[0]} rows, {df.shape[1]} columns")

print("\nAll five datasets created successfully.")
