from django import forms 
from .models import Post, Comment

class PostForm(forms.ModelForm):
    class Meta: 
        model = Post 
        fields = ['title' ,  'content']
        widgets = { 
            'title': forms.TextInput(attrs={'placeholder': 'Enter post title here...'}),
            'content': forms.Textarea(attrs={'placeholder': 'Write your post content here...', 'rows':5}),
        }
class CommentForm(forms.ModelForm): 
    class Meta: 
        model = Comment 
        fields = ['content']
        widgets = { 
            'content': forms.Textarea(attrs={'placeholder': 'Write your comment here...', 'rows':3})
        }