#code sao cho tiết kiệm, nhanh - ko quan trong code dài ngắn
# bài này tính luỹ tiến --> tức là phải hiểu nghiệp vụ trước khi làm

kwh = int(input("Nhập số Kwh: "))
so_tien = 0

# so_tien = so_tien + 18
# so_tien += 18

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

mess = f"Số tiền điện phải trả: {so_tien}"
print(mess)

