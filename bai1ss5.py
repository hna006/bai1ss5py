branch = int(input("Nhập số lượng chi nhánh:"))
month =3
revenues =[[0 for _ in range(month)] for _ in range(branch)] 
for branch in range(1,branch +1):
    for month in range(1,month +1):
        revenues[branch -1][month -1] =int(
            input(f"Nhập doanh thu Chi nhánh {branch},tháng {month}: ")
        )
print("---Kết quả---")
for branch in range(1,branch +1):
    for month in range(1,month +1):
        print(
            f"Chi nhánh {branch}, tháng {month}: {revenues[branch - 1][month - 1]} triệu đồng"
        )
