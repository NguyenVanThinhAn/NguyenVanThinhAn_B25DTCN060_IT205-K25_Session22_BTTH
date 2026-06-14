import logging
import unittest

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

devices_list = [
    {"id": "M01", "location": "Mechanical Shop A", "old_index": 1000.0, "new_index": 4500.0, "status": "Normal"},
    {"id": "M02", "location": "Assembly Line B", "old_index": 5000.0, "new_index": 12000.0, "status": "Normal"},
    {"id": "M03", "location": "Welding Area C", "old_index": 2000.0, "new_index": 2500.0, "status": "Overload"},
]

def get_device_index(devices, device_id):
    for i, device in enumerate(devices):
        if device["id"] == device_id:
            return i
    return -1

def show_devices(devices):
    logger.debug(f"Đang thực hiện truy vấn hiển thị cho {len(devices)} thiết bị.")
    if not devices:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print(f"{'MÃ THIẾT BỊ':<15} | {'VỊ TRÍ PHÂN XƯỞNG':<25} | {'CHỈ SỐ CŨ':>12} | {'CHỈ SỐ MỚI':>12} | {'TRẠNG THÁI':<10}")
    print("-" * 85)
    for device in devices:
        print(f"{device['id']:<15} | {device['location']:<25} | {device['old_index']:>12.1f} | {device['new_index']:>12.1f} | {device['status']:<10}")

def update_indices(devices):
    logger.debug("Bắt đầu tiến trình cập nhật chỉ số điện tiêu thụ.")
    device_id = input("Nhập mã thiết bị cần cập nhật chỉ số: ").strip().upper()
    if not device_id:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return

    idx = get_device_index(devices, device_id)
    if idx == -1:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return

    while True:
        try:
            old_val = float(input("Nhập chỉ số cũ: "))
            if old_val < 0:
                raise ValueError
            break
        except ValueError:
            logger.error("[Lỗi]: Kỹ thuật viên nhập sai định dạng số tại ô chỉ số điện")
            print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")

    while True:
        try:
            new_val = float(input("Nhập chỉ số mới: "))
            if new_val < 0:
                print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")
                continue
            if new_val < old_val:
                print("[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!")
                continue
            break
        except ValueError:
            logger.error("[Lỗi]: Kỹ thuật viên nhập sai định dạng số tại ô chỉ số điện")
            print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")

    devices[idx]["old_index"] = old_val
    devices[idx]["new_index"] = new_val
    logger.info(f"[Thành công]: Đã check-in số liệu cho thiết bị {device_id}")

def trigger_overload_alert(devices):
    logger.debug("Bắt đầu kiểm tra điều kiện kích hoạt trạng thái cảnh báo quá tải.")
    device_id = input("Nhập mã thiết bị cần kích hoạt cảnh báo: ").strip().upper()
    idx = get_device_index(devices, device_id)
    if idx == -1:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return

    device = devices[idx]
    consumption = device["new_index"] - device["old_index"]

    if consumption > 5000:
        if device["status"] == "Overload":
            print("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
        else:
            device["status"] = "Overload"
            logger.warning(f"[Cảnh báo]: Thiết bị {device_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!")
            print(f"[Thành công]: Thiết bị {device_id} đã được chuyển sang trạng thái OVERLOAD")
    else:
        print(f"Thiết bị {device_id} có mức tiêu thụ hiện tại ({consumption} kWh) nằm trong ngưỡng an toàn.")

def calculate_energy_financials(devices):
    logger.debug(f"Đang tính toán chi phí năng lượng cho {len(devices)} thiết bị")
    if not devices:
        return 0.0, 0.0, 0.0

    total_kwh = 0.0
    for device in devices:
        total_kwh += (device["new_index"] - device["old_index"])

    base_price = 3000
    total_cost_before_discount = total_kwh * base_price
    
    if total_kwh >= 50000:
        discount_percent = 3.0
    else:
        discount_percent = 0.0

    discount_amount = total_cost_before_discount * (discount_percent / 100)
    total_cost_after_discount = total_cost_before_discount - discount_amount

    return total_kwh, discount_percent, total_cost_after_discount

def main():
    while True:
        select = input("""
================ SMART ENERGY MONITOR ================
1. Xem danh sách thiết bị giám sát
2. Cập nhật chỉ số điện tiêu thụ (Check-in số liệu)
3. Kích hoạt trạng thái cảnh báo quá tải
4. Tính tổng lượng điện & Chi phí năng lượng
5. Thoát chương trình
Lựa chọn của bạn: """)
        
        match select:
            case "1":
                show_devices(devices_list)
            case "2":
                update_indices(devices_list)
            case "3":
                trigger_overload_alert(devices_list)
            case "4":
                total_kwh, discount, final_price = calculate_energy_financials(devices_list)
                print("\n================ KẾT QUẢ BÁO CÁO TÀI CHÍNH ================")
                print(f"Tổng điện năng tiêu thụ toàn nhà máy: {total_kwh:,.1f} kWh")
                print(f"Tỷ lệ chiết khấu áp dụng:            {discount}%")
                print(f"Tổng tiền điện sau chiết khấu:       {final_price:,.0f} VND")
                print("===========================================================")
            case "5":
                print("Hệ thống đóng. Đã thoát chương trình.")
                break
            case _:
                print("[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!")

class TestEnergyFinancials(unittest.TestCase):
    
    def test_empty_devices_list(self):
        result = calculate_energy_financials([])
        self.assertEqual(result, (0.0, 0.0, 0.0))

    def test_financials_with_discount(self):
        mock_devices = [
            {"id": "T01", "old_index": 0.0, "new_index": 50000.0}
        ]
        total_kwh, discount_percent, final_price = calculate_energy_financials(mock_devices)
        self.assertEqual(total_kwh, 50000.0)
        self.assertEqual(discount_percent, 3.0)
        self.assertEqual(final_price, 145500000.0)

    def test_financials_no_discount(self):
        mock_devices = [
            {"id": "T02", "old_index": 1000.0, "new_index": 6000.0}
        ]
        total_kwh, discount_percent, final_price = calculate_energy_financials(mock_devices)
        self.assertEqual(total_kwh, 5000.0)
        self.assertEqual(discount_percent, 0.0)
        self.assertEqual(final_price, 15000000.0)

if __name__ == "__main__":
    main()