"""classes"""


"""class Cars:
	def __init__(self,name):
			self.tyre=4
			self.colour=4
			self.doors=4
			self.name=name
	def driving(self):
		print(f"{self.name} i am driving")

thar=Cars('thar')
print(thar.driving())"""



#---------------inheritances--------------------


"""class Parent1:
	def car(self):
		return "alto"
class Parent2:
	def car(self):
		return "thar"
class child1(Parent1):
	pass
child1_obj=child1()
print(child1_obj.car())"""

class Mobile:
	def __init__(self,colour,ram,brand,price):
		self.colour=colour
		self.ram=ram
		self.brand=brand
		self.price=price
	def display(self):
		print('colour:',self.colour)
		print('ram:',self.ram)
		print('brand:',self.brand)
		print('price:',self.price)
object=Mobile("red","8gb","vivo","1000")
object.display()


class Car():
	"""A simple attempt to model a car."""

	def __init__(self, make, model, year):
		"""Initialize car attributes."""
		self.make = make
		self.model = model
		self.year = year

		# Fuel capacity and level in gallons.
		self.fuel_capacity = 15
		self.fuel_level = 0

	def fill_tank(self):
		"""Fill gas tank to capacity."""
		self.fuel_level = self.fuel_capacity
		print("Fuel tank is full.")

	def drive(self):
		"""Simulate driving."""
		print("The car is moving.")

my_Car= Car('sss','2022',2033)
print(my_Car.make)
print(my_Car.model)
print(my_Car.year)

my_Car.fill_tank()
my_Car.drive()