import sys

def add(a, b):
    return a + b

def divide(a, b):
    return a / b

def main(argv):
    if len(argv) != 4:
        print("Cách dùng: python calc.py add|divide A B")
        return 1
    op, a, b = argv[1], float(argv[2]), float(argv[3])
    if op == "add":
        print(add(a, b))
    elif op == "divide":
        print(divide(a, b))
    else:
        print("Phép tính không hỗ trợ")
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
