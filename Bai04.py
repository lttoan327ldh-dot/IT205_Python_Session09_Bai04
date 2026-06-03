# Danh sách đơn hàng ban đầu
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    main_choice = input("Nhập lựa chọn: ").strip()

    # Hiển thị danh sách
    if main_choice == "1":
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")

    # Menu cập nhật
    elif main_choice == "2":

        while True:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")

            sub_choice = input("Nhập lựa chọn: ").strip()

            # Thêm đơn hàng
            if sub_choice == "1":
                order_code = input("Nhập mã đơn hàng: ").strip().upper()
                order_status = input("Nhập trạng thái: ").strip().upper()

                new_order = f"{order_code} - {order_status}"

                order_list.append(new_order)

                print("Thêm đơn hàng thành công!")

            # Sửa đơn hàng
            elif sub_choice == "2":
                position = input("Nhập vị trí cần sửa: ").strip()

                if not position.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                position = int(position)
                index = position - 1

                if 0 <= index < len(order_list):

                    order_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                    order_status = input("Nhập trạng thái mới: ").strip().upper()

                    updated_order = f"{order_code} - {order_status}"

                    order_list[index] = updated_order

                    print("Cập nhật thành công!")

                else:
                    print("Không tồn tại đơn hàng ở vị trí này!")

            # Xóa đơn hàng
            elif sub_choice == "3":
                position = input("Nhập vị trí cần xóa: ").strip()

                if not position.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                position = int(position)
                index = position - 1

                if 0 <= index < len(order_list):

                    deleted_order = order_list.pop(index)

                    print("Đã xóa:", deleted_order)

                else:
                    print("Không tồn tại đơn hàng ở vị trí này!")

            # Quay lại menu chính
            elif sub_choice == "4":
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

    # Thống kê
    elif main_choice == "3":

        pending = 0
        delivering = 0
        completed = 0
        cancelled = 0

        for order in order_list:

            parts = order.split(" - ")
            status = parts[1]

            if status == "PENDING":
                pending += 1

            elif status == "DELIVERING":
                delivering += 1

            elif status == "COMPLETED":
                completed += 1

            elif status == "CANCELLED":
                cancelled += 1

        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print("PENDING:", pending)
        print("DELIVERING:", delivering)
        print("COMPLETED:", completed)
        print("CANCELLED:", cancelled)
        print("Tổng số đơn hàng:", len(order_list))

    # Thoát chương trình
    elif main_choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")