# Starting list
tools = ['Laptop', 'Monitor', 'Keyboard', 'Mouse']

# Goal is to print laptop out of list
print(tools[0])

# Grab mouse from tool kit
print(tools[-1])

# Create subarray of monitor and keyboard in a new list
# stop index is not inclusive
removed = tools[1:3]
print(removed)

# Replace Monitor with webcam
tools[1] = 'Webcam'
print(tools)

# Add a desk to our tools
tools.append('Desk')
print(tools)

# Add headphones at first index
tools.insert(1, 'Headphones')
print(tools)

#remove keyboard
tools.remove('Keyboard')
print(tools)

# figure out how many items are in my backpack/tools and save to a variable
numOfItems = len(tools)
print(f'Tool Length: {numOfItems}')

# Pass by reference
og_list = [1, 2, 3]

# this is not creating a copy
new_reference = og_list

new_reference.append(4) # both lists changed after doing this

print('Ref list: ', new_reference)
print('OG List: ', og_list)

# Deep copy - for when you want to manipulate data without changing source
new_deep_copy = og_list.copy()

new_deep_copy.append(13)
print('OG List: ', og_list)
print('Deep Copy: ', new_deep_copy)

# Part 3 Lists and Functions
recent_first = [1989, 1991, 1997, 2000]
recent_last = [2022, 2018, 2016, 2011]

def reorder_years(recentFirst, recentLast):
    recentLast.reverse()

    recentFirst.extend(recentLast)

    return recentFirst

reorder_years(recent_first, recent_last)

print(recent_first)