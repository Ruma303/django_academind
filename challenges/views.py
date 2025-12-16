from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse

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
    "dec": "Review a colleague's code",
}


def index(req):
    list_items = ""
    months = list(monthly_challenges.keys())

    for month in months:
        capitalized_months = month.capitalize()
        month_path = reverse("month-challenge", args=[month])
        list_items += f'<li><a href="{month_path}">{capitalized_months}</a></li>'
        response_data = f"<ul>{list_items}</ul>"
    return HttpResponse(response_data)


def month(request, month):
    if isinstance(month, str):
        try:
            challenge_text = monthly_challenges[month.lower()]
            response = f"<h1>{challenge_text}<h1>"
            return HttpResponse(f"{month.capitalize()} works!")
        except:
            return HttpResponseNotFound(f"<h1>{month} is not a valid value!<h1>")
    else:
        return HttpResponse(f"<h1>{month} is not supported!<h1>")


def month_by_number(request, month):
    months = list(monthly_challenges.keys())
    if month < 1 or month > len(months):
        return HttpResponseNotFound(f"<h1>{month} is not a valid value!<h1>")
    redirect_month = months[month - 1]
    # Usare reverse per risolvere la URL dinamicamente
    redirect_path = reverse("month-challenge", args=[redirect_month])
    return HttpResponseRedirect(redirect_path)
