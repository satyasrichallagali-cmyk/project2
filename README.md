# Progressive Electricity Billing System

## 1. Problem Statement
The Progressive Electricity Billing System is designed to calculate household electricity bills based on multiple consumption slabs, fixed charges, additional surcharges, and applicable rebates. The system also compares electricity bills across several months to identify unusual increases in consumption or billing amounts.

## 2. Objectives
- Calculate electricity charges based on units consumed.
- Apply different rates for multiple consumption slabs.
- Include fixed charges in the electricity bill.
- Calculate additional surcharges.
- Apply eligible rebates or discounts.
- Compare electricity bills across multiple months.
- Identify unusual increases in monthly bills.

## 3. Input Requirements
The system accepts the following details:

- Consumer Name
- Consumer ID
- Monthly Electricity Consumption (Units)
- Fixed Charges
- Surcharge Percentage
- Applicable Rebate
- Previous Monthly Bill Amounts

## 4. Billing Calculation
The electricity bill is calculated using the following components:

- **Slab Charges:** Electricity units are charged at different rates depending on consumption slabs.
- **Fixed Charges:** A fixed amount is added to the electricity bill.
- **Surcharges:** Additional charges are calculated based on the applicable percentage.
- **Rebates:** Eligible discounts are deducted from the total bill.

**Final Bill = Slab Charges + Fixed Charges + Surcharges - Rebates**

## 5. Monthly Bill Comparison
The system compares electricity bills across multiple months to:

- Identify increases or decreases in bill amounts.
- Calculate the percentage change in monthly bills.
- Detect unusually high increases.
- Display monthly billing trends.

## 6. Technologies Used
- Programming Language: Python
- Concepts Used:
  - Variables and Data Types
  - Conditional Statements
  - Loops
  - Lists
  - Functions
  - Arithmetic Operations
  - Sorting and Comparisons

## 7. Algorithm
1. Start the program.
2. Enter the consumer details.
3. Accept the monthly electricity consumption.
4. Calculate charges according to different consumption slabs.
5. Add fixed charges.
6. Calculate applicable surcharges.
7. Deduct eligible rebates.
8. Calculate the final electricity bill.
9. Store monthly bill details.
10. Compare bills across multiple months.
11. Identify unusual increases in bill amounts.
12. Display the final bill and monthly comparison results.
13. Stop the program.

## 8. Expected Output
The program displays:
- Consumer details.
- Monthly electricity consumption.
- Individual slab-wise charges.
- Fixed charges and surcharges.
- Applicable rebates.
- Final electricity bill.
- Monthly bill comparison.
- Unusual increases in electricity bills.

## 9. Conclusion
This project demonstrates how Python can be used to automate electricity billing through progressive slab calculations. It simplifies bill generation, applies additional charges and rebates, and helps identify unusual increases through monthly bill comparisons.
