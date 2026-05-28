# input: lựa chọn menu 1-5 kiểu str, Tên người gửi, SĐT, địa chỉ, ghi chú, Mã đơn hàng, từ tìm kiếm đều là kiểu str
# ouput: bảng thống kê, mã đơn đã chuẩn hóa, sđt đã ẩn, thông báo hợp lệ, không hợp lệ, ghi chú sau thay thế, số lần xuất hiện, thông báo thoát

# Đề xuất giải pháp
# Các phương thức xử lý chuỗi sử dụng
# strip() để xóa khoảng trắng đầu cuối
# title() để viết hoa chữ cái đầu
# lower() để chuyển chữ thường
# upper() để chuyển chữ hoa
# split() để tách chuỗi
# replace()	để thay thế chuỗi
# count() để đếm số lần xuất hiện
# startswith() để kiểm tra bắt đầu bằng ký tự
# isalnum()	để kiểm tra ký tự chữ/số

# luồng, các bước kèm code lun
# Khởi tạo các biến ban đầu để có thể hiện thông báo rỗng nếu chưa có dữ liệu
sender_phone = ""
receiver_phone = ""
note = ""

# while True để lập đến khi nào nhập đúng lựa chọn 1-5
while True:
    print('''
\n+==========================================================+
|         HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS  |
+==========================================================+
|  1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê        |
|  2. Chuẩn hóa mã đơn hàng                                |
|  3. Ẩn số điện thoại khách hàng                          |
|  4. Tìm kiếm và thay thế từ khóa trong ghi chú đơn hàng  |
|  5. Thoát chương trình                                   |
+==========================================================+''')
    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    match choice:
        case "1":
            while True:  # tiếp tục dùng để lặp đến khi nào nhập đúng tên ng gửi và các dữ liệu nhập khác
                sender_name = input("Nhập tên người gửi: ").strip().title()

                if sender_name == "":   # ktra rỗng, rỗng thì in thông báo
                    print("Tên người gửi không được bỏ trống")
                else:
                    break

            while True:
                sender_phone = input("Nhập SĐT người gửi: ").strip()

                if sender_phone == "":
                    print("SĐT người gửi không được bỏ trống")
                    continue

                if not sender_phone.isdigit():    # ktra chuỗi có đúng là toàn số ko
                    print("Số điện thoại không hợp lệ")
                    continue

                if len(sender_phone) != 10:   # độ dài khác 10 thì thông báo
                    print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
                    continue
                break

            while True:
                pickup_address = input("Nhập địa chỉ lấy hàng: ").strip()

                if pickup_address == "":
                    print("Địa chỉ lấy hàng không được bỏ trống")
                else:
                    break

            while True:
                receiver_name = input("Nhập tên người nhận: ").strip().title()

                if receiver_name == "":
                    print("Tên người nhận không được bỏ trống")
                else:
                    break

            while True:
                receiver_phone = input("Nhập SĐT người nhận: ").strip()

                if receiver_phone == "":
                    print("SĐT người nhận không được bỏ trống")
                    continue

                if not receiver_phone.isdigit():
                    print("Số điện thoại không hợp lệ")
                    continue

                if len(receiver_phone) != 10:
                    print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
                    continue
                break

            while True:
                delivery_address = input(
                    "Nhập địa chỉ giao hàng: "
                ).strip()

                if delivery_address == "":
                    print("Địa chỉ giao hàng không được bỏ trống")
                else:
                    break

            while True:
                note = input("Nhập ghi chú giao hàng: ").strip()

                if note == "":
                    print("Ghi chú giao hàng không được bỏ trống")
                else:
                    break

            pickup_address = " ".join(pickup_address.split())   # split để tách các từ ra rồi lại nối lại giúp địa chỉ chỉ cách nhau đúng 1 khoảng trắng thôi
            delivery_address = " ".join(delivery_address.split())

            lower_note = note.lower()
            upper_note = note.upper()
            words = note.split()

            # Hiển thị báo cáo
            print(f"Tên người gửi: {sender_name}")
            print(f"Tên người nhận: {receiver_name}")
            print(f"Địa chỉ lấy hàng: {pickup_address}")
            print(f"Địa chỉ giao hàng: {delivery_address}")
            print(f"Ghi chú giao hàng: {note}")
            print(f"Độ dài ghi chú: {len(note)} ký tự")
            print(f"Số lượng từ trong ghi chú: {len(words)}")
            print(f"Ghi chú giao hàng dạng chữ thường: {lower_note}")
            print(f"Ghi chú giao hàng dạng chữ hoa: {upper_note}")

        case "2":
            order_code = input("Nhập mã đơn hàng: ").strip()

            if order_code == "":  
                print("Mã đơn hàng không được bỏ trống")
                continue

            standardized_code = order_code.upper()    # tạo biến lưu tên đã chuẩn hóa
            standardized_code = standardized_code.replace(" ","-")   # thay các khoảng trắng bằng -

            if not standardized_code.startswith("GRAB-"):   # nếu mã đơn ko có chữ GRAB- ban đầu thì tự động thêm
                standardized_code = "GRAB-" + standardized_code

            print(f"Mã ban đầu: {order_code}")
            print(f"Mã đơn hàng chuẩn hóa: {standardized_code}")

        case "3":
            if sender_phone == "" or receiver_phone == "":  # nếu chọn case 3 trc case 1 thì in thống báo chưa có dữ liệu
                print("Chưa có dữ liệu số điện thoại")
                continue

            hidden_sender = sender_phone[:3] + "*****" + sender_phone[-2:]   # ẩn đi sdt dùng slizing :3 để chỉ hiển thị 3 số đầu và -2: để lấy 2 số cuối và + chuỗi * để thay các ký tự ở giữa bằng dấu *

            hidden_receiver = receiver_phone[:3] + "*****" + receiver_phone[-2:]

            print(f"SĐT người gửi: {hidden_sender}")
            print(f"SĐT người nhận: {hidden_receiver}")

        case "4":    # nếu chọn case 4 trc case 1 thì in thống báo chưa có dữ liệu
            if note == "":
                print("Chưa có ghi chú giao hàng để tìm kiếm")
                continue

            keyword = input("Nhập từ khóa cần tìm: ").strip()
            replace_keyword = input("Nhập từ khóa thay thế: ").strip()

            count = note.count(keyword)       # tạo biến đếm số lần key xuất hiện

            if count > 0:      # nếu > 0 nghĩa là tìm đc key thì sẽ thay thế
                note = note.replace(keyword, replace_keyword)

                print(f"Số lần xuất hiện của từ khóa: {count}")
                print(f"Ghi chú sau khi thay thế: {note}")

            else:  # nếu < 0 nghĩa là ko tìm đc thì in thông báo
                print("Không tìm thấy từ khóa trong ghi chú")

        case "5":  # thoát và break để dừng vòng lặp
            print("Thoát chương trình")
            break
        case _:   # xử lý khi nhập lựa chon ngoài 1-5
            print("Lựa chọn ko hợp lệ, vui lòng nhập lại")