class Animal:
    def __init__(self,name):
        self.name = name

    def breathe(self):
        return f"{self.name} breathes air"
    
class Dog(Animal):
    def __init__(self,name,breed):
        super().__init__(name)
        self.breed = breed

    def fetch(self):
        return f"{self.name} detches the ball!"
    
class GuideDog(Dog):
    def guide(self):
        return f"{self.name} is guiding safely"
    
rex = GuideDog("Rex","Labrador")
print(rex.breathe())
print(rex.fetch())
print(rex.guide())

'''
O/P

Rex breathes air
Rex detches the ball!
Rex is guiding safely

'''