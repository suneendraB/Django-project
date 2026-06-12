from rest_framework import serializers
from .models import Blog,Comment

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'  


class BlogSerializer(serializers.ModelSerializer):
    # nested serializer to get the comments related to a blog post
    # comments - this name - actually to be brought from the related_name in the Comment model - which is 'comments' in this case
    
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Blog
        fields = '__all__'   