import os

def count_lines(file_path, skip_empty=True, skip_comments=True):
    if not os.path.exists(file_path):
        raise FileNotFoundError("文件不存在")

    count = 0
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if skip_empty and s == "":
                continue
            if skip_comments and s.startswith("#"):
                continue
            count += 1
    return count

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("用法：python src/counter.py 文件名")
    else:
        lines = count_lines(sys.argv[1])
        print("有效行数：", lines)