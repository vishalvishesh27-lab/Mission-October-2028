letter ="My name is {} and I am from {}"
country ="INDIA"
name ="Bishal"
print(letter.format(country,name))
#f string use
print(f"My name is{name} and I am from {country}")

#raw f string karna ka liya 2 {} lagana padta #hai
price =49.09999
txt = f"For only {price:.2f}doller!"
print(txt)