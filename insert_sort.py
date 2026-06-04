import time
#file_name = input('What is the name of the file to open (Include ".txt"): ')
debug = False
file_name = 'random_numbers.txt'
start_time = time.time()

def get_list_of_int_from_file_of_strings(file_to_get):
    with open(file_to_get , 'r') as file:
        return ([int(line.strip()) for line in file])
    

def insert_sort_list(list_to_sort):
    len_of_list_to_sort = len(list_to_sort)
    if debug == True:
        print(list_to_sort)
        
    for index_in_list in range(0 , len_of_list_to_sort):

        if debug == True:
            print(list_to_sort)
            print(len(list_to_sort))
            print(index_in_list)

        if index_in_list == len_of_list_to_sort - 1:
            return list_to_sort

        if list_to_sort[index_in_list] > list_to_sort[index_in_list + 1]:
            variable_temporary_storage = list_to_sort[index_in_list + 1] #can i pop a variable or index in the list but not record it in a placeholder and keep in in index_variable_in_list? tbd
            list_to_sort.pop(index_in_list + 1)
        
            for comparison_index in range(0 , len_of_list_to_sort - 1): #easier to do the range of the whole list

                if list_to_sort[comparison_index] >= variable_temporary_storage: #did we find where variable_place_holder needs to go
                    list_to_sort.insert(comparison_index , variable_temporary_storage) #insert it there
                    break 

unsorted_list = get_list_of_int_from_file_of_strings(file_name)
print(unsorted_list)
sorted_list = insert_sort_list(unsorted_list)
print(sorted_list)
print(time.time() - start_time , 'seconds to sort!' , len(sorted_list) , 'integers.')