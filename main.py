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