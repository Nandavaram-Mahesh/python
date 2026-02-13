
# Real World Entity -- Lion

class Lion:
    def __init__(self,height,weight,gender):
        self.height = height
        self._weight = weight   # protected
        self.__gender = gender  ## private
    
    def roar(self):
        print('Lion king is Roaring')
    
    def stalk(self):
        print("Stalking the prey")
    
    def hunt(self):
        print("hunting the prey  .... prey caught")


lion = Lion(5,500,"male")

lion.roar()