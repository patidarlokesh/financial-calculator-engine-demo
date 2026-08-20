# 💰 Financial Calculator Engine

A clean, modular **Python financial calculation engine** for loan and recurring-deposit calculations.

Built as a portfolio project to demonstrate practical Python, financial logic, precision handling, validation, testing, and software structure.

## ✨ Features

### Loan Calculator
- Reducing-balance EMI
- Flat-interest loan calculation
- Monthly EMI
- Total interest
- Total payable amount
- Amortization schedule

### Recurring Deposit Calculator
- Monthly, weekly and daily contributions
- Estimated maturity amount
- Total invested amount
- Estimated returns
- Financial calculations using `Decimal`

### Engineering
- Modular business logic
- Input validation
- Type hints
- `Decimal` precision
- Exception handling
- Automated tests with `pytest`
- Optional Streamlit interface

---

## 🚀 Quick Start

```bash
git clone https://github.com/YOUR_USERNAME/financial-calculator-engine.git
cd financial-calculator-engine

python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run tests

```bash
pytest -q
```

### Run the demo

```bash
python examples/example_usage.py
```

### Run the web interface

```bash
streamlit run app.py
```

---

## 📌 Example

### Reducing-Balance EMI

```python
from src.loan_calculator import calculate_reducing_emi

result = calculate_reducing_emi(
    principal=100000,
    annual_interest_rate=12,
    tenure_months=12
)

print(result)
```

Example result:

```text
Monthly EMI: ₹8,884.88
Total Interest: ₹6,618.53
Total Payable: ₹106,618.53
```

### Flat Interest

The original calculator logic is also preserved as a separate flat-interest calculation:

```python
from src.loan_calculator import calculate_flat_interest_loan

result = calculate_flat_interest_loan(
    principal=100000,
    annual_interest_rate=12,
    tenure_months=12
)
```

This produces:

```text
Monthly Payment: ₹9,333.33
Total Interest: ₹12,000.00
Total Payable: ₹112,000.00
```

> Note: Flat-interest and reducing-balance calculations are different financial models. The application labels them separately to avoid ambiguity.

---

## 🧮 RD Example

```python
from src.rd_calculator import calculate_rd_maturity

result = calculate_rd_maturity(
    installment_amount=5000,
    annual_interest_rate=7.5,
    duration_months=12,
    frequency="MONTHLY"
)
```

The calculator returns:

- installment amount
- contribution frequency
- duration
- number of contributions
- total invested
- maturity amount
- estimated returns

---

## 🏗️ Project Structure

```text
financial-calculator-engine/
│
├── app.py
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── loan_calculator.py
│   └── rd_calculator.py
│
├── tests/
│   ├── test_loan.py
│   └── test_rd.py
│
└── examples/
    └── example_usage.py
```

---

## 🎯 What This Project Demonstrates

This project is intentionally designed beyond a single notebook so that the code can be reused as a small financial software component.

**Python**
- Functions
- Type hints
- Modules
- Dictionaries
- Exceptions

**Financial Software**
- Interest calculations
- EMI calculations
- Compounding
- Financial precision
- Validation of monetary inputs

**Software Engineering**
- Separation of business logic
- Testable functions
- Unit testing
- Documentation
- Reusable architecture

---

## ⚠️ Disclaimer

This project is for educational and portfolio purposes. Financial institutions may use different product-specific formulas, compounding conventions, rounding rules, taxes, fees, and regulatory requirements. Always verify calculations against the applicable financial product documentation.

---

## 👨‍💻 Portfolio Project

Built to demonstrate practical Python and financial-domain software development.
