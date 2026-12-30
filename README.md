# Distributed Leader Election Simulator

## Thông tin sinh viên

- Họ và tên: Nguyễn Trung Hiếu
- MSSV: N23DCCN088

## Mục tiêu

Mô phỏng thuật toán Bully với năm tiến trình. Trace thể hiện các thông điệp ELECTION, OK và COORDINATOR; khi P5 gặp sự cố, P4 được bầu làm coordinator mới.

## Công nghệ

- Python 3.10 trở lên
- TCP-style socket pairs và JSON (thư viện chuẩn)

## Cài đặt

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Chạy

```powershell
python bully.py
```

## Kiểm thử

```powershell
python -m pytest -q
```
