import os
import socket
from datetime import datetime, timezone, timedelta
from flask import Flask, render_template_string

app = Flask(__name__)

# Biến lưu trên RAM: Sẽ tự reset về 0 khi Container khởi động lại (Cold Start)
visit_count = 0

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cloud First App - {{ student_name }}</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: linear-gradient(135deg, #0f172a, #1e293b);
            color: #f8fafc;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
            padding: 16px;
        }
        .card {
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 16px;
            padding: 32px;
            max-width: 480px;
            width: 100%;
            box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.4);
        }
        .badge {
            display: inline-block;
            background: #10b98120;
            color: #34d399;
            border: 1px solid #10b98150;
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 13px;
            font-weight: 600;
            margin-bottom: 16px;
        }
        h1 { margin: 0 0 8px 0; font-size: 24px; color: #ffffff; }
        p.subtitle { color: #94a3b8; margin: 0 0 24px 0; font-size: 15px; }
        .metrics {
            background: #0f172a;
            border-radius: 12px;
            padding: 16px;
            display: grid;
            gap: 12px;
        }
        .metric-row {
            display: flex;
            justify-content: space-between;
            font-size: 14px;
            border-bottom: 1px solid #1e293b;
            padding-bottom: 8px;
        }
        .metric-row:last-child { border-bottom: none; padding-bottom: 0; }
        .label { color: #94a3b8; }
        .value { font-family: monospace; color: #38bdf8; font-weight: 600; }
        .footer { margin-top: 20px; font-size: 12px; color: #64748b; text-align: center; }
    </style>
</head>
<body>
    <div class="card">
        <div class="badge">● LIVE ON CLOUD</div>
        <h1>Xin chào, {{ student_name }}!</h1>
        <p class="subtitle">Ha ha ha - Ứng dụng đầu tiên của tôi .</p>
        
        <div class="metrics">
            <div class="metric-row">
                <span class="label">Container Hostname:</span>
                <span class="value">{{ hostname }}</span>
            </div>
            <div class="metric-row">
                <span class="label">Lượt truy cập (RAM):</span>
                <span class="value">{{ visits }} lượt</span>
            </div>
            <div class="metric-row">
                <span class="label">Giờ máy chủ (UTC+7):</span>
                <span class="value">{{ server_time }}</span>
            </div>
            <div class="metric-row">
                <span class="label">Trạng thái mạng:</span>
                <span class="value">HTTPS / Public</span>
            </div>
        </div>

        <div class="footer">
            Môn học: Điện toán Đám mây • Triển khai qua Render PaaS
        </div>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    global visit_count
    visit_count += 1
    
    # Đọc tên sinh viên từ biến môi trường của Render
    student_name = os.environ.get("STUDENT_NAME", "Kỹ sư Cloud Tương Lai")
    
    # Lấy mã định danh của container đang chạy ứng dụng
    hostname = socket.gethostname()
    
    # Lấy giờ hiện tại theo múi giờ Việt Nam (UTC+7)
    vn_tz = timezone(timedelta(hours=7))
    server_time = datetime.now(vn_tz).strftime("%H:%M:%S - %d/%m/%Y")
    
    # In log ra console để sinh viên quan sát trên tab Logs của Render
    print(f"[ACCESS LOG] Luot truy cap #{visit_count} boi {student_name} luc {server_time}")
    
    return render_template_string(
        HTML_TEMPLATE,
        student_name=student_name,
        hostname=hostname,
        visits=visit_count,
        server_time=server_time
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
