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

    def luy_thua(self, a, b):
        return a ** b


def chay(argv):
    may_tinh = MayTinh()

    if len(argv) >= 2 and argv[1] == "--version":
        print("calc 1.0.0")
        return 0

    if len(argv) != 4:
        print("Cách dùng: python calc.py [--version] | add|subtract|multiply|divide|power A B")
        return 1

    phep_tinh, a, b = argv[1], float(argv[2]), float(argv[3])
    cac_phep_tinh = {
        "add": may_tinh.cong,
        "subtract": may_tinh.tru,
        "multiply": may_tinh.nhan,
        "divide": may_tinh.chia,
        "power": may_tinh.luy_thua,
    }

    if phep_tinh not in cac_phep_tinh:
        print("Phép tính không hỗ trợ")
        return 1

    try:
        print(cac_phep_tinh[phep_tinh](a, b))
    except ZeroDivisionError:
        print("Lỗi: Không thể chia cho 0")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(chay(sys.argv))
