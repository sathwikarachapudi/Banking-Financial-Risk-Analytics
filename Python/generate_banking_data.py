import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker('en_IN')


branches = []

cities = [
    "Hyderabad", "Bangalore", "Chennai", "Mumbai",
    "Delhi", "Pune", "Kolkata", "Ahmedabad"
]

regions = ["South", "North", "East", "West"]

for i in range(1, 21):
    branches.append([
        f"B{i:03}",
        f"Branch_{i}",
        random.choice(cities),
        random.choice(regions)
    ])

branch_df = pd.DataFrame(
    branches,
    columns=["Branch_ID", "Branch_Name", "City", "Region"]
)


customers = []

employment_types = [
    "Salaried",
    "Business",
    "Self Employed",
    "Government"
]

for i in range(1, 501):

    customers.append([
        f"C{i:04}",
        fake.name(),
        random.randint(18, 65),
        random.choice(employment_types),
        random.randint(20000, 200000),
        random.choice(cities),
        random.choice(branch_df["Branch_ID"].tolist())
    ])

customer_df = pd.DataFrame(
    customers,
    columns=[
        "Customer_ID",
        "Customer_Name",
        "Age",
        "Employment_Type",
        "Monthly_Income",
        "City",
        "Branch_ID"
    ]
)

# Duplicate records (intentional)
customer_df = pd.concat(
    [customer_df, customer_df.sample(5)],
    ignore_index=True
)

# Missing values
customer_df.loc[10, "City"] = None
customer_df.loc[20, "Monthly_Income"] = None

loan_types = [
    "Personal Loan",
    "Home Loan",
    "Vehicle Loan"
]

loan_statuses = [
    "Approved",
    "Rejected",
    "Pending"
]

loans = []

for i in range(1, 701):

    amount = random.randint(100000, 5000000)
    tenure = random.choice([12, 24, 36, 48, 60])

    emi = round(amount / tenure, 2)

    loans.append([
        f"L{i:04}",
        random.choice(customer_df["Customer_ID"].tolist()),
        random.choice(loan_types),
        amount,
        round(random.uniform(8, 15), 2),
        tenure,
        emi,
        fake.date_between(
            start_date="-4y",
            end_date="today"
        ),
        random.choice(loan_statuses),
        random.choice(branch_df["Branch_ID"].tolist())
    ])

loan_df = pd.DataFrame(
    loans,
    columns=[
        "Loan_ID",
        "Customer_ID",
        "Loan_Type",
        "Loan_Amount",
        "Interest_Rate",
        "Loan_Tenure_Months",
        "EMI_Amount",
        "Application_Date",
        "Loan_Status",
        "Branch_ID"
    ]
)

# inconsistent status labels
loan_df.loc[0, "Loan_Status"] = "approved"
loan_df.loc[1, "Loan_Status"] = "APPROVED"


repayments = []

for i in range(1, 3001):

    loan_id = random.choice(
        loan_df["Loan_ID"].tolist()
    )

    due_date = datetime.now() - timedelta(
        days=random.randint(1, 365)
    )

    payment_date = due_date + timedelta(
        days=random.randint(-5, 90)
    )

    amount_due = random.randint(5000, 50000)

    amount_paid = random.choice([
        amount_due,
        amount_due * 0.5,
        0
    ])

    repayments.append([
        f"R{i:05}",
        loan_id,
        due_date.date(),
        payment_date.date(),
        amount_due,
        amount_paid,
        random.choice(
            ["Paid", "Pending", "Partial"]
        )
    ])

repayment_df = pd.DataFrame(
    repayments,
    columns=[
        "Repayment_ID",
        "Loan_ID",
        "Due_Date",
        "Payment_Date",
        "Amount_Due",
        "Amount_Paid",
        "Payment_Status"
    ]
)

# Missing value
repayment_df.loc[15, "Payment_Date"] = None


with pd.ExcelWriter(
    "Banking_Risk_Analysis_Raw.xlsx",
    engine="openpyxl"
) as writer:

    customer_df.to_excel(
        writer,
        sheet_name="Customer_Details",
        index=False
    )

    loan_df.to_excel(
        writer,
        sheet_name="Loan_Applications",
        index=False
    )

    repayment_df.to_excel(
        writer,
        sheet_name="Repayment_History",
        index=False
    )

    branch_df.to_excel(
        writer,
        sheet_name="Branch_Details",
        index=False
    )

print("Banking_Risk_Analysis_Raw.xlsx created successfully")