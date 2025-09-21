
def read_from_file(filename):
    with open(f"{filename}", "r") as f:
        data = f.readlines()
    return data


def write_to_file(filename, tasks):
    with open(f"{filename}", "w") as f:
        f.writelines(tasks)