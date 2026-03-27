total_bill = float(input("Enter the total bill amount: "))
amount_paid = float(input("Enter the amount paid: "))


due_amount = total_bill - amount_paid

if due_amount > 0:
    print(f"Remaining balance due: ${due_amount:.2f}")
elif due_amount == 0:
    print("No balance due. Payment complete.")
else:
    print(f"Overpaid! Change to return: ${abs(due_amount):.2f}")
