

def largest_fraction(a: Fraction, b: Fraction, c: Fraction) -> Fraction:
    """Returns the largest of three fractions"""
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
f1 = Fraction(1, 2)  
f2 = Fraction(3, 4)  
f3 = Fraction(2, 3)  
largest = largest_fraction(f1, f2, f3)
print("Largest fraction is:", largest)