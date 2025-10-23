from function import user_input_validation
flag = True
user_numbers = user_input_validation()
while flag:
    global user_choice 
    # להריץ בדיקה על המספר שהוא שלח
    user_choice = int(input('user_choice'
#         """------------------------------------------------------------
# Series Analyzer - Menu
# 1. Input a new series
# 2. Display the series (original order)
# 3. Display the series (reversed order)
# 4. Display the series (sorted low→high)
# 5. Display the Max value
# 6. Display the Min value
# 7. Display the Average value
# 8. Display the Number of elements
# 9. Display the Sum of the series
# 0. Exit
# ------------------------------------------------------------"""
))
    match user_choice:
        case 1:
            user_numbers = user_input_validation()
        case 2:
            print(user_numbers)
        case 3:
            print(user_numbers[::-1])
        case 4:
            print(sorted(user_numbers))
        case 5:
            print(max(user_numbers))
        case 6:
            print(min(user_numbers))
        case 7:
            avg = sum(user_numbers) / len(user_numbers)
            print(int(avg))
        case 8:
            print(len(user_numbers))
        case 9:
            print(sum(user_numbers))
        case 0:
            flag = False  
