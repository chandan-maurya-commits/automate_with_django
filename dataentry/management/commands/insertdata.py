from django.core.management.base import BaseCommand
from dataentry.models import Student
# i want to add some data to database using custom command

class Command(BaseCommand):
    help = 'it will insert the data to the database'

    def handle(self, *args, **kwargs):
        #logic goes here
        dataset = [
            {'roll_no' : 1002, 'name' : 'abhi', 'age':21},
            {'roll_no' : 1006, 'name' : 'Michael', 'age':22},
            {'roll_no' : 1003, 'name' : 'raju', 'age':23},
            {'roll_no' : 1005, 'name' : 'neha', 'age':25},
              ]
        
        for data in dataset:
            roll_no = data['roll_no']
            existing_record = Student.objects.filter(roll_no = roll_no).exists()

            if not existing_record:
                Student.objects.create(roll_no= data['roll_no'],name =data['name'],age=data['age'])
            else:
                self.stdout.write(self.style.WARNING(f'Student with roll no {roll_no} already exists! '))
        
        self.stdout.write(self.style.SUCCESS('Data inserted successfully!'))
