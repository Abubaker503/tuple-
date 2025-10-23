# Creating an empty tuple
my_tuple = ()
print(my_tuple)

# Creating a tuple with integers
my_tuples = (1, 2, 3)
print(my_tuple)  # Still prints the empty tuple from earlier

# Creating a tuple with mixed data types
my_tuple = (1, "Hello", 3.4)
print(my_tuple)

# Tuple with a string, a list, and another tuple
my_tuple = ("mouse", [8, 4, 6], (1, 2, 3))
print(my_tuple)

# Tuple with characters
my_tuple = ('p', 'e', 'r', 'm', 'i', 't')
print(my_tuple[0])  # First element
print(my_tuple[5])  # Last element

# Nested tuple
n_tuple = ("mouse", [8, 4, 6], (1, 2, 3))
print(n_tuple[0][3])  # Accessing 4th character of "mouse"
print(n_tuple[1][1])  # Accessing second item of the list

# Corrected slicing/indexing with an integer
print("Sliced :", my_tuple[1])  # Accessing second element

# Looping through the tuple
for letter in my_tuple:
    print("Hello", letter)