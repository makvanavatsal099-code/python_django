from django.contrib import admin
from.models import *

# Register your models here.
class BOK(admin.ModelAdmin):
    list_display = ['name','number','email','message']

admin.site.register(contactform,BOK)

admin.site.register(product)

admin.site.register(index) 

class OverBook(admin.ModelAdmin):
    list_display = ['name','phone','email','amount','message']
admin.site.register(Book,OverBook)