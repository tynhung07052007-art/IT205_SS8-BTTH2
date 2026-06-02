# Phân tích và Thiết kế giải pháp
# Input
# Tên shop (string)
# Tên sản phẩm (string)
# Mô tả sản phẩm (string)
# Danh mục sản phẩm (string)
# Danh sách từ khóa tìm kiếm (string, cách nhau bởi dấu phẩy)
# Mã giảm giá (string)
# Từ khóa tìm kiếm và thay thế (string)

# Output
# Báo cáo thống kê sản phẩm (chuẩn hóa, độ dài mô tả, số lượng từ khóa…)
# Tên shop chuẩn hóa
# Kiểm tra mã giảm giá hợp lệ (thông báo + thêm vào danh sách mã giảm giá)
# Mô tả sản phẩm sau khi tìm kiếm và thay thế từ khóa
# Thông báo thoát chương trình

# Giải pháp
# Sử dụng menu CLI với vòng lặp while True.
# Kiểm tra dữ liệu hợp lệ bằng strip(), len(), isalpha(), isalnum(), regex.
# Xử lý chuỗi với các phương thức:
# strip(), title(), lower(), upper(), split(), replace()
# Quản lý danh sách từ khóa bằng list và split(',').
# Quản lý danh sách mã giảm giá bằng list.

# Edge cases:
# Shop rỗng → báo lỗi
# Mô tả rỗng → báo lỗi
# Lựa chọn menu không hợp lệ → yêu cầu nhập lại
# Lựa chọn không phải số → báo lỗi

# Pseudocode
# while True:
#     in ra menu
#     nhập lựa chọn
    
#     nếu lựa chọn == 1:
#         nhập dữ liệu sản phẩm
#         kiểm tra hợp lệ
#         xử lý & in báo cáo
    
#     nếu lựa chọn == 2:
#         nhập tên shop
#         chuẩn hóa: strip, lower, thay khoảng trắng bằng '-', thêm tiền tố shop-
    
#     nếu lựa chọn == 3:
#         nhập mã giảm giá
#         kiểm tra theo quy tắc
#         nếu hợp lệ → thêm vào danh sách
    
#     nếu lựa chọn == 4:
#         nhập từ khóa tìm, từ khóa thay thế
#         kiểm tra tồn tại trong mô tả
#         nếu có → thay thế, đếm số lần
#         nếu không → báo không tìm thấy
    
#     nếu lựa chọn == 5:
#         in "Thoát chương trình"
#         break
    
#     nếu lựa chọn không hợp lệ:
#         báo lỗi và yêu cầu nhập lại
import re

# Danh sách mã giảm giá toàn cục
discount_codes = []

while True:
    print("\n===== MENU =====")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn (1-5): ")

    # Kiểm tra lựa chọn có phải số không
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại.")
        continue

    choice = int(choice)

    if choice == 1:
        shop_name = input("Nhập tên shop: ").strip()
        if not shop_name:
            print("Tên shop không được bỏ trống")
            continue

        product_name = input("Nhập tên sản phẩm: ").strip()
        description = input("Nhập mô tả sản phẩm: ").strip()
        if not description:
            print("Mô tả sản phẩm không được rỗng")
            continue

        category = input("Nhập danh mục sản phẩm: ").strip().lower()
        keywords_input = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")
        keywords = [k.strip() for k in keywords_input.split(",") if k.strip()]

        print("\n--- Báo cáo thống kê ---")
        print("Tên shop:", shop_name)
        print("Tên sản phẩm:", product_name.title())
        print("Mô tả sản phẩm:", description)
        print("Độ dài mô tả:", len(description))
        print("Danh mục sản phẩm:", category)
        print("Danh sách từ khóa:", keywords)
        print("Số lượng từ khóa:", len(keywords))
        print("Mô tả chữ thường:", description.lower())
        print("Mô tả chữ hoa:", description.upper())

    elif choice == 2:
        shop_name = input("Nhập tên shop: ").strip()
        if not shop_name:
            print("Tên shop không được bỏ trống")
            continue
        normalized = shop_name.lower().replace(" ", "-")
        if not normalized.startswith("shop-"):
            normalized = "shop-" + normalized
        print("Tên shop ban đầu:", shop_name)
        print("Tên shop chuẩn hóa:", normalized)

    elif choice == 3:
        code = input("Nhập mã giảm giá: ").strip()
        if not code:
            print("Mã giảm giá không được rỗng")
            continue
        if " " in code:
            print("Mã giảm giá không được chứa khoảng trắng")
            continue
        if len(code) < 6 or len(code) > 12:
            print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
            continue
        if not code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
            continue
        if not code.isupper():
            print("Mã giảm giá phải viết hoa toàn bộ")
            continue
        if not code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")
            continue

        print("Mã giảm giá hợp lệ")
        discount_codes.append(code)
        print("Danh sách mã giảm giá hiện tại:", discount_codes)

    elif choice == 4:
        description = input("Nhập mô tả sản phẩm: ").strip()
        if not description:
            print("Mô tả sản phẩm không được rỗng")
            continue

        keyword_find = input("Nhập từ khóa cần tìm: ")
        keyword_replace = input("Nhập từ khóa thay thế: ")

        count = description.count(keyword_find)
        if count > 0:
            new_description = description.replace(keyword_find, keyword_replace)
            print("Số lần xuất hiện của từ khóa:", count)
            print("Mô tả sau khi thay thế:", new_description)
        else:
            print("Không tìm thấy từ khóa trong mô tả")

    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại.")
