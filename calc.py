import math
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

    def can_bac_hai(self, a):
        """Tính căn bậc hai của a."""
        if a < 0:
            raise ValueError("Không thể tính căn bậc hai của số âm")
        return math.sqrt(a)

    def trung_binh(self, *so):
        """Tính trung bình cộng của các số."""
        return sum(so) / len(so)

    def maximum(self, a, b):
        """Trả về số lớn hơn giữa a và b."""
        return max(a, b)


CACH_DUNG = "Cách dùng: python calc.py [--version] | add|subtract|multiply|divide|power|maximum A B | sqrt A | average A B..."


def chay(argv):
    may_tinh = MayTinh()

    if len(argv) >= 2 and argv[1] == "--version":
        print("calc 1.0.0")
        return 0

    OPERATIONS = {
        "add": (may_tinh.cong, 2),
        "subtract": (may_tinh.tru, 2),
        "multiply": (may_tinh.nhan, 2),
        "divide": (may_tinh.chia, 2),
        "power": (may_tinh.luy_thua, 2),
        "sqrt": (may_tinh.can_bac_hai, 1),
        "average": (may_tinh.trung_binh, -1),
        "maximum": (may_tinh.maximum, 2),
    }

    if len(argv) < 2 or argv[1] not in OPERATIONS:
        print(CACH_DUNG)
        return 1

    ham, so_tham_so = OPERATIONS[argv[1]]

    if so_tham_so == -1:
        if len(argv) < 3:
            print("Cách dùng: python calc.py average A B...")
            return 1
    elif len(argv) != 2 + so_tham_so:
        print("Cách dùng: python calc.py sqrt A" if so_tham_so == 1 else CACH_DUNG)
        return 1

    try:
        cac_so = [float(x) for x in argv[2:]]
    except ValueError:
        print("Lỗi: Dữ liệu đầu vào không hợp lệ, phải là số")
        return 1

    try:
        print(ham(*cac_so))
    except ZeroDivisionError:
        print("Lỗi: Không thể chia cho 0")
        return 1
    except ValueError:
        print("Lỗi: Không thể tính căn bậc hai của số âm")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(chay(sys.argv))
