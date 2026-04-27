def write_lines_to_file():
    with open("mylife.txt", "w") as life:
        while True:
            line = input("Enter line: ")
            life.write(line + "\n")
            question = input("is there more line?(y/n): ")
            if question == "y":
                continue
            elif question == "n":
                break
            else:
                print("'y' or 'n' only")
                continue
write_lines_to_file()

            
