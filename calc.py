import sys
if sys.stdout.encoding != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")


class MayTinh:
    """Máy tính đơn giản: cộng, trừ, nhân và chia."""

    def cong(self, a, b):
        return a + b

    def tru(self, a, b):
        return a - b

    def nhan(self, a, b):
        return a * b

    def chia(self, a, b):
        return a / b


def chay(argv):
    may_tinh = MayTinh()

    if len(argv) >= 2 and argv[1] == "--version":
        print("calc 1.0.0")
        return 0

    if len(argv) != 4:
        print("Cách dùng: python calc.py [--version] | add|subtract|multiply|divide A B")
        return 1

    phep_tinh, a, b = argv[1], float(argv[2]), float(argv[3])
    if phep_tinh == "add":
        print(may_tinh.cong(a, b))
    elif phep_tinh == "subtract":
        print(may_tinh.tru(a, b))
    elif phep_tinh == "multiply":
        print(may_tinh.nhan(a, b))
    elif phep_tinh == "divide":
        try:
            print(may_tinh.chia(a, b))
        except ZeroDivisionError:
            print("Lỗi: Không thể chia cho 0")
            return 1
    else:
        print("Phép tính không hỗ trợ")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(chay(sys.argv))
