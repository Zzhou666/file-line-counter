import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))  # 把项目根目录加入路径

from src.counter import count_lines
# 后面是你的测试代码
from src.counter import count_lines

def test_count():
    with open("test.txt", "w", encoding="utf-8") as f:
        f.write("111\n\n# 注释\n222")

    assert count_lines("test.txt") == 2
    print("测试通过！")

if __name__ == "__main__":
    test_count()