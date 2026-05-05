#Creating class- blueprint of anything
class Fruit:
    #constructor -> inside constructor u will add attributes
    def __init__(self, color, taste, shape, preference): #color, shape, taste and preference are the attributes
        self.color = color
        self.taste = taste
        self.shape = shape
        self.preference = preference

    #Methods - functions creaed inside the class
    def get_color(self): #Getter method
        return self.color

    #Setter method
    def set_shape(self, new_shape):
        self.shape = new_shape
        return self.shape
    

    #Custom methodes
    def increase_preference(self):
        self.preference = self.preference +1

    def showFruit(self):
        print("Hello, I am fruit with {}, {}, {}, {}".format(self.color, self.taste, self.shape, self.preference))


#object
apple = Fruit("red","sweet","circle",3)
print(apple.get_color())
print(apple.set_shape("round"))
apple.showFruit()