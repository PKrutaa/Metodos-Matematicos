import src.sequence as seq
import src.table as tab
def main():
    nmin = int(input("Digite o valor de nmin: "))
    nmax = int(input("Digite o valor de nmax: "))
    function = input("Digite a letra da função: ")
    sequence = seq.calc(nmin, nmax, function)
    table = tab.table(nmin, nmax, function)
    table.create_table()
    sequence.find_limit()
if __name__ == "__main__":
    main()