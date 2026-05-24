marks = {
    'math': 'Mathematics',
    'eng': 'English',
    'sci': 'Science',
    'hist': 'History',
    'geo': 'Geography',
    'art': 'Art',
    'pe': 'Physical Education',
    list:['computer','home science'],
    0:'Optional Subject'
}
print(marks) # Output the dictionary
print(marks.items()) #returns list of tuples containing key-value pairs
print(marks.keys()) #returns list of keys
print(marks.values()) #returns list of values
print(marks.get('math')) #returns value for key 'math'
print(marks.get('music', 'Not Found')) #returns 'Not Found' as key 'music' is not present
print(marks.setdefault('eng', 'Not Found')) #returns value for key 'eng'
print(marks.setdefault('music', 'Not Found')) #adds key 'music' with value 'Not Found' and returns it
print(marks) # Output the updated dictionary
print(marks.pop('sci')) #removes key 'sci' and returns its value
print(marks) # Output the updated dictionary
print(marks.popitem()) #removes and returns the last inserted key-value pair
print(marks) # Output the updated dictionary
marks.update({'bio': 'Biology', 'chem': 'Chemistry'}) #adds new key-value pairs and updates existing ones
print(marks) # Output the updated dictionary
# Demonstrating various dictionary methods in Python
marks.clear() #removes all items from the dictionary
print(marks) # Output the cleared dictionary
d = {} # Empty dictionary
print(type(d)) # returns <class 'dict'>
d = marks.copy() #creates a shallow copy of the dictionary
print(d) # Output the copied dictionary


