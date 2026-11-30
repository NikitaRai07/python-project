class person:
 dept = "IT"

 def __init__ (self,name,age): 
    self.name = name
    self.age = age

 def getage(self):  #camel case
   return self.age

p1 = person("abc",29)
p2 = person("pqr",21)

p_name = p1.name

print("name = ",p_name)

age_p2 = p2.getage()
print(age_p2)

p_dept = p2.dept
print(p2.dept)