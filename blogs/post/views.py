from django.shortcuts import render,get_object_or_404,redirect
from .models import Blog,Comment
from django.http import HttpResponse

# Create your views here.
def post_view(request):
   if request.method == "POST":
      title=request.POST.get('title')
      post=request.POST.get('post')
      image=request.FILES.get('image')

      Blog.objects.create(title=title,post=post,image=image)
      return HttpResponse("Post is created")
   return render(request,'post/blog.html')

def comment_show(request, id):
    # Get the specific blog post
    post = get_object_or_404(Blog, id=id)
    
    # Get all comments linked to this post
    comments = Comment.objects.filter(comment=post)

    # Handle new comment submission
    if request.method == "POST":
        comment_text = request.POST.get('add_comments')
        Comment.objects.create(comment=post, add_comments=comment_text)
        return redirect('comment_post', id=post.id)

    return render(request, 'post/comment.html', {'post': post, 'comments': comments})
      
def post_show(request):
   if request.method == "GET":
      blogs=Blog.objects.all()
      
   return render(request,'post/all_blog.html',{'blogs':blogs})

def update_post(request,id):
   blogs=get_object_or_404 (Blog,id=id)
   if request.method == "POST":
      new_title=request.POST.get('title')
      new_post=request.POST.get('post')

      blogs.title=new_title
      blogs.post=new_post
      blogs.save()
      return HttpResponse("Updated")
   return render(request,'post/update.html',{'blogs':blogs})

def delete_post(request,id):
   blogs=get_object_or_404(Blog,id=id)
   if request.method =="POST":
      blogs.delete()
      return HttpResponse("Deleted")
   return redirect(request,'post')


      
      

