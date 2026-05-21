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