import os

client_ident = []
client_fullname = []
client_address = []
client_mobile = []
client_email = []
cliente_gender = []
client_age = []

product_code = []
product_name = []
product_quantity = []
product_unit_val = []

def mainMenu():
    os.system('cls')
    print("::: MARKET MAIN MENU :::")
    print(
        "[1]. Register client \n"
        "[2]. Register product \n"
        "[3]. List clients \n"
        "[4]. List products \n"
        "[5]. Search client by ident \n"
        "[6]. Search product by code \n"
        "[7]. Update client \n"
        "[8]. Update product \n"
        "[9]. Delete client \n"
        "[10]. Delete product \n"
        "[11]. Exit \n"
        ".:: Press any option: "
    )

menu_status = True

while menu_status:

    mainMenu()
    opt = int(input())

    if opt == 1:

        os.system('cls')
        print("NEW CLIENT")

        ident = input("Client identification: ")

        found = 0
        i = 0

        while i < len(client_ident):

            if client_ident[i] == ident:
                found = 1

            i = i + 1

        if found == 1:

            print("Identification already exists")

        else:

            fullname = input("Client fullname: ")
            address = input("Client address: ")
            mobile = input("Client mobile: ")
            email = input("Client email: ")
            gender = input("Client gender: ")
            age = input("Client age: ")

            client_ident.append(ident)
            client_fullname.append(fullname)
            client_address.append(address)
            client_mobile.append(mobile)
            client_email.append(email)
            cliente_gender.append(gender)
            client_age.append(age)

            print("Client saved")

        input("Press any key")

    elif opt == 2:

        os.system('cls')
        print("NEW PRODUCT")

        code = input("Product code: ")

        found = 0
        i = 0

        while i < len(product_code):

            if product_code[i] == code:
                found = 1

            i = i + 1

        if found == 1:

            print("Code already exists")

        else:

            name = input("Product name: ")
            quantity = input("Quantity: ")
            value = input("Value: ")

            product_code.append(code)
            product_name.append(name)
            product_quantity.append(quantity)
            product_unit_val.append(value)

            print("Product saved")

        input("Press any key")

    elif opt == 3:

        os.system('cls')
        print("LIST CLIENTS")

        i = 0

        while i < len(client_ident):

            print("--------------------")
            print("Id:", client_ident[i])
            print("Name:", client_fullname[i])
            print("Address:", client_address[i])
            print("Mobile:", client_mobile[i])
            print("Email:", client_email[i])
            print("Gender:", cliente_gender[i])
            print("Age:", client_age[i])

            i = i + 1

        input("Press any key")

    elif opt == 4:

        os.system('cls')
        print("LIST PRODUCTS")

        i = 0

        while i < len(product_code):

            print("--------------------")
            print("Code:", product_code[i])
            print("Name:", product_name[i])
            print("Quantity:", product_quantity[i])
            print("Value:", product_unit_val[i])

            i = i + 1

        input("Press any key")

    elif opt == 5:

        os.system('cls')

        ident = input("Identification: ")

        found = 0
        i = 0

        while i < len(client_ident):

            if client_ident[i] == ident:

                print("Id:", client_ident[i])
                print("Name:", client_fullname[i])
                print("Address:", client_address[i])
                print("Mobile:", client_mobile[i])
                print("Email:", client_email[i])
                print("Gender:", cliente_gender[i])
                print("Age:", client_age[i])

                found = 1

            i = i + 1

        if found == 0:
            print("Client not found")

        input("Press any key")

    elif opt == 6:

        os.system('cls')

        code = input("Code: ")

        found = 0
        i = 0

        while i < len(product_code):

            if product_code[i] == code:

                print("Code:", product_code[i])
                print("Name:", product_name[i])
                print("Quantity:", product_quantity[i])
                print("Value:", product_unit_val[i])

                found = 1

            i = i + 1

        if found == 0:
            print("Product not found")

        input("Press any key")

    elif opt == 7:

        os.system('cls')

        ident = input("Identification: ")

        found = 0
        i = 0

        while i < len(client_ident):

            if client_ident[i] == ident:

                client_fullname[i] = input("New name: ")
                client_address[i] = input("New address: ")
                client_mobile[i] = input("New mobile: ")
                client_email[i] = input("New email: ")
                cliente_gender[i] = input("New gender: ")
                client_age[i] = input("New age: ")

                found = 1

            i = i + 1

        if found == 0:
            print("Client not found")
        else:
            print("Client updated")

        input("Press any key")

    elif opt == 8:

        os.system('cls')

        code = input("Code: ")

        found = 0
        i = 0

        while i < len(product_code):

            if product_code[i] == code:

                product_name[i] = input("New name: ")
                product_quantity[i] = input("New quantity: ")
                product_unit_val[i] = input("New value: ")

                found = 1

            i = i + 1

        if found == 0:
            print("Product not found")
        else:
            print("Product updated")

        input("Press any key")

    elif opt == 9:

        os.system('cls')

        ident = input("Identification: ")

        found = 0
        i = 0

        while i < len(client_ident):

            if client_ident[i] == ident:

                client_ident[i] = ""
                client_fullname[i] = ""
                client_address[i] = ""
                client_mobile[i] = ""
                client_email[i] = ""
                cliente_gender[i] = ""
                client_age[i] = ""

                found = 1

            i = i + 1

        if found == 0:
            print("Client not found")
        else:
            print("Client deleted")

        input("Press any key")

    elif opt == 10:

        os.system('cls')

        code = input("Code: ")

        found = 0
        i = 0

        while i < len(product_code):

            if product_code[i] == code:

                product_code[i] = ""
                product_name[i] = ""
                product_quantity[i] = ""
                product_unit_val[i] = ""

                found = 1

            i = i + 1

        if found == 0:
            print("Product not found")
        else:
            print("Product deleted")

        input("Press any key")

    elif opt == 11:

        print("Bye Bye")
        menu_status = False

    else:

        input("Invalid option")