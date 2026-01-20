# This program creates a birthday invite using starting_letter.txt template for each person in invited_names.txt
# The [name] placeholder is replaced with the actual name from invited_names.txt
# The letters are then saved to the folder "ReadyToSend" folder

with open("./Input/Names/invited_names.txt", mode="r") as name_list:
    all_names = name_list.readlines()
    names_refactored = []
    for name in all_names:
        # name = name[:-1] - problem: last item in the list doesn't have a new line, so name will be cropped
        stripped_name = name.strip()
        names_refactored.append(stripped_name)

with open("./Input/Letters/starting_letter.txt", mode="r") as starting_letter:
    email = starting_letter.read()

    for name in names_refactored:
        with open(f"./Output//ReadyToSend/letter_for_{name}.txt", mode="w") as letter:
            this_email = email.replace("[name]", name)
            letter.write(this_email)



