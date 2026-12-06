#kết nối dến fb tới khi connection = truc ==> cho vào
saved_username = 'Cybersoft'
current_username = 'Cybersoft'

# Vòng lặp thường bắt đầu với 4 yếu tố
# 1. Giá trị điều kiện (biến điều kiện)
connection  = True
current_connection = False
# 2.Biểu thức điều kiện chứa giá trị (so sánh) (biểu thức so sánh).  --> điểm chung của vòng lặp là giống if else , là phải đi so sánh
while current_connection != connection:

# 3. Khối lệnh (đoạn code) thực thi (code thực thi)
    print ("Đang kết nối")
# 4. Phép tính làm thay đổi giá trị điều kiện.  (phép tính làm thay đổi (1)
    if saved_username == current_username: 
        current_connection = True
        

print ("kết nối thành công")

