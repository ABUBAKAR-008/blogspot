from django.shortcuts import render, redirect, get_object_or_404
from .models import blog
from .form import blogform,userregistrationform
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login


def homeapp(request):
    return render(request, 'apphome.html')


def blog_list(request):
    blogs = blog.objects.all()
    return render(request, 'blog_list.html', {'blogs': blogs})

@login_required
def myblogs(request):
    blogs = blog.objects.filter(user=request.user)
    return render(request, 'myblogs.html', {'blogs': blogs})


@login_required
def create_blog(request):
    if request.method == "POST":
        form = blogform(request.POST, request.FILES)

        if form.is_valid():
            new_blog = form.save(commit=False)
            new_blog.user = request.user
            new_blog.save()

            return redirect('blog_list')

    else:
        form = blogform()

    return render(request, 'blogform.html', {'form': form})

@login_required
def edit_blog(request, blog_id):
    blog_obj = get_object_or_404(
        blog,
        pk=blog_id,
        user=request.user
    )

    if request.method == "POST":
        form = blogform(
            request.POST,
            request.FILES,
            instance=blog_obj
        )

        if form.is_valid():
            updated_blog = form.save(commit=False)
            updated_blog.user = request.user
            updated_blog.save()

            return redirect('blog_list')

    else:
        form = blogform(instance=blog_obj)

    return render(request, 'blogform.html', {'form': form})

@login_required
def blog_delete(request, blog_id):
    blog_obj = get_object_or_404(blog, pk=blog_id, user=request.user)
    if request.method == "POST":
        blog_obj.delete()
        return redirect("blog_list")
    return render(request, 'blog_delete_confirm.html', {'blog': blog_obj})




def register(request):
    if request.method == 'POST':
        form = userregistrationform(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('blog_list')
    else:
        form = userregistrationform()
    
    return render(request, 'registration/register.html', {'form': form})


