import time

try:
    with open('random_numbers.txt', 'r') as open_file:
        list_of_lines = open_file.readlines()
        if list_of_lines:  # Check if the file is contains somthing
            print('\n' , len(list_of_lines) , ' items found\n')
        else:
            print("The file is empty.")
except FileNotFoundError:
    print("The file was not found.")

open_file.close()

list_of_integers = [int(item.strip()) for item in list_of_lines]     #scrubs out the return characters printed, and also then through int() strips the ''

start_time = time.time()

def bubble_sort(list_to_sort):                #function accepts a list without validation
    swaps_made = 1      #record if any swaps were made on a pass through the list
    length_of_list = len(list_of_lines)
    while swaps_made > 0:
        swaps_made = 0 
        step = 0
        while step < length_of_list - 1:    #step will end at the second to last item
            if list_to_sort[step] > list_to_sort[step + 1]:      #check if the current index is larger than the next index
                list_to_sort.insert(step , list_to_sort[step + 1])    #if larger, then insert next index before current index (creating a duplicate)
                list_to_sort.pop(step + 2)     #remove the original which was out of order, which is now a duplicate
                swaps_made += 1
            step += 1 
        print('Swaps made last run through:' , swaps_made)

    return(list_to_sort)

print(list_of_integers)
print()
sorted_list = bubble_sort(list_of_integers)
end_time = time.time()
print()
print(sorted_list)
print()
print(end_time - start_time , 'time it took to sort.')
