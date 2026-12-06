danh_sach_diem_so = [9,8,0,8]
print(f"Danh sách ban đầu: {danh_sach_diem_so}")
       

#xoá toàn bộ số 8
danh_sach_diem_so.remove(8) #--> [9,0,8]
danh_sach_new = danh_sach_diem_so.copy () #--> [9,0,8].  ----> cẩn phải để thêm copy thì mới tạo ra memory mới, nếu ko có copy thì chỉ là tạo ra dịa chỉ mới trỏ về memory hiện tai
print(f"Danh sách sau khi xoá 8 lần 1: {danh_sach_new}")


danh_sach_diem_so.remove(8) #-->danh_sach_new = [9,8]
# --> danh_sach_diem_so => [9,0,8]
print (f"Danh sách sau khi xoá 8 lần 2: {danh_sach_diem_so}")
print (f"Danh sách new: {danh_sach_new}")



# danh_sach_diem_so.remove(8)
# print (f"Danh sách sau khi xoá 8 lần 3: {danh_sach_diem_so}")  #hệ thống sẽ báo lỗi vì xoá giá trị không có trong list

# truy câp phần tử. tại vị trí bất ký
danh_sach_diem_so = [9,8,0,8]

#cap nhap
danh_sach_diem_so [1]=7
print(f"Danh sach điềm số sau khi cập nhật vi trí số 1 thành 7: {danh_sach_diem_so}")
