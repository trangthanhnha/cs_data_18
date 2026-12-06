day_so = [9,19,32,45,56,77]  # có 6 phần tử trong danh sach dãy số

# cach 1. ---> là duyệt qua từng phần tư trong mảng và in ra (chạy qua vị trí)
# for i in range (6): 
#     print (day_so [i]) #số nằm trong ngoặc vuông là vị trí phần tử


# # cách 2.  --> lấy thẳng giá trị (duyêt qua phần tử)
# for so in day_so:
#     print (so) 
    
# so_chan = 0
# #cách 3 (lấy luôn phần tử và vị trí)
# # bài toán là so có bao nhiêu số chẵn
# for i, so in enumerate(day_so): 
#     if day_so[i] % 2 == 0:
#         so_chan += 1
# print (so_chan)


loai_so = []
#cách 3 (lấy luôn phần tử và vị trí)
# bài toán là so có bao nhiêu số chẵn
for i, so in enumerate(day_so): 
    if so % 2 == 0:
        loai_so.insert (i,"Số chẵn")
    else:
        loai_so.insert (i, "số lẻ")
        
print (f"Dãy số: {day_so}")
print (f"Loại số: {loai_so}")








# thao tác máy tính
# tab & shift tab
#command / 