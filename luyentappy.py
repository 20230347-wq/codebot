import sys
import io

# Giữ lại phần này để hỗ trợ hệ thống nếu cần
try:
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
except:
    pass

class CalculatorExercise:
    def __init__(self, a, b, c):
        # Khoi tao 3 bien: _a=16, _b=3, _c=5
        self._a = a
        self._b = b
        self._c = c

    def arithmetic_ops(self):
        print("--- 1. Toan tu so hoc ---")
        print(f"Cong (_a + _b): {self._a} + {self._b} = {self._a + self._b}")
        print(f"Tru (_a - _c): {self._a} - {self._c} = {self._a - self._c}")
        print(f"Nhan (_b * _c): {self._b} * {self._c} = {self._b * self._c}")
        print(f"Chia (_a / _b): {self._a} / {self._b} = {self._a / self._b:.2f}")
        print(f"Luy thua (_b ** _c): {self._b}^{self._c} = {self._b ** self._c}")
        print("-" * 35)

    def relational_ops(self):
        print("--- 2. Toan tu quan he ---")
        print(f"Lon hon (_a > _b): {self._a > self._b}")
        print(f"Nho hon (_b < _c): {self._b < self._c}")
        print(f"Bang (_a == 16): {self._a == 16}")
        print(f"Khac (_b != _c): {self._b != self._c}")
        print("-" * 35)

    def assignment_ops(self):
        print("--- 3. Toan tu gan ---")
        temp = self._a
        temp += self._b
        print(f"Cong gan (temp += _b): {temp}")
        temp *= self._b
        print(f"Nhan gan (temp *= _b): {temp}")
        temp /= self._c
        print(f"Chia gan (temp /= _c): {temp}")
        print("-" * 35)

    def logical_ops(self):
        print("--- 4. Toan tu logic ---")
        print(f"AND: {(self._a > 10) and (self._b < 5)}")
        print(f"OR: {(self._a < 10) or (self._b < 5)}")
        print(f"NOT: {not (self._a == self._b)}")
        print("-" * 35)

    def bitwise_ops(self):
        print("--- 5. Toan tu thao tac bit ---")
        print(f"Bitwise AND (_a & _b): {self._a & self._b}")
        print(f"Bitwise OR (_a | _b): {self._a | self._b}")
        print(f"Bitwise NOT (~_a): {~self._a}")
        print(f"Bitwise XOR (_a ^ _b): {self._a ^ self._b}")
        print(f"Dich trai 3 vi tri (_a << 3): {self._a << 3}") 
        print(f"Dich phai 2 vi tri (_a >> 2): {self._a >> 2}")
        print("-" * 35)

# --- Thuc thi ---
if __name__ == "__main__":
    bai_tap = CalculatorExercise(16, 3, 5)
    bai_tap.arithmetic_ops()
    bai_tap.relational_ops()
    bai_tap.assignment_ops()
    bai_tap.logical_ops()
    bai_tap.bitwise_ops()