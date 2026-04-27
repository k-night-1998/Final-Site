from django.shortcuts import render

def home(request):
    context = {
        "name": "Kaleb",
        "posts": [
            "Learning Django Templates",
            "Working with Dynamic Data",
            "Template Extending is Powerful"
        ]
    }
    return render(request, "blog/post_list.html", context)