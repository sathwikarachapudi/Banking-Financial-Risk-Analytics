# Generative AI Usage and Dataset Design

## Objective

The purpose of Generative AI in this project was to assist in designing realistic but fictional banking datasets for analytical purposes.

No real customer information was used. All records were synthetic and generated only for educational and analytical use.

## AI Prompt Used

Generate synthetic banking datasets for a fictional bank with Customer Details, Loan Applications, Repayment History and Branch Details. Create realistic but fictional records with unique identifiers and relationships across datasets.

## Dataset Design

### Customer_Details

Fields:
- Customer_ID
- Customer_Name
- Age
- Employment_Type
- Monthly_Income
- City
- Branch_ID

### Loan_Applications

Fields:
- Loan_ID
- Customer_ID
- Loan_Type
- Loan_Amount
- Interest_Rate
- Loan_Tenure_Months
- EMI_Amount
- Application_Date
- Loan_Status
- Branch_ID

### Repayment_History

Fields:
- Repayment_ID
- Loan_ID
- Due_Date
- Payment_Date
- Amount_Due
- Amount_Paid
- Payment_Status

### Branch_Details

Fields:
- Branch_ID
- Branch_Name
- City
- Region

## Data Relationships

Customer_Details → Loan_Applications using Customer_ID

Loan_Applications → Repayment_History using Loan_ID

Branch_Details → Customer_Details using Branch_ID

Branch_Details → Loan_Applications using Branch_ID

## Data Validation

The following controls were used:

- Unique Customer_ID values.
- Unique Loan_ID values.
- Unique Repayment_ID values.
- Branch references maintained across datasets.
- Synthetic names generated using Python Faker library.

## Intentional Data Quality Issues

The raw dataset included:

- Missing values
- Duplicate records
- Inconsistent status labels
- Inconsistent date formats
- Unusual numeric values

These issues were added intentionally to demonstrate Excel data-cleaning techniques.

## Conclusion

Generative AI helped define the dataset structure, field design and relationships, while Python automated the generation of synthetic banking records.