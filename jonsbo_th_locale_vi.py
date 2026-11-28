# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Huy Pham
"""Vietnamese UI translations: {English source string: Vietnamese}. See jonsbo_th_i18n.py."""

TRANSLATIONS = {
    # ---- language setting
    "System default": "Theo hệ thống",
    "Language": "Ngôn ngữ",

    # ---- sensor categories and name prefixes (jonsbo_th_common.py)
    "Drives": "Ổ đĩa",
    "Disk": "Ổ đĩa",
    "Motherboard": "Bo mạch chủ",
    "Network": "Mạng",
    "Other": "Khác",

    # ---- temperature modes
    "Highest": "Cao nhất",
    "Average": "Trung bình",
    "Lowest": "Thấp nhất",

    # ---- settings window
    "Check for Updates…": "Kiểm tra cập nhật…",
    "About Jonsbo TH": "Giới thiệu Jonsbo TH",
    "Menu": "Menu",
    "Display": "Màn hình",
    "Temperature mode": "Chế độ nhiệt độ",
    "Computed from the sensors enabled below": "Tính từ các cảm biến được bật bên dưới",
    "Offset (°C)": "Bù nhiệt độ (°C)",
    "Added to the value before it is displayed": "Cộng thêm vào giá trị trước khi hiển thị",
    "Run in background": "Chạy nền",
    "Keep updating the cooler after this window is closed":
        "Tiếp tục cập nhật tản nhiệt sau khi đóng cửa sổ này",
    "Top-bar icon": "Biểu tượng khay hệ thống",
    "Click it to switch the mode or open this window": "Bấm vào để đổi chế độ hoặc mở cửa sổ này",
    "Not visible: the “Ubuntu AppIndicators” extension is off (or the screen is locked). "
    "Turn this switch off and on again to enable it.":
        "Không hiển thị: tiện ích “Ubuntu AppIndicators” đang tắt (hoặc màn hình đang khoá). "
        "Tắt rồi bật lại công tắc này để bật tiện ích.",
    "Show temperature next to icon": "Hiện nhiệt độ cạnh biểu tượng",
    "Sensors · {category}": "Cảm biến · {category}",
    "Could not save settings: {error}": "Không lưu được cài đặt: {error}",
    "systemctl failed": "systemctl bị lỗi",
    "Could not change the service: {error}": "Không thay đổi được dịch vụ: {error}",
    "Error": "Lỗi",
    "OK": "OK",

    # ---- status line
    "No permission to write to the display. Replug the cooler's USB cable or log out and back in.":
        "Không có quyền ghi vào màn hình. Hãy cắm lại cáp USB của tản nhiệt hoặc đăng xuất rồi đăng nhập lại.",
    "Background service error: {error}": "Lỗi dịch vụ chạy nền: {error}",
    "Showing on the cooler ({device}) · {mode}": "Đang hiển thị trên tản nhiệt ({device}) · {mode}",
    "Background service is not running; this is only a preview. "
    "Turn on “Run in background” to update the cooler.":
        "Dịch vụ chạy nền đang tắt, đây chỉ là bản xem trước. Bật “Chạy nền” để cập nhật tản nhiệt.",
    "No sensor selected.": "Chưa chọn cảm biến nào.",
    # errors reported by the background service (jonsbo-th-daemon)
    "Display not found (USB 5131:2007)": "Không tìm thấy màn hình (USB 5131:2007)",
    "Selected sensors could not be read": "Không đọc được các cảm biến đã chọn",

    # ---- updates
    "Unexpected error: {error}": "Lỗi không mong muốn: {error}",
    "Checking for updates…": "Đang kiểm tra cập nhật…",
    "Could not check for updates": "Không kiểm tra được bản cập nhật",
    "No release has been published yet.": "Chưa có bản phát hành nào.",
    "Jonsbo TH {version} is up to date.": "Jonsbo TH {version} đã là bản mới nhất.",
    "Version {new} is available. You have {current}.": "Đã có phiên bản {new}. Bạn đang dùng bản {current}.",
    "Later": "Để sau",
    "Open Release Page": "Mở trang phát hành",
    "Install": "Cài đặt",
    "This copy was not installed from the .deb package. Update it with "
    "git pull and ./install.sh, or install the .deb from the release page.":
        "Bản này không được cài từ gói .deb. Hãy cập nhật bằng git pull và ./install.sh, "
        "hoặc cài gói .deb từ trang phát hành.",
    "Update Available": "Có bản cập nhật",
    "Downloading {name}…": "Đang tải {name}…",
    "Update failed": "Cập nhật thất bại",
    "Could not start the installer: {error}": "Không chạy được trình cài đặt: {error}",
    "Update Installed": "Đã cài bản cập nhật",
    "Jonsbo TH {version} is installed and the background service was restarted. "
    "Restart this window to use the new version.":
        "Đã cài Jonsbo TH {version} và khởi động lại dịch vụ chạy nền. "
        "Hãy khởi động lại cửa sổ này để dùng phiên bản mới.",
    "Restart Now": "Khởi động lại ngay",
    "Update cancelled.": "Đã huỷ cập nhật.",
    "The installer exited with code {code}.": "Trình cài đặt kết thúc với mã lỗi {code}.",
    # jonsbo_th_update.py
    "GitHub rate limit reached, try again later.": "GitHub đang giới hạn số lần truy vấn, hãy thử lại sau.",
    "GitHub returned HTTP {code}.": "GitHub trả về lỗi HTTP {code}.",
    "Cannot reach GitHub: {reason}": "Không kết nối được GitHub: {reason}",
    "Unexpected response from GitHub.": "GitHub trả về phản hồi không hợp lệ.",
    "This release has no .deb package attached.": "Bản phát hành này không kèm gói .deb.",
    "Refusing to download from an unexpected address.": "Đã từ chối tải từ một địa chỉ lạ.",
    "Download failed: {reason}": "Tải xuống thất bại: {reason}",
    "Downloaded file does not match the published checksum.":
        "Tệp đã tải không khớp với mã kiểm tra (checksum) đã công bố.",

    # ---- About dialog
    "Shows temperatures on the Jonsbo TH-series AIO cooler display on Linux.":
        "Hiển thị nhiệt độ lên màn hình của tản nước AIO Jonsbo dòng TH trên Linux.",
    "Unofficial project, not affiliated with Jonsbo. The USB protocol was "
    "reverse-engineered by the community; use at your own risk. NO WARRANTY.":
        "Dự án không chính thức, không liên kết với Jonsbo. Giao thức USB do cộng đồng "
        "dịch ngược; bạn tự chịu rủi ro khi sử dụng. KHÔNG CÓ BẢO HÀNH.",
    "USB protocol": "Giao thức USB",
    "Trademarks": "Nhãn hiệu",
    "“Jonsbo” and product names are trademarks of their respective owners, "
    "used only to identify compatible hardware.":
        "“Jonsbo” và các tên sản phẩm là nhãn hiệu của chủ sở hữu tương ứng, "
        "chỉ được dùng để chỉ ra phần cứng tương thích.",

    # ---- tray menu
    "Open Jonsbo TH": "Mở Jonsbo TH",
    "Hide icon": "Ẩn biểu tượng",
    "No data": "Không có dữ liệu",
    "Error: {error}": "Lỗi: {error}",
    "Background service not running": "Dịch vụ chạy nền đang tắt",
}
