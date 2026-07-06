# django_e19

# 1. Create the virtual environment (we will name the folder 'env')
venv : Python comes with a fantastic built-in tool
venv .
python -m venv env .

# 2. Activate it! (Your terminal prompt will change to show that you are inside it)

# If you are on Windows:
env\Scripts\activate .

# If you are on macOS / Linux:
source env/bin/activate

Managing dependencies with and requirements.txt : Now that we are inside our
isolated environment, we can safely install packages using pip (Python's package
installer) without affecting the rest of our computer.

# Save a list of all currently installed packages and their exact versions
pip freeze > requirements.txt .

# Later, if someone clones your project, they can recreate your exact environment instantly:
pip install -r requirements.txt

# Install Django
. pip install django .

# Create a new project named 'my_website' (the dot at the end means "in
this current folder")
. django-admin startproject my_website .

# Launching the development server
. python manage.py runserver

Understanding the difference:
● A Project is the entire website configuration (e.g., Amazon.com).
● An App is a specific, self-contained feature within that website (e.g.,
the shopping cart app, the user review app, the product catalog app).
● Creating an app and configuring INSTALLED_APPS: Let's create an app
for a blog.

# Create the 'blog' app
. python manage.py startapp blog

Now, we must tell our Project that this new app exists. Open and add it to the list:
. my_website/settings.py # my_website/settings.py

INSTALLED_APPS = [
'django.contrib.admin',
'django.contrib.auth',

# ... other default apps ...
'blog', # <-- We must register our new app here!
]

# Tamplates
A Django Template is exactly like that pre-printed invitation. It is a
standard HTML file sprinkled with special "Django logic" (variables and
tags) that act as placeholders. When a user requests a page, Django takes
this template, fills in the blanks with fresh data from your database, and
sends a complete HTML page to the user's browser.

1. Creating a Template
    your_app_name/templates/your_app_name/

    Let's create a simple template named hello.html:
    <!-- myapp/templates/myapp/hello.html -->
    <!DOCTYPE html>
    <html>
    <head>
        <title>My First Template</title>
    </head>
    <body>
        <h1>Welcome to my awesome Django app!</h1>
        <p>This page is powered by a template.</p>
    </body>
    </html>

    When you wire this view up to a URL, visiting that URL will display your
    HTML page!

2. Using a Template
    
Passing Data to a Template
A static HTML page is boring. Let's make it dynamic by passing data from
our Python view into our HTML template. We do this using a Context
Dictionary.
The View:
# myapp/views.py
from django.shortcuts import render
def profile_view(request):

# This is our context dictionary.
# Keys are the variable names in the template, values are the actual data.
context_data = {
    'username': 'SuperCoder99',
    'age': 25,
    'is_premium': True
}

# Pass the context as the third argument to render

return render(request,'myapp/profile.html', context_data)

The Template:
To output these variables in your HTML, use double curly braces {{ variable_name }}.

<!-- myapp/templates/myapp/profile.html -->
<h1>User Profile</h1>
<p>Welcome back, <strong>{{ username }}</strong>!</p>
<p>You are {{ age }} years old.</p>


<!-- empty case in python -->
<!-- 0 none empty string empty collection false -->