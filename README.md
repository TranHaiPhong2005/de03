\# Python Flask Users Management

Ứng dụng quản lý người dùng đơn giản sử dụng Python Flask và PostgreSQL. Ứng dụng hiển thị danh sách người dùng từ bảng `users(id, name)`.

\## 2. Chạy ứng dụng trên máy local



\### Bước 1: Clone project



```bash

git clone https://github.com/TranHaiPhong2005/de3.git

cd app-database

```

\### Bước 2: Tạo môi trường ảo

```bash

python -m venv venv

```

Windows:

```powershell

venv\\Scripts\\activate

```

\### Bước 3: Cài đặt thư viện

```bash

pip install -r requirements.txt

```



\### Bước 4: Cấu hình database



Tạo PostgreSQL database và thiết lập biến môi trường `DATABASE\_URL` chứa thông tin kết nối database.



PowerShell:



```powershell

$env:DATABASE\_URL="postgresql://username:password@localhost:5432/app\_database"

```



Thay `username`, `password` và tên database bằng thông tin PostgreSQL local của bạn.



\### Bước 5: Chạy ứng dụng



```bash

python app.py

```



Truy cập:



http://127.0.0.1:5000



\## 3. Deploy lên Render



1\. Push source code lên GitHub.

2\. Đăng nhập \[Render](https://render.com/).

3\. Tạo PostgreSQL Database.

4\. Tạo Web Service và kết nối repository GitHub.

5\. Cấu hình:



| Setting | Value |

|---|---|

| Runtime | Python 3 |

| Build Command | `pip install -r requirements.txt` |

| Start Command | `gunicorn app:app` |



6\. Trong Environment Variables, thêm:



| Key | Value |

|---|---|

| `DATABASE\_URL` | Internal Database URL của PostgreSQL trên Render |



7\. Nhấn Create Web Service và chờ deploy thành công.



Render có thể tự động deploy khi có commit mới trên nhánh được cấu hình.



\## 4. Cấu trúc dữ liệu



Bảng `users`:



| Column | Type |

|---|---|

| id | SERIAL PRIMARY KEY |

| name | VARCHAR(100) |



\## 5. Git workflow



\- `main`: nhánh chính.

\- `feature/add\_users`: nhánh phát triển chức năng.



Tạo Pull Request từ `feature/add\_users` vào `main` để xem xét và tích hợp thay đổi.



\## 6. Live Demo



https://app-database-zcek.onrender.com

