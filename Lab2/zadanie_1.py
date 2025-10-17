class ComplexNumber:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        return ComplexNumber(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other):
        return ComplexNumber(self.real - other.real, self.imag - other.imag)

    def __repr__(self):
        sign = '+' if self.imag >= 0 else '-'
        return f"{self.real} {sign} {abs(self.imag)}i"



z1 = ComplexNumber(3, 4)
z2 = ComplexNumber(1, -2)

print(z1 + z2)  # 4 + 2i
print(z1 - z2)  # 2 + 6i
