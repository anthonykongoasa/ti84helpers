from math import sqrt
from fractions import Fraction

a = float(input("A: "))
b = float(input("B: "))
c = float(input("C: "))

d = sqrt(b*b - 4*a*c)

posRt = (-b+d)/(2*a)
negRt = (-b-d)/(2*a)

print(makeFactor(posRt))
print(makeFactor(negRt))

def makeFactor(root):
  x = Fraction(str(root)).limit_denominator(10000)

    numerator = x.numerator
    denominator = x.denominator

    if numerator > 0:
        return f"({denominator}x - {numerator})"
    else:
        return f"({denominator}x + {abs(numerator)})"
