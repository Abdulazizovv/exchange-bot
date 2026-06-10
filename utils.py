

def read_data():
    data = ""
    with open("currency.txt", "r") as file:
        data = file.read()
    return data

# 

def get_data():
    main_data = []
    data = read_data()
    
    for i in data.split("\n"):
        main_data.append(i.split("="))
    
    return main_data
# [["USD", "11985"], ["EUR", "14156"], ["RUB", "140"]]

