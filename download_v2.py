import requests
from tqdm import tqdm

def download_file(url, output_path, chunk_size=1024*1024):
    """
    Tải file lớn từ URL bằng streaming (không load toàn bộ vào RAM).
    """
    response = requests.get(url, stream=True)
    response.raise_for_status()  # dừng nếu lỗi (404, 403,...)

    # Lấy dung lượng nếu có
    total_size = int(response.headers.get("content-length", 0))
    print(f"📦 Dung lượng file: {total_size / (1024*1024):.2f} MB")

    with open(output_path, "wb") as f, tqdm(
        total=total_size, unit="B", unit_scale=True, desc=output_path
    ) as pbar:
        for chunk in response.iter_content(chunk_size=chunk_size):
            if chunk:
                f.write(chunk)
                pbar.update(len(chunk))
    print("✅ Hoàn tất tải:", output_path)


if __name__ == "__main__":
    # 🧠 Thay link thật của bạn vào đây
    url = "https://drive.usercontent.google.com/download?id=1MbSXGQ_f9rWHIwekhE9W0UAsNna7Ruuz&export=download&confirm=t&uuid=17ae7eea-0447-4098-8af6-c0f9c8dddaab&at=AKSUxGN0h5JTpz7zH7YbA56U9pyI%3A1760089023880"
    output_path = "cross_dataset_v3.zip"

    download_file(url, output_path)

