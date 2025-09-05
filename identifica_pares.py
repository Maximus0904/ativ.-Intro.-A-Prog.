def is_even():
    numbers: int = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  

    print("Números pares:")
    for num in numbers:
        if num%2 == 0:
            print(f". {num}")
resultado = is_even()