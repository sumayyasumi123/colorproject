from django.shortcuts import render
def color_form(request):
    if request.method == "POST":
        name = request.POST.get("name")
        color = request.POST.get("color")

        return render(request, "result.html", {
            "formdata": request.POST,
            "name": name,
            "color": color
           
        })

    return render(request, "form.html")

