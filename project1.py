from pathlib import Path

def readfileandfolder():
    path = Path('.')
    items = list(path.rglob('*'))
    for i, item in enumerate(items, start=1):
        print(f"{i} : {item}")

def createfile():
    try:
        readfileandfolder()
        name = input("Tell your file name :- ")
        p = Path(name)
        if p.exists():
            print("This file already exists")
        else:
            data = input("What you want to write in this file :- ")
            p.write_text(data)
            print("FILE CREATED SUCCESSFULLY")
    except Exception as e:
        print(f"Unable to create file: {e}")

def readfile():
    try:
        readfileandfolder()
        name = input("Which file you want to read: ")
        p = Path(name)
        if p.exists() and p.is_file():
            print(p.read_text())
            print("Read successfully")
        else:
            print("The file does not exist")
    except Exception as e:
        print(f"An error occurred: {e}")

def updatefile():
    try:
        name = input("Which file you want to update: ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("press 1 for changing the name of your file :- ")
            print("press 2 for overwriting the data of your file :- ")
            print("press 3 for appending some content in your file :- ")
            res = int(input("tell your response :-"))
            if res == 1:
                name2 = input("tell your new fil name :- ")
                p2 = Path(name2)
                p.rename(p2)
            elif res == 2:
                data: str = input("What you want to overwrite in this file: ")
                p.write_text(data)
            elif res == 3:
                data: str = input("What you want to append to this file: ")
                with p.open("a") as fs:
                    fs.write(data)
            else:
                print("Invalid update option")
                return
            print("FILE UPDATED SUCCESSFULLY")
        else:
            print("The file does not exist")
    except Exception as e:
        print(f"Unable to update file: {e}")

def deletefile():
    try:
        readfileandfolder()
        name = input("Which file you want to delete: ")
        p = Path(name)
        if p.exists() and p.is_file():
            p.unlink()
            print("FILE DELETED SUCCESSFULLY")
        else:
            print("The file does not exist")
    except Exception as e:
        print(f"Unable to delete file: {e}")

print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for deleting a file")

try:
    check = int(input("Tell your response: "))
    if check == 1:
        createfile()
    elif check == 2:
        readfile()
    elif check == 3:
        updatefile()
    elif check == 4:
        deletefile()
    else:
        print("Invalid choice")
except ValueError:
    print("Please enter a number")    


