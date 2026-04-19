def main():
    filename = "notes.txt"

    try:
        note = input("Write a message: ").strip()

        with open(filename, "w") as file:
            file.write(note + "\n")

        print("\nMessage saved!\n")

    except Exception as e:
        print("Something went wrong:", e)

    try:
        print("Reading the file...\n")

        with open(filename, "r") as file:
            content = file.readlines()

            print("File content:")
            for line in content:
                print(line.strip())

    except FileNotFoundError:
        print("File not found.")
    except Exception as e:
        print("Something went wrong:", e)

    try:
        new_note = input("\nAdd new message: ").strip()

        with open(filename, "a") as file:
            file.write(new_note + "\n")

        print("\nMessage added!\n")

        print("Updated content:\n")
        with open(filename, "r") as file:
            updated_content = file.readlines()

            for line in updated_content:
                print(line.strip())

    except Exception as e:
        print("Something went wrong:", e)


if __name__ == "__main__":
    main()