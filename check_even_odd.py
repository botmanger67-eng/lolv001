def main():
    try:
        user_input = input("Enter an integer: ").strip()
        number = int(user_input)
        if number % 2 == 0:
            print(f"{number} is even.")
        else:
            print(f"{number} is odd.")
    except ValueError:
        print("Error: Please enter a valid integer.")
    except KeyboardInterrupt:
        print("\nExiting...")

if __name__ == "__main__":
    main()