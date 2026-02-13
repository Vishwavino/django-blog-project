from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.urls import reverse
# Create your views here.
posts =[
        {'id':1,'title':'post 1','content':'content of post 1'},
        {'id':2,'title':'post 2','content':'content of post 2'},
      #   {'id':3,'title':'post 3','content':'content of post 3'},
      #   {'id':4,'title':'post 4','content':'content of post 4'},
      #   {'id':5,'title':'post 5','content':'content of post 5'},
      #   {'id':6,'title':'post 6','content':'content of post 6'},

]
def index (request):
   blog_title = "latest posts"
   # return HttpResponse("Hello,welcome to the blog index page!")
   return render(request,'blog/index.html',{'blog_title':blog_title,'posts':posts})

def detail (request, post_id):
   #static data
   post = next((item for item in posts if item ['id'] ==int(post_id)), None)
   
   # return HttpResponse(f"You're looking at blog post {post_id}.")
   return render(request,'blog/detail.html',{'post':posts})

def old_url_redirect (request):
   return redirect(reverse("blog:new_page_url")) 

def new_url_view (request):
   return HttpResponse("this is the new url")