products = [
    {
        "id": "SP001",
        "name": "Chuot khong day Logitech",
        "price": 250000,
        "stock": 15,
        "safety_stock": 20,
        "total": 3750000,
        "status": "Cảnh báo"
    }
]

def classify_status(products_list, stock, safety_stock):
    if len(products_list) == 0:
        print("Hiện không có sản phẩm trong kho hàng để phân loại!")
        return
    
    if stock == 0:
        return "Hết hàng"
    elif stock > (3 * safety_stock):
        return "Quá tải"
    elif stock >= safety_stock:
        return "An toàn"
    else:
        return "Cảnh báo"

def display_products(products_list):
    if len(products_list) == 0:
        print("Danh sách kho hàng hiện đang trống!")
        return
    
    print("\n--- DANH SÁCH KHO HÀNG ---")
    print(f"{"Mã SP":<8} | {"Tên sản phẩm":<25} | {"Đơn giá vốn":<12} | {"Số lượng tồn":<12} | {"Định mức tối thiểu":<18} | {"Tổng giá trị tồn":<16} | {"Trạng thái tồn kho":<16}")
    print("="*130)
    for product in products_list:
        print(f"{product["id"]:<8} | {product["name"]:<25} | {product["price"]:<12} | {product["stock"]:<12} | {product["safety_stock"]:<18} | {product["total"]:<16} | {product["status"]:<16}")
    print("="*130)

def add_product(products_list):
    while True:
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        if not product_id:
            print("Mã sản phẩm không được để trống!")
            continue

        found = False
        for product in products_list:
            if product["id"] == product_id:
                found = True
                break

        if found:
            print("Mã sản phẩm đã tồn tại. Vui lòng nhập mã khác!")
            continue
        break

    while True:
        product_name = input("Nhập tên sản phẩm: ").strip()
        if not product_name:
            print("Tên sản phẩm không được để trống!")
            continue
        break

    while True:
        product_price_input = input("Nhập đơn giá vốn: ").strip()
        if not product_price_input.isdigit() or int(product_price_input) < 0:
            print("Đơn giá vốn phải là số lớn hơn hoặc bằng 0!")
            continue
        product_price = int(product_price_input)
        break

    while True:
        product_stock_input = input("Nhập số lượng tồn kho: ").strip()
        if not product_stock_input.isdigit() or int(product_stock_input) < 0:
            print("Số lượng tồn kho phải là số lớn hơn hoặc bằng 0!")
            continue
        product_stock = int(product_stock_input)
        break

    while True:
        safety_stock_input = input("Nhập định mức tối thiểu: ").strip()
        if not safety_stock_input.isdigit() or int(safety_stock_input) < 0:
            print("Định mức tối thiểu phải là số lớn hơn hoặc bằng 0!")
            continue
        safety_stock = int(safety_stock_input)
        break
    
    total = product_price * product_stock
    status = classify_status(products_list, total, safety_stock)

    new_product = {
        "id": product_id,
        "name": product_name,
        "price": product_price,
        "stock": product_stock,
        "safety_stock": safety_stock,
        "total": total,
        "status": status
    }
    products_list.append(new_product)
    print("Khai báo sản phẩm mới thành công!")

def update_stock_and_price(products_list):
    while True:
        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        if not product_id:
            print("Mã sản phẩm không được để trống!")
            continue

        found = None
        for product in products_list:
            if product["id"] == product_id:
                found = product
                break

        if found is None:
            print("Không tìm thấy mã sản phẩm!")
            continue
        break

    while True:
        new_product_price_input = input("Nhập đơn giá vốn mới: ").strip()
        if not new_product_price_input.isdigit() or int(new_product_price_input) < 0:
            print("Đơn giá vốn phải là số lớn hơn hoặc bằng 0!")
            continue
        new_product_price = int(new_product_price_input)
        break

    while True:
        new_product_stock_input = input("Nhập số lượng tồn kho mới: ").strip()
        if not new_product_stock_input.isdigit() or int(new_product_stock_input) < 0:
            print("Số lượng tồn kho phải là số lớn hơn hoặc bằng 0!")
            continue
        new_product_stock = int(new_product_stock_input)
        break

    while True:
        new_safety_stock_input = input("Nhập định mức tối thiểu mới: ").strip()
        if not new_safety_stock_input.isdigit() or int(new_safety_stock_input) < 0:
            print("Định mức tối thiểu phải là số lớn hơn hoặc bằng 0!")
            continue
        new_safety_stock = int(new_safety_stock_input)
        break

    new_total = new_product_price * new_product_stock
    new_status = classify_status(products_list, new_total, new_safety_stock)

    found["id"] = product_id
    found["price"] = new_product_price
    found["stock"] = new_product_stock
    found["safety_stock"] = new_safety_stock
    found["total"] = new_total
    found["status"] = new_status
    print("Cập nhật số lượng và giá vốn thành công!")

