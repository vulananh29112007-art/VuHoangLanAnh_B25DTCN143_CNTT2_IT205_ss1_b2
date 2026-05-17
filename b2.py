print (" -- HỆ THỐNG NHẬP CHỈ SỐ SINH TỔN --- ")
name_patient = input ("Nhập tên bệnh nhân : ")
# weight = input ("Nhập cân nặng bệnh nhân : ")
# sai vì chưa ép kiểu
weight = float(input ("Nhập cân nặng bệnh nhân : "))

print ("- KIỂM TRA DỮ LIỆU LƯU TRỮ --- ")
print ("Bệnh nhân : " , name_patient)
print ("Cân nặng dã nhập : " , weight)

# Trưởng nhóm IT viết thêm dòng này để kiểm tra dữ Liệu của cân nặng
print ("CẢNH BÁO - Kiểu dữ liệu dang lưu là : ", type(weight))

