'''
- chi nhánh 1 vẫn là 83 học viên vì chi nhánh 1 là vòng for ngoài đầu tiên chạy nên vẫn đúng
- do biến total = 0 tạo ở  ngoài nên sau mỗi vòng for ngoài , biến total không đượ reset lại 
mà được cộng dồn với giá trị trước đó 
- chi nhánh 3 cũng như chi nhánh 2 , 240 là do cộng dồn cả của chi nhánh 1 và chi nhánh 2 (83 + 60 + 97)
'''
# code 
branch = int(input("Nhập số lượng chi nhánh : "))
ketqua = ""
class_count = int(input("Nhập số lớp học của mỗi chi nhánh : "))
for i in range(1,branch+1) : 
    total = 0 
    print(f"Chi nhánh : {i}")
    for j in range(1,class_count + 1):
        student = int(input(f"Nhập số học viên lớp {j} : "))
        total = total + student
    print()
    ketqua += (f"Chi nhánh {i} : {total} học viên\n")
print(ketqua)