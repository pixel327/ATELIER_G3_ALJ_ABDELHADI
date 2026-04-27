from django.core.management.base import BaseCommand
from faker import Faker
from products.models import Category,Product
import random

class Command(BaseCommand):
    help = 'Génère les données fictives pour les produits'

    def handle(self, *args,**options):
        faker=Faker('fr_FR') #Utiliser la langue française 

        #créer 5 categorie
        categories = []

        for _ in range(5):
            name = faker.word().capitalize()
            slug = faker.slug(name)
            categorie = Category.objects.create(name=name,slug=slug)
            categories.append(categorie)
            self.stdout.write(f'Categorie cree avec succes:{name}')
        
        #creer des produits
        for i in range(8):
            Product.objects.create(name=faker.sentence(nb_words=4).replace('.',''), 
                                   description=faker.text(max_nb_chars=450),
                                   price=faker.random_int(0,100),
                                   category=random.choice(categories))
            self.stdout.write(f'Produits {i+1} créé avec succès')