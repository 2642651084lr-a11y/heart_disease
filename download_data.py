"""
心脏病数据集下载脚本
运行此脚本将数据集下载到本地 data 文件夹
"""

import urllib.request
import os

def download_dataset():
    # 数据集URL
    url = "https://raw.githubusercontent.com/kb22/Heart-Disease-Prediction/master/dataset.csv"

    # 创建data文件夹
    data_dir = os.path.join(os.path.dirname(__file__), "data")
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        print(f"创建文件夹: {data_dir}")

    # 下载文件
    file_path = os.path.join(data_dir, "heart.csv")

    print(f"正在下载数据集...")
    print(f"URL: {url}")

    try:
        urllib.request.urlretrieve(url, file_path)
        print(f"\n下载成功!")
        print(f"文件保存至: {file_path}")

        # 验证文件
        with open(file_path, 'r') as f:
            lines = f.readlines()
            print(f"数据行数: {len(lines)} (含表头)")
            print(f"\n前3行预览:")
            for line in lines[:3]:
                print(f"  {line.strip()}")

    except Exception as e:
        print(f"下载失败: {e}")
        return False

    return True

if __name__ == "__main__":
    print("=" * 50)
    print("心脏病数据集下载工具")
    print("=" * 50)

    success = download_dataset()

    print("\n" + "=" * 50)
    if success:
        print("完成! 现在可以运行 heart_disease_prediction.ipynb")
    else:
        print("下载失败，请检查网络连接")
    print("=" * 50)
