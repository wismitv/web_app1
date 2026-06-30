def read_as_list(file_path="todos.txt"):
    """ Read from a text file and return a list of to-do items """
    with open(file_path, 'r') as file:
        return_list = file.readlines()
        return return_list

def write_as_list(in_write_list, file_path = "todos.txt"):
    """ Write to a text file a list of to-do items """
    with open(file_path, 'w') as file:
        file.writelines(in_write_list)


if __name__ == "__main__":
    print("Local call to test function")
    print(read_as_list("todos.txt"))