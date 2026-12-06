# Làm lại tính năng đăng nhập cơ bản của Facebook

# usernama_duoc_luu,  pass_duoc_luu

# tất cả dữ liệu đưa vào  đếu là string, nên chỉ ép kiểu dữ liệu khi muốn nó hiểu khác string 

username_duoc_luu = "0949521462"
pass_duoc_luu = "Demo12345"
username = input("Nhập user name (SDT): ")
password = input("Nhập password: ")

# nếu username trùng với username được lưu thì "thành công", 
# nếu username trùng với userbam được lưu VÀ password KHÔNG trùng với password_duoc_luu thìngược lại thì "Sai password"
# nếu username KHÔNG trùng với username_duoc_luu VÀ password trùng với password_duoc_luu thì " Sai username"
if username == username_duoc_luu:
    print ("thành công")
elif username == username_duoc_luu and password != pass_duoc_luu:   # elif sử dụng cho các điều kiện xác định
    print ("Sai password")
elif username != username_duoc_luu and password == pass_duoc_luu:
    print ("Sai username")  
else:  # else sử dụng cho các điều kiện không xác định
    print ("thất bại, không rõ lý do")



