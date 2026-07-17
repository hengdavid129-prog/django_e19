from django import forms

class CategoryForm(forms.Form):
    name = forms.CharField( required=True, 
                            max_length= 50, 
                            widget=forms.TextInput(
                            attrs={ 'class': 'form-control', 
                                    'placeholder': 'Category Name',
                            }),
                            error_messages= {
                                    'required': 'Category Name is required',
                                    'max_length': 'Category Name is too long'
                            })
    
