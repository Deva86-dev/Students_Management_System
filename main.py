from user_fuction import *

print("create/use existing class room:")

standard = int(input('Enter the standard: '))
section = input('Enter the Section: ')

my_class = create_classroom(standard, section)

activate = True
while activate:
  try:
    function0 = int(input('''
Enter the function to perform:
  \t1. Add Students
  \t2. Update Mark
  \t3. Find Topper
  \t4. Show Data
  \t5. Find Student
  \t6. Delete Student
  \t7. exit
  '''))
  except ValueError:
    print("invalid function type, use number!")
  
  if function0 == 1:
    add_students(my_class)
    loop()
  
  elif function0 == 2:
    update_mark(my_class)
    loop()

  elif function0 == 3:
    topper(my_class)
    loop()
  
  elif function0 == 4:
    show_data(my_class)
    loop()
  
  elif function0 == 5:
    find_student(my_class)
    loop()
  
  elif function0 == 6:
    delete_student(my_class)
    loop()
  
  else:
    exit()