raw_logs = []
processed_logs = []

def if_vain():
    if (len(raw_logs) == 0):
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return False
    else:
        return True

def filter_logs():
    print("--- NẠP DỮ LIỆU LOG ---")
    logs_input = input("Nhập chuỗi log thô (cách nhau bởi dấu '; '): ")
    detached_logs_input = logs_input.split("; ")

    conversion = str.maketrans("", "", "`~!@#$%^&*()_+-=}{[]|,.<>?\\/")

    for i in range(len(detached_logs_input)):
        raw_logs.append(detached_logs_input[i].translate(conversion))

    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def filter_serious_logs():
    if not if_vain(raw_logs):
        return

    print("--- LỌC CẢNH BÁO ---")
    global processed_logs
    processed_logs = [
        log for log in raw_logs if "ERROR" in log.upper() or "CRITICAL" in log.upper()
    ]

    if len(processed_logs) > 0:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for i in range (len(processed_logs)):
            print(f"- {processed_logs[i]}")

def hidden_ip():
    if not if_vain(raw_logs):
        return

    print("--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:")
    for i in range(len(processed_logs)):
        words = processed_logs[i].split(" ")
        for j in range(len(words)):
            if "." in words[j]:
                detached = words[j].split(".")
                detached[2] = "*"
                detached[3] = "*"

                words[j] = ".".join(detached)

            final_log = " ".join(words)
            print(f"{i+1}. {final_log}")

while True:
    choice = input("""
============= SECURITY LOG ANALYZER =============
1. Nhập và làm sạch dữ liệu Log thô
2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)
3. Mã hóa địa chỉ IP (Masking)
4. Đóng hệ thống
=================================================
Chọn chức năng (1-4): """)

    match choice:
        case "1":
            filter_logs()
        case "2":
            filter_serious_logs()
        case "3":
            hidden_ip()
        case "4":
            print("Thoát chương trình...")
            break
        case _:
            print("Vui lòng nhập các lựa chọn")