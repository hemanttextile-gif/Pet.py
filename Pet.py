class GermanShepherd:
    def __init__(self, fur, Height,color,name):
        self.fur = fur
        self.name = name
        self.Height = Height
        self.color = color
    def show_traits(self):
        print("Breed: ",self.name )
        print("Height (cm): ", self.Height)
        print("Fur:", self.fur)
        print("Dog color:", self.color)
class Golden_Retriver:
    def __init__(self, fur, Height,color, name):
        self.fur = fur
        self.name = name
        self.Height = Height
        self.color = color
    def show_traits(self):
        print("Breed: ",self.name )
        print("Height (cm): ", self.Height)
        print("Fur:", self.fur)
        print("Dog color: ",self.color)
dog = GermanShepherd("Has Fur",80,"Black and Golden" , "German Shepard")
dogtwo = Golden_Retriver("No fur",70, "Yellow/Golden", "Golden Retriver")
dog.show_traits()
dogtwo.show_traits()