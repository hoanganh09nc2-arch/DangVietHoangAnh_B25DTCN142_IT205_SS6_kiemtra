true_pass = 123456
count = 0
while 1:
    password = int(input("Nhập mật khẩu: "))
    if password == 123456:
        print("Đăng nhập thành công")
        break
    else :
        print("Mật khẩu sai, vui lòng nhập lại")
        count += 1

    if count == 3:
        print("Nhập sai quá 3 lần. tài khoản đã bị khóa !!")
        break
    