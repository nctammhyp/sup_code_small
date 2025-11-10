import os
import zipfile
import shutil

# ==== CONFIG ====
src_dir = "tmp_dataset"  # Nơi chứa các file zip
dst_dir = "tmp_dataset"  # Thư mục đích

# Tạo thư mục đích nếu chưa tồn tại
os.makedirs(dst_dir, exist_ok=True)

# Duyệt qua tất cả file zip trong src_dir
for file_name in os.listdir(src_dir):
    if file_name.endswith(".zip"):
        zip_path = os.path.join(src_dir, file_name)
        
        # Tên thư mục đích theo tên file zip (bỏ .zip)
        folder_name = os.path.splitext(file_name)[0]
        extract_dir = os.path.join(dst_dir, folder_name)

        # Tạo thư mục riêng cho mỗi file zip
        os.makedirs(extract_dir, exist_ok=True)

        # Giải nén trực tiếp vào thư mục đích
        print(f"Unzipping: {zip_path} -> {extract_dir}")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_dir)

print("Done! All files unzipped into structured folders.")

