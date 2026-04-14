from Manager import DataManager

def create_classroom(standard, section):

  class_room = DataManager(standard, section)

  return class_room
  
def add_students(class_room):
  
  roll_number = input("Enter the roll number: ")
  name = input('Enter the Student name: ')

  try:
    mark = int(input('Enter his/her mark: '))
  except ValueError:
    print("invalid mark type, use number!")
    return
  
  if mark >= 0:
    if  class_room.add_students(roll_number, name, mark):
      print('Your student was added successfully!')
    
    else:
      print('roll number already exit, roll number must be unique')
  
  else:
    print('Mark can not be negative')

def update_mark(class_room):
  roll_number = input("Enter the roll number: ")
  try:
    mark = int(input('Enter the new mark: '))
  except ValueError:
    print("invalid mark type, use number!")
    return
  
  if class_room.update_mark(roll_number, mark):
    print(f'Mark for {roll_number} updated successfully')
  
  else:
    print('Roll number not found')

def topper(class_room):
  result = class_room.topper()

  if not result:
    print("The class room is empty, please enter the data first")
  
  else:
    print(f"{result['name']} - {result['score']}")

def show_data(class_room):
  print(class_room.show_data())

def find_student(class_room):
  roll_number = input("Enter the roll number: ")
  
  class_room.find_student(roll_number)

def delete_student(class_room):
  roll_number = input("Enter the roll number: ")
  result = class_room.delete_student(roll_number)

  if not result:
    print('Roll number not found')
  else:
    print('Data with specified roll number was deleted successfully')

def loop():
  ch = input('Do you want to go menu page? y/n')

  if ch == 'y':
    pass
  else:
    exit()