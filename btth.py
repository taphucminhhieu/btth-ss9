branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False] 

while True:
    choice = input("""
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): 
""")


    branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
    daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
    target_achieved = [True, True, False, True, False] 

    if choice == "1":
        print("--Báo cáo doanh thu tổng hợp --")
        print(f"{'Tên cơ sở' :<31}| {'Doanh thu':<10} | {'Trạng thái':<10}")
        print('-'*60)
        for i,branch in enumerate(branch_names):
            print(f'{branch:<30} | {daily_revenues[i]:<10} | {'Đạt' if target_achieved[i] else 'Không đạt':<10}')
        print(f'=> Tổng doanh thu toàn vùng: {sum(daily_revenues)} VND')

    elif choice == "2":
        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)
        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)
        max_branch = branch_names[max_index]
        min_branch = branch_names[min_index]

        print(f'''----- THỐNG KÊ CƠ SỞ NỔI BẬT -----
    - Cơ sở có doanh thu CAO NHẤT: {max_branch} ({max_revenue})
    - Cơ sở có doanh thu THẤP NHẤT: {min_branch} ({min_revenue})''')

    elif choice == "3":
        failed_branches = []
        for i, target in enumerate(target_achieved):
            if not target:
                failed_branches.append(branch_names[i])

                print(f'''DANH SÁCH CƠ SỞ CẦN HỖ TRỢ CỨU ĐƯỢC
            {failed_branches}''')


    elif choice == "4":
        print('hệ thống ghi nhận dữ liệu hoàn tất . Tạm biệt !')
        break 
    else:
        print("lỗi lựa chọn ko hợp lệ ! vui lòng nhập lại từ 1 đến 4 ....")