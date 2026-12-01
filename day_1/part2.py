from pathlib import Path
from collections import Counter
from math import prod
def content(fname):
    with open(fname, "r") as f:
        return list(map(int, f.read().splitlines()))

def main():
    cur_dir = Path(__file__).parent
    ids = content(cur_dir / "./input1.txt")
    counts = Counter(ids)
    answer = prod([id for id, _ in counts.most_common()[-3:]])
    print(answer)

    
    
if __name__ == "__main__":
    main()