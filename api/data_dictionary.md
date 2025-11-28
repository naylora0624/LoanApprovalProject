# Loan Application Data Dictionary

This document describes the required fields for both JSON and CSV inputs used by the Loan Approval Prediction API.

---

## 1. Fields and Expected Values

| Column Name | Type | Description | Allowed Values / Examples | Required |
| ----------- | ---- | ----------- | ------------------------- | -------- |
| Gender | string | Applicant gender | `Male`, `Female` | Yes |
| Married | string | Marital Status | `Yes`, `No` | Yes |
| Dependents | string | Number of dependents | `0`, `1`, `2`, `3+` | Yes |
| Education | string | Education level | `Graduate`, `Not Graduate` | Yes |
| Self_Employed | string | Self-employment status | `Yes`, `No` | Yes |
| ApplicantIncome | number | Applicant monthly income | e.g., `2000-10000` | Yes |
| CoapplicantIncome | number | Co-applicant monthly income | e.g., `0-5000` | Yes |
| LoanAmount | number | Loan amount (k units) | e.g., `50-300` | Yes | 
| LoanAmount_Term | number | Term in months | `120`, `180`, `240`, `360`, etc. | Yes |
| Credit_History | number | Credit history flag | `1` = good, `0` = bad | Yes |
| Property_Area | string | Area type | `Urban`, `Semiurban`, `Rural` | Yes |

---

## 2. JSON Example

See `example_request.json`.

## 3. CSV Example

See `loan_application_template.csv`.