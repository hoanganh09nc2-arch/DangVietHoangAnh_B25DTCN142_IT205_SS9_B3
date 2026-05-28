order_list = ["GE001", "GE002", "GE003"]
while True:
    choice = int(input(f"""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
==================================================
                       
Nhập lựa chọn của bạn (1-4):
"""))
    match choice:
        case 4:
            print("Thoát chương trình !!")
            break
        case 1:
            print(f"""
Danh sách đơn hàng hiện tại:""")
            for i, product in enumerate(order_list):
                print(f"""
{i + 1}. {product}
""")
        
        case 2:
            new_product = input("Nhập mã đơn hàng mới: ").strip().upper()
            order_list.append(new_product)
            print("Thêm mã đơn hàng thành công")

        case 3:
            flag = 0
            delete_product = input("Nhập mã đơn hàng muốn xóa: ").strip().upper()
            for i in range(len(order_list)):
                if delete_product == order_list[i]:
                    order_list.remove(order_list[i])
                    flag += 1
                    print("Xóa mã đơn hàng thành công")
            if flag == 0:
                print("Không tìm thấy mã đơn hàng cần xóa")   
        
        case _:
            print("Lựa chọn không hợp lệ !!")