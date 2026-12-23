print("welcome to sai civil ai")
length = float(input("Enter length in metres: "))
width = float(input("Enter width in metres: "))
thickness = float(input("Enter thickness in metres: "))

volume = length * width * thickness

print("Concrete volume:", volume, "cubic metres")
dry_volume = volume * 1.54

cement = (dry_volume / 5.5) * 1440
cement_bags = cement / 50

sand = dry_volume * 1.5 / 5.5
aggregate = dry_volume * 3 / 5.5

print("Cement bags:", round(cement_bags, 2))
print("Sand:", round(sand, 2), "m3")
print("Aggregate:", round(aggregate, 2), "m3")
import math

cement_price = float(input("Enter cement price per bag: "))
sand_price = float(input("Enter sand price per m3: "))
aggregate_price = float(input("Enter aggregate price per m3: "))

cement_cost = math.ceil(cement_bags) * cement_price
sand_cost = sand * sand_price
aggregate_cost = aggregate * aggregate_price

total_cost = cement_cost + sand_cost + aggregate_cost

print("Cement cost:", round(cement_cost, 2))
print("Sand cost:", round(sand_cost, 2))
print("Aggregate cost:", round(aggregate_cost, 2))
print("Total material cost: Rs.", round(total_cost, 2))