def expense_tracter():
    expenses=[]

  def add_expense():
    try:
        amount = float(input("Enter the Vaue"))
        decrption =input("Entet the decrption")
        expenses.append({'amount':amount, 'decrption ':decrption})
        print(f" Expense of {amount} for '{decrption}' added.")
    except ValueError:
       print("Please enter the value")

  def view_expense():
     if not expense:
        print("No expense recorded.")
     else:
        print("\nRecorded Expense:")
        for i, expense in enumerate(expenses, start=1):
           print(f"{i}.{expense['decrption']}:${expense['amout']:.2f}")

def calculate_total_expenses():
   total=sum (expense['amount'] for expense in expenses)
   print(f"\nTotal expenses:${total:.2f}")

while True:
   display_menu()
   choice=input("Entet the choice(1-4)")
   if choice =='1':
    add_expense()
   elif choice == '2':
      view_expenses()
   elif choice == '3':
      calculate_total_expenses()
   elif choice =='4':
      print("Exiting Expense Tracker aplication.")
      break
   else:
      print("Invaild choice. Please enter a number between 1 and 4. ")

# def expense_tracter():
#  expenses = []

# def display_menu():
#     print("\nExpense Tracker Menu:")
#     print("1. Add an expense")
#     print("2. View all expenses")
#     print("3. Calculate total expenses")
#     print("4. Exit")

# def add_expense():
#     try:
#         amount = float(input("Enter the amount: "))
#         description = input("Enter the description: ")
#         expenses.append({'amount': amount, 'description': description})
#         print(f" Expense of ${amount:.2f} for '{description}' added.")
#     except ValueError:
#         print(" Invalid amount! Please enter a valid number.")

# def view_expenses():
#     if not expenses:
#         print("No expenses recorded yet.")
#     else:
#         print("\nRecorded Expenses:")
#         for i, expense in enumerate(expenses, start=1):
#             print(f"{i}. {expense['description']}: ${expense['amount']:.2f}")

# def calculate_total_expenses():
#     total = sum(expense['amount'] for expense in expenses)
#     print(f"\n Total expenses: ${total:.2f}")


# while True:
#     display_menu()
#     choice = input("Enter your choice (1-4): ")
    
#     if choice == '1':
#         add_expense()
#     elif choice == '2':
#         view_expenses()
#     elif choice == '3':
#         calculate_total_expenses()
#     elif choice == '4':
#         print(" Exiting Expense Tracker. Goodbye!")
#         break
#     else:
#         print("Invalid choice. Please enter a number between 1 and 4."



#Reaction and Time
import time
import random
print("Welcome to the reaction Time Game!")
print("When you see the prompt, press Enter as quickly as possible")
delay=random.uniform(1,3)
time.sleep(delay)
input("Press Enter Now")
end_time=time.time()
reaction_time=end