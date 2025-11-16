import math
class functions:
    
    @staticmethod
    def letra_b(n: int) -> float:
        return (1/(3**n)) + (3/4)**(n-3)

    @staticmethod
    def letra_d(n: int) -> float:
        return ((4*(n**2)) - (3*n)) / ((n**2) + (5*n) - 6)

    @staticmethod
    def letra_h(n: int) -> float:
        return (n/(math.e**n))

    @staticmethod
    def letra_j(n: int) -> float:
        return ((3**n) + (4**n))**(1/n)