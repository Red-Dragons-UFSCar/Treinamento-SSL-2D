def media(a, b):
    media = (a + b) / 2
    return media

# usando a função
def main():
    a = int(input("Insira o valor A: "))
    b = int(input("Insira o valor B: "))

    print(f"A média entre {a} e {b} é: {media(a, b)}")

if __name__ == "__main__":
    main()