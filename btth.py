branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    print('\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====')
    print('1. Hiển thị báo cáo doanh thu tổng hợp')
    print('2. Thống kê chi nhánh Cao nhất / Thấp nhất')
    print('3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)')
    print('4. Thoát chương trình')
    print('================================================')

    choice = input('Nhập lựa chọn của bạn (1-4): ').strip()
    print()

    if choice not in ["1", "2", "3", "4"]:
        print('[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!')
        continue

    if choice == "1":
        print(f"{'STT':<5}{'Tên Chi Nhánh':<25}{'Doanh Thu (VNĐ)':<20}{'Trạng Thái':<15}")
        print("-" * 65)
        for i in range(len(branch_names)):
            name = branch_names[i]
            revenue = daily_revenues[i]
            status = "Đạt" if target_achieved[i] else "Không Đạt"
            print(f"{i+1:<5}{name:<25}{revenue:<20,}{status:<15}")
        print("-" * 65)
        print(f"Tổng doanh thu toàn hệ thống: {sum(daily_revenues):,} VNĐ")

    elif choice == "2":
        max_revenue = daily_revenues[0]
        max_index = 0

        min_revenue = daily_revenues[0]
        min_index = 0

        for i in range(1, len(daily_revenues)):
            # Tìm doanh thu cao nhất
            if daily_revenues[i] > max_revenue:
                max_revenue = daily_revenues[i]
                max_index = i 
            
            # Tìm doanh thu thấp nhất
            if daily_revenues[i] < min_revenue:
                min_revenue = daily_revenues[i]
                min_index = i  

        max_branch = branch_names[max_index]
        min_branch = branch_names[min_index]

        print("===== THỐNG KÊ DOANH THU CAO/THẤP NHẤT =====")
        print(f"Chi nhánh cao nhất: {max_branch} ({max_revenue:,} VNĐ)")
        print(f"Chi nhánh thấp nhất: {min_branch} ({min_revenue:,} VNĐ)")

    elif choice == "3":
        failed_branches = []
        for i in range(len(target_achieved)):
            if not target_achieved[i]:
                failed_branches.append(branch_names[i])
        print("===== DANH SÁCH CƠ SỞ KÉM (KHÔNG ĐẠT CHỈ TIÊU) =====")
        print(failed_branches)

    elif choice == "4":
        print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break