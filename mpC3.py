total_box_valid = 0
total_product = 0
total_box = int(input("Nhập số lượng thùng hàng"))
for i in range(1, total_box + 1):
    print("Thùng  ", i)
    product = int(input("Nhập số lượng đơn hàng"))
    if product < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này")
        continue
    elif product == 0:
        print("Kết thúc quá trình nhập")
        break
    else:
        total_box_valid += 1
        total_product += product
print("Tổng số thùng hàng hợp lệ là:", total_box_valid)
print("Tổng số sản phẩm thu được là:", total_product)