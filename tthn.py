# =========================================
# THỰC HÀNH I/O
# Nén file văn bản và khôi phục lại
# Hướng 2: Lưu vị trí xuất hiện của từ
# =========================================

from collections import defaultdict

# -----------------------------
# HÀM NÉN FILE
# -----------------------------
def compress_file(input_file, compressed_file):

    # Đọc nội dung file
    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    # Tách thành danh sách từ
    words = text.split()

    # Lưu vị trí xuất hiện
    word_positions = defaultdict(list)

    for index, word in enumerate(words):
        word_positions[word].append(index)

    # Ghi file nén
    with open(compressed_file, "w", encoding="utf-8") as f:

        # Tổng số từ
        f.write(str(len(words)) + "\n")

        # Ghi từng từ và vị trí
        for word, positions in word_positions.items():

            line = word + ":"

            for pos in positions:
                line += str(pos) + ","

            f.write(line[:-1] + "\n")

    print("Nén file thành công!")


# -----------------------------
# HÀM GIẢI NÉN FILE
# -----------------------------
def decompress_file(compressed_file, output_file):

    with open(compressed_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # Lấy tổng số từ
    total_words = int(lines[0].strip())

    # Tạo mảng rỗng
    result = [""] * total_words

    # Đọc dữ liệu nén
    for line in lines[1:]:

        word, positions = line.strip().split(":")

        positions = positions.split(",")

        for pos in positions:
            result[int(pos)] = word

    # Ghép thành văn bản
    text = " ".join(result)

    # Ghi file khôi phục
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(text)

    print("Giải nén thành công!")


# -----------------------------
# CHƯƠNG TRÌNH CHÍNH
# -----------------------------

compress_file("fileName.txt", "compressed.txt")

decompress_file("compressed.txt", "restore.txt")