def delete_product(products_list):
    while True:
        product_id = input("Nhập mã sản phẩm muốn xóa: ").strip().upper()
        if not product_id:
            print("Mã sản phẩm không được để trống!")
            continue

        found = None
        for product in products_list:
            if product["id"] == product_id:
                found = product
                break

        if found is None:
            print("Không tìm thấy mã sản phẩm!")
            continue
        break

    delete_confirm = input("Bạn có chắc muốn xóa sản phẩm này khỏi danh mục không? (Y/N) ").strip().upper()
    if delete_confirm == "Y":
        products_list.remove(found)
        print("Xóa sản phẩm thành công!")
    else:
        print("Đã hủy thao tác xóa!")

def search_product(products_list):
    while True:
        print("\n--- TÌM KIẾM SẢN PHẨM ---")
        print("1. Tìm chính xác theo Mã SP")
        print("2. Tìm gần đúng theo Tên sản phẩm")
        print("3. Quay lại menu chính")
        sub_choice = input("Nhập lựa chọn tìm kiếm (1-3): ").strip()

        results = []
        if sub_choice == "1":
            while True:
                product_id = input("Nhập mã sản phẩm cần tìm: ").strip().upper()
                if not product_id:
                    print("Mã sản phẩm không được để trống!")
                    continue
                break

            for product in products_list:
                if product["id"].upper() == product_id:
                    results.append(product)
                break
            break
        elif sub_choice == "2":
            while True:
                product_name = input("Nhập tên sản phẩm cần tìm: ").strip()
                if not product_name:
                    print("Tên sản phẩm không được để trống!")
                    continue
                break

            for product in products_list:
                if product_name.lower() in product["name"].lower():
                    results.append(product)
            break
        elif sub_choice == "3":
            return
        else:
            print("Lựa chọn tìm kiếm không hợp lệ. Vui lòng nhập từ 1 đến 8!")

    if len(results) == 0:
        print("Không tìm thấy sản phẩm phù hợp!")
    else:
        print(f"Tìm thấy {len(results)} sản phẩm phù hợp:")
        display_products(results)

def statistics_status(products_list):
    if len(products_list) == 0:
        print("Hiện không có sản phẩm trong kho hàng để thống kê!")
        return
    
    count_out_of_stock = 0
    count_warning = 0
    count_safety = 0
    count_over_stock = 0

    for product in products_list:
        total = product["price"] * product["stock"]
        status = classify_status(products_list, total, product["safety_stock"])

        if status == "Hết hàng":
            count_out_of_stock += 1
        elif status == "Cảnh báo":
            count_warning += 1
        elif status == "An toàn":
            count_safety += 1
        else:
            count_over_stock += 1

    print(f"Số lượng mặt hàng thuộc nhóm Hết hàng: {count_out_of_stock}")
    print(f"Số lượng mặt hàng thuộc nhóm Cảnh báo: {count_warning}")
    print(f"Số lượng mặt hàng thuộc nhóm An toàn: {count_safety}")
    print(f"Số lượng mặt hàng thuộc nhóm Quá tải: {count_over_stock}")

def main():
    global stock, safety_stock
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO HÀNG ===")
        print("1. Hiển thị danh sách kho hàng")
        print("2. Khai báo sản phẩm mới")
        print("3. Cập nhật số lượng và giá vốn")
        print("4. Xóa sản phẩm khỏi danh mục")
        print("5. Tìm kiếm sản phẩm")
        print("6. Thống kê trạng thái kho hàng")
        print("7. Phân loại trạng thái tự động")
        print("8. Thoát chương trình")
        choice = input("Chọn chức năng (1-8): ").strip()

        if choice == "1":
            display_products(products)
        elif choice == "2":
            add_product(products)
        elif choice == "3":
            update_stock_and_price(products)
        elif choice == "4":
            delete_product(products)
        elif choice == "5":
            search_product(products)
        elif choice == "6":
            statistics_status(products)
        elif choice == "7":
            classify_status(products, stock, safety_stock)
        elif choice == "8":
            print("Cảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 8!")

main()