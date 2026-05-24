qty_laptop = 0
qty_phone = 0
qty_tablet = 0

while True:
    print("\n--- HỆ THỐNG QUẢN LÝ KHO SẢN PHẨM ---")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    print("-----------------------------------")
    
    lua_chon = input("Vui lòng chọn chức năng (1-5): ")
    
    if lua_chon == '1':
        print("\n--- BÁO CÁO TỒN KHO ---")
        print(f"Laptop ({qty_laptop}): ", end="")
        for i in range(qty_laptop):
            print("*", end="")
        print() 
        
        print(f"Điện thoại ({qty_phone}): ", end="")
        for i in range(qty_phone):
            print("*", end="")
        print() 
        
        print(f"Máy tính bảng ({qty_tablet}): ", end="")
        for i in range(qty_tablet):
            print("*", end="")
        print() 

    elif lua_chon == '2':
        print("\n--- NHẬP KHO ---")
        print("1 - Laptop | 2 - Điện thoại | 3 - Máy tính bảng")
        mat_hang = input("Chọn mặt hàng cần nhập (1/2/3): ")
        
        if mat_hang == '1' or mat_hang == '2' or mat_hang == '3':
            while True:
                so_luong = int(input("Nhập số lượng cần thêm: "))
                if so_luong < 0:
                    print("=> [LỖI] Số lượng không hợp lệ, vui lòng nhập lại!")
                else:
                    break 
            
            if mat_hang == '1':
                qty_laptop += so_luong
            elif mat_hang == '2':
                qty_phone += so_luong
            elif mat_hang == '3':
                qty_tablet += so_luong
                
            print("=> Cập nhật Nhập kho thành công!")
        else:
            print("=> [LỖI] Mã hàng không tồn tại!")

    elif lua_chon == '3':
        print("\n--- XUẤT KHO ---")
        print("1 - Laptop | 2 - Điện thoại | 3 - Máy tính bảng")
        mat_hang = input("Chọn mặt hàng cần xuất (1/2/3): ")
        
        if mat_hang == '1' or mat_hang == '2' or mat_hang == '3':
            while True:
                so_luong = int(input("Nhập số lượng cần xuất: "))
                if so_luong < 0:
                    print("=> [LỖI] Số lượng không hợp lệ, vui lòng nhập lại!")
                else:
                    break 
            
            if mat_hang == '1':
                if so_luong > qty_laptop:
                    print(f"=> [TỪ CHỐI] Không đủ hàng! Tồn kho hiện tại: {qty_laptop}")
                else:
                    qty_laptop -= so_luong
                    print("=> Cập nhật Xuất kho thành công!")
                    
            elif mat_hang == '2':
                if so_luong > qty_phone:
                    print(f"=> [TỪ CHỐI] Không đủ hàng! Tồn kho hiện tại: {qty_phone}")
                else:
                    qty_phone -= so_luong
                    print("=> Cập nhật Xuất kho thành công!")
                    
            elif mat_hang == '3':
                if so_luong > qty_tablet:
                    print(f"=> [TỪ CHỐI] Không đủ hàng! Tồn kho hiện tại: {qty_tablet}")
                else:
                    qty_tablet -= so_luong
                    print("=> Cập nhật Xuất kho thành công!")
        else:
            print("=> [LỖI] Mã hàng không tồn tại!")

    elif lua_chon == '4':
        print("\n--- CẢNH BÁO TỒN KHO ---")
        co_canh_bao = False 
        
        if qty_laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {qty_laptop} sản phẩm)")
            co_canh_bao = True
            
        if qty_phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn {qty_phone} sản phẩm)")
            co_canh_bao = True
            
        if qty_tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Máy tính bảng sắp hết (Chỉ còn {qty_tablet} sản phẩm)")
            co_canh_bao = True
            
        if not co_canh_bao:
            print("=> Tất cả các mặt hàng đều có số lượng an toàn (>= 10).")

    elif lua_chon == '5':
        print("\n=> Đã thoát chương trình. Chúc bạn một ngày tốt lành!")
        break 
        
    else:
        print("\n=> [LỖI] Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5!")