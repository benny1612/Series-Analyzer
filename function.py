
def split_fun(str):
    return str.split(' ')
# print(split_fun('1 3 -5 3.5'))


def user_input_validation(): 

    while True:    
        user_numbers = input('user_number')
        str_as_a_list = split_fun(user_numbers)
        tenp_list = []
        for i in str_as_a_list:
            tenp_list.append(int(i))
        str_as_a_list = tenp_list
        
        if len(str_as_a_list)  < 3:
            print('You must enter at least 3 numbers.')
            continue
      
        
        for i in str_as_a_list:
            if float(i) < 0:
                print('2')
                print(f'All numbers must be positive: {i} !> 0.')
                break 
        else: return str_as_a_list

# print(user_input_validation())
# print(user_input_validation([1,2,-3]))