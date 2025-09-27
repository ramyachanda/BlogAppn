from django.shortcuts import render,get_object_or_404
from myapp. models import  Post
from django.core.paginator import PageNotAnInteger,Paginator,EmptyPage
from django.core.mail import send_mail
from myapp.forms import EmailSendForm
from myapp.forms import CommentForm
from myapp.models import Comment
from taggit.models import Tag
# Create your views here.
def Post_ListView(request,tag_slug=None):
    post_list=Post.objects.all()
    tag=None
    if tag_slug:
        tag=get_object_or_404(Tag,slug=tag_slug)
        post_list=post_list.filter(tags__in=[tag])

    paginator=Paginator(post_list,2)
    page_number=request.GET.get('page')
    try:
        post_list=paginator.page(page_number)
    except PageNotAnInteger:
        post_list=paginator.page(1)
    except EmptyPage:
        post_list=paginator.page(paginator.num_pages)
    return render(request,'post_list.html',{"post_list":post_list,'tag':tag})

def Post_DisplayView(request,tag_slug=None):
    post_list=Post.objects.all()

    paginator=Paginator(post_list,3)
    page_number=request.GET.get('page')
    try:
        post_list=paginator.page(page_number)
    except PageNotAnInteger:
        post_list=paginator.page(1)
    except EmptyPage:
        post_list=paginator.page(paginator.num_pages)
    return render(request,'display.html',{"post_list":post_list})

def post_detail_view(request,year,month,day,post):
    post=get_object_or_404(Post,slug=post,
                           publish__year=year,
                           publish__month=month,
                           publish__day=day
                           )
    comments=post.comments.filter(active=True)
    csubmit=False
    if request.method=='POST':
        form=CommentForm(data=request.POST)
        if form.is_valid():
            newcomment=form.save(commit=False)
            newcomment.post = post
            newcomment.save()
            csubmit=True
    else:
        form=CommentForm()

    return render(request,'post_detail.html',{'post':post,'form':form,'comments':comments,'csubmit':csubmit})

def mail_send_View(request,id):
    post=get_object_or_404(Post,id=id,status='published')
    sent=False
    if request.method=='POST':
        form=EmailSendForm(request.POST)
        if form.is_valid():
            cd=form.cleaned_data
            send_mail('subject','message','python6656@gmail.com',[cd['to']])
            sent=True
    else:
     form=EmailSendForm()
    return render(request,'sharebymail.html',{'form':form,'post':post,'sent':sent})






