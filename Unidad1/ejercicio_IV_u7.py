def fibonacci():
    
    a=0
    yield 0

    b=2
    yield 1

    c=3
    yield 1
    
    yield b+c+fibonacci()

g=fibonacci()
while str(input("x para terminar: ")) != "x":
    print(next(g))