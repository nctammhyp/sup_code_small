import os
import gdown

# Thư mục lưu dataset
dest_folder = "./tmp_dataset"
os.makedirs(dest_folder, exist_ok=True)

# Mapping: Google Drive ID -> Tên file zip mong muốn
file_mapping = {
    # Các file mới
    "1n_UjKQt4hvt98U2HHGcf3kcrvYVpuEq4": "leak.zip"
}

# Tải từng file
for file_id, filename in file_mapping.items():
    link = f"https://drive.google.com/uc?id={file_id}"
    output_path = os.path.join(dest_folder, filename)
    
    print(f"Downloading {filename} ...")
    gdown.download(link, output_path, quiet=False)

print("\n✅ Tải hoàn tất! Kiểm tra thư mục:", dest_folder)

