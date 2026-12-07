test = "[list, of, hosts]"
test = test.strip("[]")
if "," in test:
    test = test.split(",")
    print(test)

def create_user(file_path): 
    task_name = input("Task name: ")
    user_name = input("Username: ")
    user_groups = input("User groups: ")
    append = input("Appened (Y/N): ")
    if append == "Y": 
        append = True
    else: 
        append = False
    shell = "bin/bash"
    create_home = input("Create home directory (Y/N): ")
    if create_home == "Y": 
        create_home = True
    else: 
        create_home = False
    print(task_name, user_name, user_groups, append, shell, create_home)
    with open(file_path, "a") as f: 
        f.write(f"\n    - name: Create User Account\n     ansible.builtin.user:\n        name: {{{user_name}}}\n        groups: {{{user_groups}}}\n        append: {append}\n        shell: {shell}")
        if create_home:
            f.write("\n        create_home: true")
