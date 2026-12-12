import unittest
from calc import MayTinh, chay


class TestMayTinh(unittest.TestCase):
    def setUp(self):
        self.may_tinh = MayTinh()

    def test_cong(self):
        self.assertEqual(self.may_tinh.cong(2, 3), 5)

    def test_tru(self):
        self.assertEqual(self.may_tinh.tru(5, 3), 2)

    def test_nhan(self):
        self.assertEqual(self.may_tinh.nhan(4, 3), 12)

    def test_chia(self):
        self.assertEqual(self.may_tinh.chia(6, 3), 2)

    def test_chia_cho_khong_bao_loi(self):
        with self.assertRaises(ZeroDivisionError):
            self.may_tinh.chia(6, 0)

    def test_luy_thua(self):
        self.assertEqual(self.may_tinh.luy_thua(2, 3), 8)

    def test_can_bac_hai(self):
        self.assertEqual(self.may_tinh.can_bac_hai(9), 3)

    def test_can_bac_hai_am_bao_loi(self):
        with self.assertRaises(ValueError):
            self.may_tinh.can_bac_hai(-4)

    def test_chay_version(self):
        exit_code = chay(["calc.py", "--version"])
        self.assertEqual(exit_code, 0)

    def test_chay_subtract(self):
        exit_code = chay(["calc.py", "subtract", "5", "3"])
        self.assertEqual(exit_code, 0)

    def test_chay_multiply(self):
        exit_code = chay(["calc.py", "multiply", "4", "3"])
        self.assertEqual(exit_code, 0)

    def test_chay_chia_cho_khong(self):
        exit_code = chay(["calc.py", "divide", "10", "0"])
        self.assertEqual(exit_code, 1)

    def test_chay_power(self):
        exit_code = chay(["calc.py", "power", "2", "3"])
        self.assertEqual(exit_code, 0)

    def test_chay_sqrt(self):
        exit_code = chay(["calc.py", "sqrt", "9"])
        self.assertEqual(exit_code, 0)

    def test_chay_sqrt_am_bao_loi(self):
        exit_code = chay(["calc.py", "sqrt", "-4"])
        self.assertEqual(exit_code, 1)

    def test_chay_sqrt_dau_vao_khong_hop_le(self):
        exit_code = chay(["calc.py", "sqrt", "abc"])
        self.assertEqual(exit_code, 1)

    def test_trung_binh(self):
        self.assertEqual(self.may_tinh.trung_binh(2, 4, 6), 4)

    def test_trung_binh_danh_sach_rong_bao_loi(self):
        with self.assertRaises(ZeroDivisionError):
            self.may_tinh.trung_binh()

    def test_chay_average_dau_vao_khong_hop_le(self):
        exit_code = chay(["calc.py", "average", "a", "b"])
        self.assertEqual(exit_code, 1)

    def test_maximum(self):
        self.assertEqual(self.may_tinh.maximum(5, 3), 5)

    def test_chay_maximum(self):
        exit_code = chay(["calc.py", "maximum", "5", "3"])
        self.assertEqual(exit_code, 0)

    def test_chay_maximum_dau_vao_khong_hop_le(self):
        exit_code = chay(["calc.py", "maximum", "a", "b"])
        self.assertEqual(exit_code, 1)


if __name__ == "__main__":
    unittest.main()
