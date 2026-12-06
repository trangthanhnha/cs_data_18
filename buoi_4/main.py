# from functions import remove_and_return_list
# from danh_sach import danh_sach

# danh_sach_moi = remove_and_return_list (danh_sach, 9)
# print (danh_sach_moi)

# with open ("result.txt")


# #functions là tên file có chứa hàm remove_and_return_list

# from danh_sach import danh_sach,so_2, so_3

# ket_qua = tinh_tong_hai_so (so_2, so_3)
# print (ket_qua)


from danh_sach import DANH_SACH
from function import tong_hai_so


if __name__ == "__main__":
    print("Tổng hai số đầu:", tong_hai_so(DANH_SACH))        # 5 + 12 = 17
    print("Tổng số thứ 3 và 4:", tong_hai_so(DANH_SACH, 2, 3))  # 7 + 20 = 27
    
    