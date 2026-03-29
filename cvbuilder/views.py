from django.shortcuts import render , redirect

# Create your views here.
def index(request):
    return render(request,"index.html")

def maker(request):
    return render(request,"maker.html")

def about(request):
    return render(request,"about.html")

def cvform(request):
    if request.method == "POST":
        request.session['cv_data'] = {
            'name': request.POST.get('name'),
            'about': request.POST.get('about'),
            'education': request.POST.getlist('education[]'),
            'experience': request.POST.getlist('experience[]'),
            'skills': request.POST.getlist('skills[]'),
            'projects': request.POST.getlist('projects[]'),
            'email': request.POST.get('email'),
            'phone': request.POST.get('phone'),
            'github': request.POST.get('github'),
            'linkedin': request.POST.get('linkedin'),
        }

        return redirect('templates')

    return render(request, "cvform.html")

def portfolioform(request):
    return render(request,"portfolioform.html")

def templates(request):
    return render(request,"templates.html")

def cv1(request):
    return render(request,"cv1.html")

def cv2(request):
    return render(request,"cv2.html")

def cv3(request):
    return render(request,"cv3.html")

def cv4(request):
    return render(request,"cv4.html")

def templates_page(request):
    data = request.session.get('cv_data')
    return render(request, "templates.html", {'data': data})

def cv1render(request):
    data = request.session.get('cv_data')

    if not data:
        return redirect('maker')

    return render(request, "cv1render.html", {'data': data})
def cv2render(request):
    data = request.session.get('cv_data')

    if not data:
        return redirect('maker')

    return render(request, "cv2render.html", {'data': data})

def cv3render(request):
    data = request.session.get('cv_data')

    if not data:
        return redirect('maker')

    return render(request, "cv3render.html", {'data': data})

def cv4render(request):
    data = request.session.get('cv_data')

    if not data:
        return redirect('maker')

    return render(request, "cv4render.html", {'data': data})


def portfolio_form(request):
    if request.method == "POST":

        data = {
            'name': request.POST.get('name'),
            'about': request.POST.get('about'),
            'email': request.POST.get('email'),
            'phone': request.POST.get('phone'),
            'github': request.POST.get('github'),
            'linkedin': request.POST.get('linkedin'),
            'skills': [],
            'projects': []
        }

        # SKILLS
        skills = request.POST.getlist('skills')
        data['skills'] = [s for s in skills if s.strip() != ""]

        # PROJECTS
        names = request.POST.getlist('project_name')
        links = request.POST.getlist('project_link')
        descs = request.POST.getlist('project_desc')

        for i in range(len(names)):
            if names[i].strip() != "":   # ignore empty projects
                data['projects'].append({
                    'name': names[i],
                    'link': links[i],
                    'desc': descs[i]
                })

        # SESSION SAVE
        request.session['portfolio_data'] = data

        return redirect('portfolio_templates')

    return render(request, 'portfolioform.html')


def portfolio_templates(request):
    data = request.session.get('portfolio_data', {})
    return render(request, 'portfoliotemplates/porttemplates.html', {'data': data})
# views.py

def port1(request):
    return render(request, 'portfoliotemplates/port1.html')

def port1render(request):
    return render(request, 'portfoliotemplates/port1render.html', {'data': request.session.get('portfolio_data', {})})

def port2(request):
    return render(request, 'portfoliotemplates/port2.html')

def port2render(request):
    return render(request, 'portfoliotemplates/port2render.html', {'data': request.session.get('portfolio_data', {})})
