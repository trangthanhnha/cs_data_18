# What: input - process - output
# Why: hệ thống hoá tư duy, giúp hiểu rõ quy trình các bước cần làm trước khi code -- tức là cần phải biết rõ quy trình của mình, cần phải biết mình đang làm gì, hiểu phần mình đang làm

# How: 
# VD: yêu cầu: Nhiêt độ (độ C); Kết quả mong đợi: Nhiêt độ (độ F)); Quy trình: F = độ C * 1,8 + 32. (công thức)



# Input: độ C (float)
do_c = float(input("Nnập độ C: "))

# Process: do_f = (do_c  81.8 + 32)
do_f = do_c * 1.8 + 32

# Output: độ F (float)
print(do_f)

print(do_c)


# nếu độ F lớn hơn 120 thì sẽ là "nóng", ngược lại thì "không nóng"
print("chạy trong mọi trường hợp")
if do_f > 120:
    print("Độ F: (do_f)"
    print("nóng")
else:
    print("không nóng")



