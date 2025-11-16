from typing import Callable
import src.functions as func
@staticmethod
class calc:

    def __init__(self, nmin: int, nmax: int, function: str):
        if nmin > nmax:
            raise ValueError("nmin must be less than nmax")

        if nmin < 10:
            raise ValueError("nmin must be greater than 10")

        self.nmin = nmin
        self.nmax = nmax

        if function == "b":
            self.function = func.functions.letra_b
        elif function == "d":
            self.function = func.functions.letra_d
        elif function == "h":
            self.function = func.functions.letra_h
        elif function == "j":
            self.function = func.functions.letra_j
        else:
            raise ValueError("Function must be b, d, h or j")

        self.sequence = []

    def find_sequence(self):
        for i in range(self.nmin, self.nmax + 1):
            self.sequence.append(self.function(i))
        return self.sequence

    def find_limit(self):
        """Investiga se a sequência tem limite"""
        terms = self.find_sequence()
        
        print(f"\n--- Investigação do Limite da Sequência ---")
        print(f"Intervalo: n = {self.nmin} até n = {self.nmax}")
        print(f"\nPrimeiros 10 termos:")
        for i, term in enumerate(terms[:10], start=self.nmin):
            print(f"  a({i}) = {term:.10f}")
        
        print(f"\nÚltimos 10 termos:")
        for i, term in enumerate(terms[-10:], start=self.nmax-9):
            print(f"  a({i}) = {term:.10f}")
        
        # Análise de convergência
        last_term = terms[-1]
        print(f"\nValor do último termo: a({self.nmax}) = {last_term:.10f}")
        
        # Verificar diferença entre termos consecutivos
        differences = [abs(terms[i] - terms[i-1]) for i in range(1, len(terms))]
        last_diff = differences[-1]
        
        print(f"Diferença entre últimos termos: |a({self.nmax}) - a({self.nmax-1})| = {last_diff:.10e}")
        
        # Sugestão de limite
        print(f"\nSugestão de limite L ≈ {last_term:.10f}")
        
        return terms        