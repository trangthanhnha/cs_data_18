#tên hàm: tong_tien_dien
#tham so: kwh
#thuat toán: tính theo nguyên tắc luỹ tiến
#kết quả trả về: tổng tiền điện


def tong_tien_dien (kwh):
    so_tien = 0
    if kwh >200:
        so_kwh_can_tinh = kwh - 200
        so_tien += so_kwh_can_tinh * 3_000
        kwh -= so_kwh_can_tinh
    if 101 <= kwh <= 200:
        so_kwh_can_tinh = kwh - 100
        so_tien += so_kwh_can_tinh * 2_500
        kwh -= so_kwh_can_tinh
    if 51 <= kwh <= 100:
        so_kwh_can_tinh = kwh - 50
        so_tien += so_kwh_can_tinh * 2_000 
        kwh -= so_kwh_can_tinh
    if 50 >= kwh >= 0:
     so_tien += kwh * 1_800
return so_tien


#tên hàm: cach_tinh_tien
#tham so: kwh, so_dien, don_gia
#thuat toán: tinh_so_kwh-can_tinh, cộng dồn vào số tiền
#kết quả trả về: kwh sau khi tính xong còn bao nhieu
# def cach_tinh_tien (kwh, so_dien_theo_bac, don_gia):
#     so_kwh_can_tinh = kwh - so_dien_theo_bac
#     tien = so_kwh_can_tinh * don_gia
#     kwh -= so_kwh_can_tinh
#  return kwh, tien 
   

def tong_tien_dien (kwh):
    so_tien = 0
    if kwh >200:
        kwh, tien =cach_tinh_tien (kwh, 200, 3_000)
        so_tien += tien
    if 101 <= kwh <= 200:
        kwh, tien =cach_tinh_tien (kwh, 100, 2_500)
        so_tien += tien
    if 51 <= kwh <= 100:
        kwh, tien =cach_tinh_tien (kwh, 50, 2_000)
        so_tien += tien
    if 50 >= kwh >= 0:
     so_tien += kwh * 1_800
return so_tien

def cach_tinh_tien (kwh, so_dien_theo_bac, don_gia):
    so_kwh_can_tinh = kwh - so_dien_theo_bac
    tien = so_kwh_can_tinh * don_gia
    kwh -= so_kwh_can_tinh
 return kwh, tien 