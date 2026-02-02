from django.shortcuts import render

# Calling the render function when taking in a rquest
# The request represents the HTTP request given by server

def index(request): 
    return render(request, 'home/index.html')

def about(request): 
    template_data ={}
    template_data['title'] = 'About'
    return render (request, 'home/about.html',{'template_date': template_data})


