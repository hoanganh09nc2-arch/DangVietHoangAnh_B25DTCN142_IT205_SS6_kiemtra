price = float(input("Nhập đơn giá"))
quantity = int(input("Nhập số lượng"))
total_price = price * quantity
amount_payable = 0
if total_price > 1000000:
    amount_payable = total_price * 0.9
else:
    amount_payable = total_price

print("Số tiền khách hàng phải thanh toán là:", amount_payable)

