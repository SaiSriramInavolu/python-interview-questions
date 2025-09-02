
# # Single inheritance
# class Dog():
#     def __init__(self,name,color):
#         self.name = name
#         self.color = color
#     def sound(self):
#         print(f"The {self.name} Barks! and its color is {self.color}")
# class Laborator(Dog):
#     def __init__(self,name,color):
#         super().__init__(name=name,color=color)
#         self.name = name
#         self.color = color
#         self.behaves = "loyal"
    
# dog = Laborator("candy", "brown")

# dog.sound()

# print(dog.behaves)

# #Multi-level Inheritance

# class Organization():
#       def __init__(self,name):
#           self.name = name
#       def display(self):
#           print(f"Organization : {self.name}")
# class Department(Organization):
#       def __init__(self, dept_name, org_name,dept_id):
#           super().__init__(name=org_name)
#           self.dept_name = dept_name
#           self.dept_id = dept_id
#       def display(self):
#           print(f"Organization name : {self.name}\nDepartment ID : {self.dept_id}\nDepartment Name : {self.dept_name}")
# class Student(Department):
#     def __init__(self,std_id, std_name, dept_name,dept_id, org_name):
#         super().__init__(dept_name=dept_name, dept_id=dept_id,org_name=org_name)
#         self.std_id = std_id
#         self.std_name = std_name
#     def display(self):
#           print(f"""Student ID : {self.std_id}\nStudent Name : {self.std_name}\nOrganization name : {self.name}\nDepartment Name : {self.dept_name}\nDepartment ID : {self.dept_id}\n""")


# student = Student(std_id=1,std_name="SriRam",dept_id="0F1", dept_name="CSE",org_name="KHIT")
# organization = Organization(name="RVR&JC")
# organization.display()

# student.display()



#Hierarchical Inheritance

# class Organization():
#       name = "KHIT"
#       def display(self):
#           print(f"Organization : {self.name}")
# class Department1(Organization):
#       def __init__(self, dept_name):
#            self.dept_name = dept_name
#       def display(self):
#            print(f"From Department1\nOrganization : {self.name}\nDepartment : {self.dept_name}")
# class Department2(Organization):
#       def __init__(self, dept_name):
#            self.dept_name = dept_name
#       def display(self):
#            print(f"From Department2\nOrganization : {self.name}\nDepartment : {self.dept_name}\n")

# dept_1 = Department1(dept_name="CSE")
# dept_2 = Department2(dept_name="AI&ML")
# dept_1.display()
# dept_2.display()

#Multiple Inheritance

class Department1():
     def __init__(self,dept1_name):
          self.dept1_name = dept1_name
     def display(self):
          print(f"From Department1 : {self.dept1_name}")

class Department2():
     def __init__(self,dept2_name):
          self.dept2_name = dept2_name
     def display(self):
          print(f"From Department2 : {self.dept2_name}")

class Department3():
     def __init__(self,dept3_name):
          self.dept3_name = dept3_name
     def display(self):
          print(f"From Department2 : {self.dept3_name}")

class Organization(Department1,Department2,Department3):
     def __init__(self, org_name,dept1_name,dept2_name,dept3_name):
          Department1.__init__(self, dept1_name=dept1_name)
          Department2.__init__(self, dept2_name=dept2_name)
          Department3.__init__(self,dept3_name=dept3_name)
          self.org_name = org_name
     def display(self):
         print(f"Organization name : {self.org_name}\nDepartments :-\nDepartment1 : {self.dept1_name}\nDepartment2 : {self.dept2_name}\nDepartment3 : {self.dept3_name}")
          
organization = Organization(org_name="KHIT", dept1_name="CSE", dept2_name="ECE",dept3_name="IT")

organization.display()
        