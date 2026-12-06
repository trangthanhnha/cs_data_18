#input: điểm => ép kiểm dữ liệu float
# Output: Xếp loại học lực => string
#Quy trình:
# - Trường hợp: 
# 10 <= Điểm <=0
# Đúng: tiếp tuc so sánh để phân loại; Sai: Kết thục chương trình, yêu cầu nhập lại

# Điểm >= 9.0 => Đúng: 'Xuất sắc", Sai: => tiếp tục so sánh
# 8.0 <= Điểm < 9.0, Đúng => 
# 6.5 <= Điểm < 8.0, Đúng: " Giỏi", Sai: tiếp tuc so sánh
# 5.0 <= Điểm < 6.5, Đúng: "trung bình", sai: tiếp tục so sánh 
# Điểm <= 5.0 => "yếu" 

# lesson: ngoài phân rã các trường hợp thì phải cân nhắc là đưa trường hợp nào ưu tiên, có cần phải sắp xếp các trường hợp ưu tiên hay không

diem = float (input ("Nhập điểm số: "))

if diem > 10 or diem < 0:
    print ("Kết thúc chương trình, yêu cầu nhập lại")
   
elif diem >= 9.0:
    xep_loai = "Xuất sắc"
elif 8.0 <= diem < 9.0:
    xep_loai = "Giỏi"
elif 6.5 <= diem < 8.0:
    xep_loai = "Khá"
elif 5.0 <= diem < 6.5:
    xep_loai = "trung bình"
elif 5.0 <= diem:
   xep_loai = "yếu"
else:
    xep_loai = "Không xác định"

mess = f"Học sinh này đạt kết quả là {xep_loai}"

#gán biến vào format print: vd: gán thêm vụ Xếp loại. --> mess = f"Học sinh này đạt kết quả là {xep_loai}".  
# kiến thức về format print đã từng nhắc đến ở buổi 1: --> print(f"Xin chào anh/chị {ho_ten}, rất vui được gặp") với biến ho_ten đã được định nghĩa hoặc là biến phải input
if diem > 10 or diem < 0:
    print ("Kết thúc chương trình, yêu cầu nhập lại")
elif diem >= 9.0:
    print ("xuất sắc")
elif 8.0 <= diem < 9.0:
    print ("Giỏi")
elif 6.5 <= diem < 8.0:
    print ("Khá")
elif 5.0 <= diem < 6.5:
    print ("trung bình")
elif 5.0 <= diem:
    print ("yếu")

# trường hợp: bac_tieu_thu >= 0

# Nếu bac_tieu_thu >200, don_gia: 3000; khác: tiếp tục so sánh
# nếu 200 <= bac_tieu_thu <= 101, don_giá: 2500; khác: tiếp tục so sánh
# Nếu 51 <= bac_tieu_thu <= 100, don_gia: 2000, khác: tiếp tục so sánh
# Nếu 50 <= bac_tieu_thu <= 0, don_gia: 1800, khác: tiếp tục so sánh

# so_tien = so_tien + 18
# so_tien += 18
# if kwh <= 50:
#     so_tien += min(kwh, 50) * 1_800
# if 51 <= kwh <= 100:
#     so_tien += min(kwh - 50, 50) * 2_000
# if 101 <= kwh <= 200:
#     so_tien += min (kwh - 100, 100) * 2_500
# if

bac_tieu_thu = float (input ("Nhập bậc tiêu thụ = "))
so_tien = 0

# if bac_tieu_thu < 0:
#     print ("Gía trị đầu vào sai, vui lòng nhập lại")
# elif bac_tieu_thu > 200:
#     print (so_tien += min(bac_tieu_thu, 200)) * 2_500
# elif 200 <= bac_tieu_thu <= 101:
#     print (so_tien += min(bac_tieu_thu, 101)) * 2_000
# elif 51 <= bac_tieu_thu <= 100:
#     print (so_tien += min(bac_tieu_thu, 51)) * 1_800
# else 50 <= bac_tieu_thu <= 0:
#     so_tien += bac_tieu_thu * 1_800

mess = f"Số tiền phải trả: {so_tien}"
print(mess)




     

       
    







    