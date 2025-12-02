import matplotlib.pyplot as plt
import numpy as np
#exercise 1 and 2:
xpoints = np.array([0,6])
ypoints = np.array([0,250])

plt.plot(xpoints, ypoints, 'o')
plt.show()

y1 = np.array([3,6,9,12,15,18,21,24])
y2 = np.array([2,4,6,8,10,12,14,16])

plt.plot(y1, 'o:r')
plt.plot(y2, 'o--g')
plt.show()

#exercise 3:

countries = np.array(["Country A", "Country B", "Country C", "Country D", "Country E"])
population = np.array([1000,1200,900,1400,1600])
plt.bar(countries, population)
plt.show()

#exercise 4:
sections = np.array (['Research', 'Marketing', 'Salaries', 'Maintenance'])
values = np.array([25, 35, 30, 10])
plt.pie(values, labels = sections)
plt.show()

#exercise 5:

height = np.array([150, 160, 165, 185, 170, 175, 180, 190, 155, 145])
weight = np.array([60, 65, 73, 85, 70, 75, 80, 90, 55, 50])

plt.scatter(height, weight)
plt.show()

#exercise 6:

brands = ['Brand A', 'Brand B', 'Brand C', 'Brand D', 'Brand E']
market_share = [25, 35, 15, 10, 15]
plt.pie(market_share, labels=brands, autopct='%1.1f%%')
plt.show()

#exercise 7:
categories = ['Category A', 'Category B', 'Category C']
sales_2019 = [150, 120, 90]
sales_2020 = [180, 160, 120]
plt.bar(categories, sales_2019, label='2019', alpha=0.6)
plt.bar(categories, sales_2020, label='2020', alpha=0.6)
plt.legend()
plt.show()

# exercise 8:
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.sin(x + np.pi / 8)
plt.plot(x, y1, label='sin(x)')
plt.plot(x, y2, label='sin(x + π/8)')
plt.legend()
plt.show()
 
# exercise 9:
x = np.linspace(0, 10, 100)
y = np.cos(x)
plt.plot(x, y, color='green')
plt.fill_between(x, y, color='green', alpha=0.1)
plt.title('Filled Cosine Wave')
plt.xlabel('x')
plt.ylabel('cos(x)')
plt.show()

#exercise 10:
months = range(1, 13)
temperatures = [4, 5, 10, 15, 20, 25, 30, 28, 22, 16, 8, 5]
plt.plot(months, temperatures, marker='o', linestyle='-', color='b')
plt.title('Monthly Average Temperature')
plt.xlabel('Month')
plt.ylabel('Temperature (°C)')  
plt.xticks(months)
plt.grid()  
plt.show()