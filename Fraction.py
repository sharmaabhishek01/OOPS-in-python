class Fraction:

  def __init__(self,num,den):
    self.numerator = num
    self.denominator = den
    print("A fraction is created.")

  def __str__(self):
    return f"{self.numerator}/{self.denominator}"


  def _gcd(self, num, den):
    while den:
        num, den = den, num % den
    return num

  def _gcd(self,num,den):
    gcd = 1
    for i in range(2,min(num,den) +1):
      if(num%i ==0 and den%i ==0):
        gcd = i
      return gcd

  def simplify(self):
    gcd = self._gcd(self.numerator, self.denominator)
    self.numerator = self.numerator // gcd
    self.denominator = self.denominator // gcd
    return self


  def __add__(self,other):

    new_num = self.numerator * other.denominator + other.numerator*self.denominator
    new_den = self.denominator * other.denominator
    return Fraction(new_num,new_den).simplify()
      
  def __sub__(self,other):

    new_num = self.numerator * other.denominator - other.numerator*self.denominator
    new_den = self.denominator * other.denominator
    return Fraction(new_num,new_den).simplify()

  def __mul__(self,other):

    new_num = self.numerator  * other.numerator
    new_den = self.denominator * other.denominator
    return Fraction(new_num,new_den).simplify()

   def __truediv__(self,other):
        new_num = self.numerator  * other.denominator
        new_den = self.denominator * other.numerator
        return Fraction(new_num,new_den).simplify()

      

