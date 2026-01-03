"""
Activity Instructions:

For this activity, you will implement a simplistic system to determine if a user can qualify for a loan.

The Problem: Qualifying for a loan
"""
print("\nProvide a rating from 1-10 on the following questions")
loan_size = input("\nHow large is the loan? ")
loan_size = int(loan_size)

credit_history = input("\nWhat is your credit history? ")
credit_history = int(credit_history)

income_size = input("\nHow high is your income? ")
income_size = int(income_size)

down_payment = input("\nHow large is your down payment? ")
down_payment = int(down_payment)

if loan_size == 5:
    if credit_history >= 7 and income_size >= 7:
        should_be_loan = True
    elif (credit_history >= 7 or income_size >= 7) and down_payment >= 5:
        should_be_loan = True
    else:
        should_be_loan = False
else:
    loan_size < 5
    if credit_history < 4:
        should_be_loan = False
    else:
        if income_size >= 7 or down_payment >= 7:
            should_be_loan = True
        elif income_size >= 4 and down_payment >= 4:
            should_be_loan = True
        else:
            should_be_loan = False
if should_be_loan:
    print('\nThe deicision is yes. This is a good loan.')
else:
    print('\nThe decision is no. You should not loan this money.')
print()