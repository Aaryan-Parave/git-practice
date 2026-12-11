from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

# def members(request):
#     return HttpResponse("This is Test Of the models")

def members(request):
    template = loader.get_template('FirstHTML.html')
    return HttpResponse(template.render())