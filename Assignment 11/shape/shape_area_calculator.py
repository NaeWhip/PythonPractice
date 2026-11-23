
from circle import Circle
from rectangle import Rectangle
from square import Square
from triangle import Triangle

def main():
    shapes = [
        Circle("circle1", 3),
        Rectangle("rect1", 4, 5),
        Square("square1", 5),
        Triangle("tri1", 6, 8)
    ]

    print("Areas of various shapes:")
    for shape in shapes:  # polymorphism: each shape computes its own area
        print(f"{shape.__class__.__name__} area: {shape.get_area():.2f}")

# Calls the main function
if __name__ == "__main__":
    main()