from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Account, Thread, Comment
from django.shortcuts import render, redirect, get_object_or_404
from django.db import connection
from types import SimpleNamespace


@login_required
def homePageView(request):
    threads = Thread.objects.all().order_by("-created_at")

    return render(request, "index.html", {
        "threads": threads
    })


@login_required
def add_thread(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        content = request.POST.get("content", "").strip()

        if title and content:
            thread = Thread.objects.create(
                title=title,
                content=content,
                author=request.user
            )

            return redirect("thread_detail", thread_id=thread.id)

    return redirect("home")


@login_required
def threadDetailView(request, thread_id):
    thread = get_object_or_404(Thread, id=thread_id)

    if request.method == "POST":
        content = request.POST.get("content", "").strip()

        if content:
            Comment.objects.create(
                thread=thread,
                author=request.user,
                content=content
            )

            return redirect("thread_detail", thread_id=thread.id)

    comments = thread.comments.all().order_by("-created_at")

    return render(request, "thread.html", {
        "thread": thread,
        "comments": comments
    })

@login_required
def edit_thread(request, thread_id):

    # VULNERABLE VERSION:
    # Retrieves the thread without checking ownership.
    thread = get_object_or_404(Thread, id=thread_id)

    # FIXED VERSION:
    # Only allows the author of the thread to access it.
    # thread = get_object_or_404(
    #     Thread,
    #     id=thread_id,
    #     author=request.user
    # )

    if request.method == "POST":
        thread.title = request.POST.get("title", "").strip()
        thread.content = request.POST.get("content", "").strip()
        thread.save()

        return redirect("thread_detail", thread_id=thread.id)

    return render(request, "edit_thread.html", {
        "thread": thread
    })

# @login_required
# def search_threads(request):
#     query = request.GET.get("q", "")

#     # VULNERABLE VERSION:
#     sql = f"""
#         SELECT id
#         FROM polls_thread
#         WHERE title LIKE '%{query}%'
#     """

#     with connection.cursor() as cursor:
#         cursor.execute(sql)
#         thread_ids = [row[0] for row in cursor.fetchall()]

#     threads = Thread.objects.filter(id__in=thread_ids)

#     return render(request, "search_results.html", {
#         "threads": threads,
#         "query": query
#     })

    # FIXED VERSION:
    # threads = Thread.objects.filter(title__icontains=query)
    # return render(request, "search_results.html", {
    #     "threads": threads,
    #     "query": query
    # })

@login_required
def search_threads(request):
    query = request.GET.get("q", "")

    # VULNERABLE VERSION:
    sql = """
        SELECT
            polls_thread.id,
            polls_thread.title,
            polls_thread.content,
            auth_user.username
        FROM polls_thread
        JOIN auth_user
            ON polls_thread.author_id = auth_user.id
        WHERE polls_thread.title LIKE '%""" + query + """%'
    """

    with connection.cursor() as cursor:
        cursor.execute(sql)
        rows = cursor.fetchall()

    threads = [
        SimpleNamespace(
            id=row[0],
            title=row[1],
            content=row[2],
            author=SimpleNamespace(username=row[3])
        )
        for row in rows
    ]

    return render(request, "search_results.html", {
        "threads": threads,
        "query": query
    })

    # FIXED VERSION:
    # threads = Thread.objects.filter(title__icontains=query)
    # return render(request, "search_results.html", {
    #     "threads": threads,
    #     "query": query
    # })