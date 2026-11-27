
from datetime import date

def widths():
    width = 44
    print(width * "=")

widths()
print("SAHOD COMPUTER".center(44))
widths()

company_name = "UNIFIED LABOR SERVICES COOPERATIVE"
employee_name = input("Full name: ").strip().title()
position = input("Position: ").strip().title()
date = date.today().strftime("%B %d, %Y")

numday = float(input("Number of Day: "))
perday = int(input("Input Perday: "))
basic_pay = numday * perday

ot_checker = input("Do you have an OT (yes/none)? ").strip().lower()
if ot_checker == 'yes':
    ot_hour = float(input("OT Hour: ").strip())
    ot_checker = ((perday / 8) * 1.25) * ot_hour
else:
    ot_checker = 0
overtime_pay = ot_checker

gross_pay = basic_pay + overtime_pay

widths()
print("SALARY DEDUCTION".center(44))
widths()

sss_deduc = input("Do you have a SSS Deduction (yes/none): ")
if sss_deduc == 'yes':
    sss_deduc_amount = int(input("How much? "))
else:
    sss_deduc_amount = 0

pi_deduc = input("Do you have a Pag-ibig Deduction (yes/none): ")
if pi_deduc == 'yes':
    pi_deduc_amount = int(input("How much? "))
else:
    pi_deduc_amount = 0

ph_deduc = input("Do you have a Philhealth Deduction (yes/none): ")
if ph_deduc == 'yes':
    ph_deduc_amount = int(input("How much? "))
else:
    ph_deduc_amount = 0

total_deduction  = sss_deduc_amount + pi_deduc_amount + ph_deduc_amount
net_pay = gross_pay - total_deduction

print("\n" * 50)
widths()
print(company_name.center(44))
widths()
print(f"DATE                 : {date}")
print(f"NAME                 : {employee_name}")
print(f"POSITION             : {position}")
print(f"Days                 : {numday}")
print(f"Rate                 : {perday}")
print(44 * "-")
print(f"BASIC PAY            : {basic_pay:,.2f}")
print(f"OVERTIME             : {overtime_pay:,.2f}")
print(f"GROSS PAY            : {gross_pay:,.2f}")
print(44 * "-")
print("Benefits Deductions")
print(44 * "-")
print(f"SSS                  : {sss_deduc_amount}")
print(f"PAG-IBIG             : {pi_deduc_amount}")
print(f"PHILHEALTH           : {ph_deduc_amount}")
print(f"Total Deductions     : {total_deduction}")
widths()
print(f"NETPAY               : {net_pay:>21,.2f}")
widths()