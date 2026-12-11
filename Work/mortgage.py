# mortgage.py
#
# Exercise 1.7

principal = 500000.0 #本金
rate = 0.05
payment = 2684.11 #月供
total_paid = 0.0 #支付金额
months = 0 

''' 练习1.8 '''


# while principal > 0:
#     months += 1

#     if months <=12:
#         current_payment = payment + 1000
#     else:
#         current_payment = payment
#     principal = principal * (1+rate/12) - current_payment
#     total_paid = total_paid + current_payment


# print("months",months)
# print("total_paid", round(total_paid,2))
# print(f'total paid: {total_paid:,.2f}')


''' 练习1.9 '''


# start_month = int(input ("start_month:"))
# end_month = int(input("end_month:"))
# extra_payment = float(input("extra_payment:"))

# while principal > 0:
#     months += 1

#     if start_month <= months <= end_month:
#         current_payment = payment + extra_payment
#     else:
#         current_payment = payment
#     principal = principal * (1+rate/12) - current_payment
#     total_paid = total_paid + current_payment

# print("months",months)
# print("total_paid", round(total_paid,2))
# print(f'total paid: {total_paid:,.2f}')


''' 练习1.10 '''

# while principal > 0:
#     months = months + 1

#     if months <=12:
#         current_payment = payment + 1000
#     else:
#         current_payment = payment
#     principal = principal * (1+rate/12) - current_payment
#     total_paid += current_payment
#     print(months,round(total_paid,2),round(principal,2))


# print("months",months)
# print("total_paid", round(total_paid,2))
# print(f'total paid: {total_paid:,.2f}')

''' 练习1.11 '''

while principal > 0:
    months = months + 1

    if months <=12:
        # 本月计划支付金额
        current_payment = payment + 1000
    else:
        current_payment = payment
    # 当月利息
    principal = principal * (1+rate/12) 
    # 防止超额付款
    if current_payment > principal:
        current_payment = principal
    # 更新本金和累积金额
    principal -= current_payment
    total_paid += current_payment
    print(months,round(total_paid,2),round(principal,2))


print("months",months)
print("total_paid", round(total_paid,2))
print(f'total paid: {total_paid:,.2f}')