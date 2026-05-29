from django.core.management.base import BaseCommand, CommandError
# from dataentry.models import Student
from django.apps import apps
import csv

# proposed command  -- python manage.py impordata file_path model_name

class Command(BaseCommand):
    help = "import data from CSV file"

    def add_arguments(self, parser):
        parser.add_argument('file_path', type = str, help = 'path to the CSV file')
        parser.add_argument('model_name', type=str, help= 'name of the model')

    def handle(self, *args, **kwargs):
        #logic goes here
        file_path = kwargs['file_path']
        model_name = kwargs['model_name'].capitalize()

        # search for model accross all installed apps
        model = None
        for app_config in apps.get_app_configs():
            # try tosearch for the model
            try:
                model = apps.get_model(app_config.label, model_name)
                break # top searching once the model ids found
            except LookupError:
                continue # model not found n this app, continue searching in next app.
        
        if not model:
            raise CommandError(f'Model "{model_name}" not found in any app')


        with open(file_path, 'r' ) as file:
            reader = csv.DictReader(file)
          

            for row in reader:
                model.objects.create(**row)
        self.stdout.write(self.style.SUCCESS('Data imported from csv successfully!'))
