def get_todos(__filename="todos.txt"):  #default parameter as filename
    """this is example of doc string used for providing more information of the funciton""" 
    with open(__filename, "r") as __file:
        __todos = __file.readlines()
    return __todos

def write_todos( __todos, __filename = "todos.txt"):  ##default parameter as filename, need to change the arg order
    """this is example of doc string used for providing more information of the funciton""" 
    with open(__filename, "w") as __file:
        __file.writelines(__todos)
    return __todos
