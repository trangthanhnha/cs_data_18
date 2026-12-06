# biến: float có bộ dung lượng để lưu - vd: bao nhiêu bit -> biến chỉ là ô để lưu 1 gía trị, còn danh sách- list: thì lưu nhiều giá trị
# biến: Lưu đươc 1 giá trị 
#list : là cấu trúc dữ liệu (data structure)
#list: lưu dc nhiều giá trị - có cùng kiểu dữ liệu (datatype) - tương tự như lưu các giá trị trong cùng 1 cột trong excel



diem_so = 9

# những thao tác có thể làm với list
# khởi tạo danh sách
# Human             1 2 3 4
# python.           0 1 2 3 -->tất cả các nguyên tắc đếm của các ngôn ngữ lập trình là bắt đầu từ số 0 ==> nguyên tắc của các ngôn ngữ = human - 1
danh_sach_diem_so = [9,8,0,8]

# muốn so sanh1 thì dùng format print
print (f"Danh sách ban đầu: {danh_sach_diem_so}")

# Thêm phần tử (vd: thêm số 10 vào cuối)
#danh_sach_diem_so.append (10)
#.append(): giá trị tự động thêm vào cuối
# print (f"Danh sách điềm số sau khi thêm 10 vào cuối: {danh_sach_diem_so}")

#cách 2: thêm số 10 vào đầu
# danh_sach_diem_so.insert(0,10)
# print (f"Danh sách điểm số sau khi thêm 10 vào đầu: {danh_sach_diem_so}")


#truy cập vào 1 phan tử bât kỳ bên trong list - là tìm vị trí của phần tử trong danh sách
vi_tri_so_3 = danh_sach_diem_so [2]
print(f"Giá tri tại vị trí số 3 trong danh sách: {vi_tri_so_3}")

      

#xoá phần tử
# danh_sach_diem_so.pop(0)

#.pop () xoá phần tử thông qua vị trí (vd: xoá số 0 thông qua vị trí - số 0 là ở vị trí số 2) -- tức là chỉ muốn xoá ví trí nào nhưng ko rõ giá trị là gì
# danh_sach_diem_so.pop (2).  - pop mà ko có vị trí: sẽ xoá 

# remnove () xoá phần tử thông qua chính giá trị của phần tử đó
danh_sach_diem_so.remove (0)
print (f"Danh sách sau khi xoá số 0 thông qua giá trí: {danh_sach_diem_so}")


