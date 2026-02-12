# OOP = object orienrted programming 

# an object is a blueprint for describing something.

# Computer Object description:
# it can tell time
# it can acess the internet
# there's a power buttom
# it had programs 
# you can play games on it 
# it has a screen that shows information
# it has different accessories for sound
# you interact with it using a mouse and keyboard

class computer:
    def __init__(self, color, shape , soundOutput, brand, ram, price, storage):
        self.color = color
        self.shape = shape
        self.soundOutput = soundOutput
        self.brand = brand
        self.ram = ram
        self.price = price
        self.storage = storage 