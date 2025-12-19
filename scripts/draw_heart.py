#!/usr/bin/env python3
"""
Script that creates a heart pattern using asterisks
"""

def create_heart_pattern():

    
    # Альтернативный вариант с точками:
    heart_dots = [
        "  ...     ...  ",
        " .....   ..... ",
        "....... .......",
        " ............. ",
        "  ...........  ",
        "   .........   ",
        "    .......    ",
        "     .....     ",
        "      ...      ",
        "       .       "
    ]
    
    return heart_dots

def main():
    heart_pattern = create_heart_pattern()
    
    with open("heart_output.txt", "w") as f:
        f.write("Heart\n")
        f.write("=" * 30 + "\n\n")
        for line in heart_pattern:
            f.write(line + "\n")
        f.write("\n" + "=" * 30 + "\n")

    
    print("Heart pattern saved to heart_output.txt")
    
    # Выводим также в консоль
    print("\nGenerated heart pattern:")
    for line in heart_pattern:
        print(line)

if __name__ == "__main__":
    main()


