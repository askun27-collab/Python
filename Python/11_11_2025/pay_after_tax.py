#For Fun, Salary after tax using functions
def pay_after_tax(hourly_wage, hours_worked, tax_bracket):
    pay_without_tax = hourly_wage*hours_worked
    tax = 1 - (tax_bracket/100)
    tax_cut_pay = pay_without_tax*tax
    print(f'Salary after tax is ${tax_cut_pay}')

hourly = int(input('Enter your hourly wage: '))
work_hours = int(input('Enter hours worked: '))
tax_percentage = int(input('Enter your tax percentage: '))
pay_after_tax(hourly, work_hours, tax_percentage)
