qty_laptop = 0
qty_phone = 0
qty_tablet = 0 

while True :
    print("\n --- Menu ---- ")
    print("1.Xem báo cáo tồn kho")
    print("2.Nhập kho")
    print("3.Xuất kho")
    print("4.Cảnh báo hàng tồn kho thấp")
    print("0.Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1" :
        print("--Báo cáo tồn kho--")
        print(f"Laptop: {qty_laptop}")
        print(f"Phone: {qty_phone}")
        print(f"Tablet: {qty_tablet}")
    elif choice == "2" :
        print("---- Nhập kho ---- ")
        print("1.laptop")
        print("2.Phone")
        print("3.Tablet")
        
        product = input("Nhập mặt hàng nào: ")
        while True :
            so_luong = int(input("Nhập số lượng cần thêm: "))

            if so_luong < 0:
                print("Số lượng không hợp lệ ! vui lòng nhập lại")
                continue
            else :
                break
        if product == "1" :
            qty_laptop += so_luong
            print("Đã nhập laptop thành công")
        elif product == "2" :
            qty_phone += so_luong
            print("Đã nhập phone thành công")
        elif product == "3" :
            qty_tablet += so_luong
            print("Đã nhập tablet thành công")
        else :
            print("Mặt hàng không hợp lệ !")
        
    elif choice == "3":
        print("\n===== XUẤT KHO =====")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = input("Chọn mặt hàng: ")

        # Validation số lượng
        while True:
            quantity = int(input("Nhập số lượng cần xuất: "))

            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                continue
            else:
                break

        if product == "1":
            if quantity > laptop:
                print("Không đủ hàng!")
            else:
                laptop -= quantity
                print("Xuất Laptop thành công!")

        elif product == "2":
            if quantity > phone:
                print("Không đủ hàng!")
            else:
                phone -= quantity
                print("Xuất Phone thành công!")

        elif product == "3":
            if quantity > tablet:
                print("Không đủ hàng!")
            else:
                tablet -= quantity
                print("Xuất Tablet thành công!")

        else:
            print("Mặt hàng không hợp lệ!")

    # ==============================
    # 4. CẢNH BÁO TỒN KHO THẤP
    # ==============================
    elif choice == "4":
        print("\n===== CẢNH BÁO TỒN KHO =====")

        if laptop < 10:
            print(f"[CẢNH BÁO] Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")

        if phone < 10:
            print(f"[CẢNH BÁO] Phone sắp hết (Chỉ còn {phone} sản phẩm)")

        if tablet < 10:
            print(f"[CẢNH BÁO] Tablet sắp hết (Chỉ còn {tablet} sản phẩm)")

    # ==============================
    # 0. THOÁT
    # ==============================
    elif choice == "0":
        print("Thoát chương trình...")
        break

    # ==============================
    # LỰA CHỌN KHÔNG HỢP LỆ
    # ==============================
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")





