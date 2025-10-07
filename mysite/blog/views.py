from django.http import Http404
from django.shortcuts import render, get_object_or_404

from .models import Post


#display all posts:

def post_list(request):
    posts=Post.published.all()
    return render(
        request,
        'blog/post/list.html',
        {'posts':posts}
    )

#display a single post:

def post_detail(request,id):
    #try:
        #post =Post.published.get(id=id)
    #except Post.DoesNotExist:
       # raise Http404("No Post found.")
    post = get_object_or_404(
        Post,
        id=id,
        status=Post.Status.PUBLISHED
    )
    return render(
        request,
        'blog/post/detail.html',
         {'post':post}
    )
