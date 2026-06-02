# ==========================
# Dữ liệu ban đầu
# ==========================

order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

# ==========================
# Hàm tìm đơn hàng
# ==========================

def find_order(order_code):
    """
    Trả về:
    index, code, status
    hoặc None nếu không tìm thấy
    """

    for index, order in enumerate(order_list):
        code, status = order.split(" - ")

        if code == order_code:
            return index, code, status

    return None


# ==========================
# Chương trình chính
# ==========================

while True:

    print("\n===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Gán tài xế cho đơn hàng")
    print("3. Cập nhật trạng thái giao hàng")
    print("4. Hủy đơn hàng")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    # ==================================
    # 1. Hiển thị danh sách
    # ==================================

    if choice == "1":

        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")

        else:
            print("\nDanh sách đơn hàng hiện tại:")

            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")

    # ==================================
    # 2. Gán tài xế
    # ==================================

    elif choice == "2":

        order_code = input(
            "Nhập mã đơn hàng cần gán tài xế: "
        ).strip().upper()

        result = find_order(order_code)

        if result is None:
            print("Không tìm thấy mã đơn hàng.")

        else:

            index, code, status = result

            if status == "PENDING":

                order_list[index] = (
                    f"{code} - ASSIGNED"
                )

                print(
                    f"Đã gán tài xế cho đơn hàng {code}."
                )

            else:
                print(
                    "Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý."
                )

    # ==================================
    # 3. Cập nhật trạng thái
    # ==================================

    elif choice == "3":

        order_code = input(
            "Nhập mã đơn hàng cần cập nhật: "
        ).strip().upper()

        result = find_order(order_code)

        if result is None:
            print("Không tìm thấy mã đơn hàng.")

        else:

            index, code, status = result

            if status == "PENDING":

                print(
                    "Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng."
                )

            elif status == "ASSIGNED":

                order_list[index] = (
                    f"{code} - DELIVERING"
                )

                print(
                    f"Đơn hàng {code} đã chuyển sang DELIVERING."
                )

            elif status == "DELIVERING":

                order_list[index] = (
                    f"{code} - COMPLETED"
                )

                print(
                    f"Đơn hàng {code} đã COMPLETED."
                )

            elif status == "COMPLETED":

                print(
                    "Đơn hàng đã hoàn tất, không thể cập nhật tiếp."
                )

            elif status == "CANCELLED":

                print(
                    "Đơn hàng đã bị hủy, không thể cập nhật."
                )

    # ==================================
    # 4. Hủy đơn hàng
    # ==================================

    elif choice == "4":

        order_code = input(
            "Nhập mã đơn hàng cần hủy: "
        ).strip().upper()

        result = find_order(order_code)

        if result is None:
            print("Không tìm thấy mã đơn hàng.")

        else:

            index, code, status = result

            if status in ["PENDING", "ASSIGNED"]:

                order_list[index] = (
                    f"{code} - CANCELLED"
                )

                print(
                    f"Đơn hàng {code} đã được hủy."
                )

            elif status == "DELIVERING":

                print(
                    "Đơn hàng đang được giao, không thể hủy."
                )

            elif status == "COMPLETED":

                print(
                    "Đơn hàng đã hoàn tất, không thể hủy."
                )

            elif status == "CANCELLED":

                print(
                    "Đơn hàng đã được hủy trước đó."
                )

    # ==================================
    # 5. Thoát
    # ==================================

    elif choice == "5":

        print("Thoát chương trình.")
        break

    # ==================================
    # Sai menu
    # ==================================

    else:

        print(
            "Lựa chọn không hợp lệ, vui lòng nhập lại!"
        )