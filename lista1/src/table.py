import src.functions as func
class table:
    def __init__(self, nmin: int, nmax: int, function: str):
        if ((nmin >= 100) or (nmax < 100)):
            raise ValueError("nmin must be less than 100 and nmax must be greater than 100")

        if (function == "b"):
            self.function = func.functions.letra_b
        elif (function == "d"):
            self.function = func.functions.letra_d
        elif (function == "h"):
            self.function = func.functions.letra_h
        elif (function == "j"):
            self.function = func.functions.letra_j
        else:
            raise ValueError("Function must be b, d, h or j")

        self.nmin = nmin
        self.nmax = nmax

    def create_table(self):
        for i in range(self.nmin, self.nmax + 1):
            print(f"{i}, {self.function(i):.10f}")