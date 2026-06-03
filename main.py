# entry point to the application

def main():
    # to collect and save student details
    students = []
    status = True
    while status:
        print('\n=========MENU===========')
        print('1. add student')
        print('2. add scholarship student')
        print('3. Viev all student')
        print('4. Exit')

        user_choice = input('Enter your Choice: ')

        if (user_choice == '1'):
            print('Student added successfully!')
        elif (user_choice == '2'):
            print('scholarship student added')
        elif (user_choice == '3'):
            print('********************')
        elif (user_choice == '4'):
            status = False
            break
        else:
            print('invalid choices. Pleases try again.')

# initializing the project
if __name__ == '__main__':
    main()