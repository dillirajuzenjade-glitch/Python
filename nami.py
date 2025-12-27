# class & object
class person:
    def __init__(self,name):
        self.name=name
    def hello(self):
        print("this is my name",self.name)
p=person("pugazh")
p.hello()

# inheritance

class Animal:
    def sound(self):
        print("animal sounds")

class dog(Animal):
        def sound(self):
            print("bark")
class cat(Animal):
       def sound(self):
            print("meow")
d=dog()
d.sound()
c=cat()
c.sound()


#polymorphism

class hello :
     def speak(self):
          print("hi")
class hi:
     def speak(self):
          print("hello")

neymar=[hello(),hi()]
for a in neymar:
     a.speak()

