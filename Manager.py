import pandas as pd
import os

class DataManager:
  """
  A module to manage students data
  """

  def __init__(self, standard, class_section):
    """
    Intializing the class room
    """

    self.standard = standard
    self.class_section = class_section
    
    self.file_name = f'class_{self.standard}{self.class_section.title()}.xlsx'
    if os.path.exists(self.file_name):
      self.df = pd.read_excel(self.file_name)
    else:
      self.df = pd.DataFrame(columns=['roll_number', 'name', 'total_mark'])
      self.save_to_excel()

    self.class_name = f"{standard}{class_section.title()}"
  
  def save_to_excel(self):
    try:
      self.df.to_excel(self.file_name, index=False)
    except Exception as e:
      print(f'error {e}')

  def add_students(self, roll_number, student_name, total_marks):
    """
    Adding students data to the class
    """

    if (self.df['roll_number'] == roll_number).any():
      return False
    else:
      data = {
        'name': student_name.title(),
        'roll_number': roll_number,
        'total_mark': total_marks
      }

      self.df.loc[len(self.df)] = data
      self.save_to_excel()
      return True

  def update_mark(self, roll_number, mark):
    """
    Updating fuctions
    """

    if (self.df['roll_number'] == roll_number).any():
      self.df.loc[self.df["roll_number"] == roll_number, 'total_mark'] = mark
      self.save_to_excel()

      return True
    return False

  def topper(self):
    """
    Finding topper of the class
    """

    if self.df.empty:
      return False
    else:
      topper_name = self.df.loc[self.df['total_mark'].idxmax(), 'name']
      topper_score = self.df.loc[self.df['total_mark'].idxmax(), 'total_mark']

      return {
        'name': topper_name,
        'score': topper_score
      }
  
  def show_data(self):
    """
    Show all data
    """
    return self.df

  def find_student(self, roll_number):
    """
    Search for student data
    """

    if (self.df['roll_number'] == roll_number).any():
      print(self.df.loc[self.df['roll_number'] == roll_number])
    else:
      print('Roll number not found')

  def delete_student(self, roll_number):
    exists = (self.df['roll_number'] == roll_number).any()

    if not exists:
        return False

    self.df = self.df[self.df['roll_number'] != roll_number]
    self.df.reset_index(drop=True, inplace=True)
    self.save_to_excel()
    
    return True