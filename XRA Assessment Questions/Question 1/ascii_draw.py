def draw_rectangle(w, h, c):
    for i in range(h):
        if i == 0 or i == h - 1:
            print(c * w)
        else:
            print(c + " " * (w - 2) + c)

while True: 
    try:
        w = int(input("Enter the width : "))
        h = int(input("Enter the height : "))
        c = input("Enter the character you like : ")
        
        if h < 2 or w < 2:
            print("The width or height is less that 2. Please try again ")
            continue

        elif len(c) != 1:
           print("Please enter one character only.")
           continue

        else:
            draw_rectangle(w, h, c)
            break

    except ValueError:
        print("Please enter valid integers for width and height")