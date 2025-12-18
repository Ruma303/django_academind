from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse
from django.template.loader import render_to_string

monthly_challenges = {
    "jan": "Write a function to calculate the sum of all numbers in a list",
    "feb": "Implement a sorting algorithm",
    "mar": "Solve a programming puzzle",
    "apr": "Write a unit test for a function",
    "may": "Optimize a slow-performing function",
    "jun": "Learn a new programming language",
    "jul": "Debug a tricky bug",
    "aug": "Write a docstring for a function",
    "sep": "Implement a data structure",
    "oct": "Write a blog post about a programming topic",
    "nov": "Participate in a coding challenge",
    "dec": None,
}


def index(req):
    list_items = ""
    months = list(monthly_challenges.keys())
    return render(req, "challenges/index.html", {"months": months})


def month(request, month):
    try:
        challenge_text = monthly_challenges[month.lower()]
        return render(request, "challenges/challenges.html", {
            "text": challenge_text,
            "month_name": month
        })
    except:
        return HttpResponseNotFound(f"<h1>{month} is not a valid value!<h1>")


def month_by_number(request, month):
    months = list(monthly_challenges.keys())
    if month < 1 or month > len(months):
        return HttpResponseNotFound(f"<h1>{month} is not a valid value!<h1>")
    redirect_month = months[month - 1]
    # Usare reverse per risolvere la URL dinamicamente
    redirect_path = reverse("month-challenge", args=[redirect_month])
    return HttpResponseRedirect(redirect_path)
