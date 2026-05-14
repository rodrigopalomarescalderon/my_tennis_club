from django.http import HttpResponse
from django.template import loader
from .models import Member
from django.db.models import Q

def members(request):
    mymembers = Member.objects.all().values()
    template = loader.get_template("all_members.html")
    context = {
        "mymembers": mymembers,
    }
    return HttpResponse(template.render(context, request))

def details(request, slug):
    mymember = Member.objects.get(slug=slug)
    template = loader.get_template('details.html')
    context = {
        'mymember' : mymember,
    }
    return HttpResponse(template.render(context, request))

def main(request):
    template = loader.get_template("main.html")
    return HttpResponse(template.render())

def testing(request):
    template = loader.get_template("template.html")
    context = {
        'fruits': ["Apple", 'Banana', "Cherry"], 
    }
    return HttpResponse(template.render(context, request))

def testing2(request):
    template = loader.get_template("sintaxis/variables/template2.html")
    context = {
        'firstname': 'Linus', 
    }
    return HttpResponse(template.render(context, request))

def testing3(request):
    template = loader.get_template('sintaxis/variables/template3.html')
    return HttpResponse(template.render())

def testing4(request):
    mymembers = Member.objects.all().values()
    template = loader.get_template('sintaxis/variables/template4.html')
    context = {
        'mymembers': mymembers,
    }
    return HttpResponse(template.render(context, request))

def testing5(request):
    template = loader.get_template('sintaxis/etiquetas/template5.html')
    context = {
        'greeting': 1,
    }
    return HttpResponse(template.render(context, request))

def testing6(request):
    mymembers = Member.objects.all().values()
    template = loader.get_template('sintaxis/etiquetas/template6.html')
    context = {
        'mymembers': mymembers,
    }
    return HttpResponse(template.render(context, request))

def testing7(request):
    template = loader.get_template('sintaxis/etiquetas/autoescape/template7.html')
    context = {
        'heading': "Hello <i>my</i> World!",
    }
    return HttpResponse(template.render(context, request))

def testing8(request):
    template = loader.get_template('sintaxis/etiquetas/autoescape/template8.html')
    context = {
        'heading': "Hello <i>my</i> World!",
    }
    return HttpResponse(template.render(context, request))

def testing9(request):
    template = loader.get_template('sintaxis/etiquetas/block/mymaster.html')
    return HttpResponse(template.render())

def testing10(request):
    template = loader.get_template('sintaxis/if_else/template10.html')
    context = {
        'greeting': 3,
    }
    return HttpResponse(template.render(context, request))

def testing11(request):
  template = loader.get_template('sintaxis/if_else/template11.html')
  context = {
    'greeting': 2,
  }
  return HttpResponse(template.render(context, request))  

def testing12(request):
  template = loader.get_template('sintaxis/if_else/template12.html')
  context = {
    'greeting': 2,
  }
  return HttpResponse(template.render(context, request))

def testing13(request):
    template = loader.get_template('sintaxis/if_else/template13.html')
    context = {
        'greeting': 2,
    }
    return HttpResponse(template.render(context, request))

def testing14(request):
    template = loader.get_template('sintaxis/if_else/template14.html')
    context = {
        'greeting': 2,
    }
    return HttpResponse(template.render(context, request))

def testing15(request):
    template = loader.get_template('sintaxis/if_else/template15.html')
    context = {
        'greeting': 2,
    }
    return HttpResponse(template.render(context, request))


def testing16(request):
    template = loader.get_template('sintaxis/if_else/template16.html')
    context = {
        'greeting': 2,
    }
    return HttpResponse(template.render(context, request))

def testing17(request):
    template = loader.get_template('sintaxis/if_else/template17.html')
    context = {
        'greeting': 2,
    }
    return HttpResponse(template.render(context, request))

def testing18(request):
    template = loader.get_template('sintaxis/if_else/template18.html')
    context = {
        'greeting': 1,
        'day': "Friday",
    }
    return HttpResponse(template.render(context, request))

def testing19(request):
    template = loader.get_template('sintaxis/if_else/template19.html')
    context = {
        'greeting': 1,
    }
    return HttpResponse(template.render(context, request))

def testing20(request):
    template = loader.get_template('sintaxis/if_else/template20.html')
    context = {
        'greeting': 5,
        "day": "Friday",
    }
    return HttpResponse(template.render(context, request))

def testing21(request):
    template = loader.get_template('sintaxis/if_else/template21.html')
    context = {
        "fruits": ['Apple', "Banana", "Cherry"]
    }
    return HttpResponse(template.render(context, request))

def testing22(request):
    template = loader.get_template('sintaxis/if_else/template22.html')
    context = {
        'fruits': ['Apple', "Banana", 'Cherry'],
    }
    return HttpResponse(template.render(context, request))

def testing23(request):
  template = loader.get_template('sintaxis/if_else/template23.html')
  context = {
    'x': ['Apple', 'Banana', 'Cherry'], 
    'y': ['Apple', 'Banana', 'Cherry'], 
  }
  return HttpResponse(template.render(context, request)) 

def testing24(request):
    template = loader.get_template('sintaxis/if_else/template24.html')
    context = {
        'x': ['Apple', 'Banana', 'Cherry'],
        'y': ['Apple', 'Banana', 'Cherry'],
    }
    return HttpResponse(template.render(context, request))

def testing25(request):
    template = loader.get_template("sintaxis/if_else/template25.html")
    context = {
        'x': ["Apple", "Banana", "Cherry"],
        'y': ["Apple", 'Banana', 'Cherry'],
    }
    return HttpResponse(template.render(context, request))

def testing26(request):
    template = loader.get_template("sintaxis/if_else/template26.html")
    context = {
        'x': ['Apple', 'Banana', 'Cherry'],
        'y': ["Apple", "Banana", 'Cherry'],
    }
    return HttpResponse(template.render(context, request))

def testing27(request):
    template = loader.get_template('sintaxis/bucle_for/for_loops/template27.html')
    context = {
        'fruits': ['Apple', 'Banana', 'Cherry'],
    }
    return HttpResponse(template.render(context, request))

def testing28(request):
    template = loader.get_template('sintaxis/bucle_for/for_loops/template28.html')
    context = {
        'cars': [
          {
            'brand': 'Ford',
            'model': 'Mustaang',
            'year': '1964',  
          },
          {
            'brand': 'Ford',
            'model': 'Bronco',
            'year': '1970',
          },
          {
            'brand': 'Volvo',
            'model': 'P1800',
            'year': '1964',
          }]
    }
    return HttpResponse(template.render(context, request))

def testing29(request):
    mymembers = Member.objects.all().values()
    template  = loader.get_template('sintaxis/bucle_for/data_model/template29.html')
    context = {
        'members': mymembers,
    }
    return HttpResponse(template.render(context, request))

def testing30(request):
    mymembers = Member.objects.all().values()
    template = loader.get_template('sintaxis/bucle_for/reversed/template30.html')
    context = {
        'members' : mymembers,
    }
    return HttpResponse(template.render(context, request))

def testing31(request):
    template = loader.get_template('sintaxis/bucle_for/empty/template31.html')
    context = {
        'emptytestobject': [],
    }
    return HttpResponse(template.render(context, request))

def testing32(request):
    template = loader.get_template("sintaxis/bucle_for/empty/template32.html")
    context = {
        'fruits': ['Apple', 'Banana', 'Cherry'],
    }
    return HttpResponse(template.render(context, request))

def testing33(request):
    template = loader.get_template('sintaxis/bucle_for/loop_variables/forloop.counter/template33.html')
    context = {
        'fruits': ['Apple', 'Banana', 'Cherry', 'Oranges', 'kiwi'],
    }
    return HttpResponse(template.render(context, request))

def testing34(request):
    template = loader.get_template('sintaxis/bucle_for/loop_variables/forloop.counter0/template34.html')
    context = {
        'fruits': ['Apple', 'Banana', 'Cherry', 'Oranges', 'Kiwi'],
    }
    return HttpResponse(template.render(context, request))

def testing35(request):
    template = loader.get_template('sintaxis/bucle_for/loop_variables/forloop.first/template35.html')
    context = {
        'fruits': ['Apple', 'Banana', 'Cherry', 'Orange', 'Kiwi'],
    }
    return HttpResponse(template.render(context, request))

def testing36(request):
    template = loader.get_template('sintaxis/bucle_for/loop_variables/forloop.last/template36.html')
    context = {
        'fruits': ['Apple', 'Banana', 'Cherry', 'Kiwi'],
    }
    return HttpResponse(template.render(context, request))

def testing37(request):
    template = loader.get_template('sintaxis/bucle_for/loop_variables/forloop.revcounter/template37.html')
    context = {
        'fruits': ["Apple", "Banana", "Cherry", "Orenges", "Kiwi"],
    }
    return HttpResponse(template.render(context, request))

def testing38(request):
    template = loader.get_template('sintaxis/bucle_for/loop_variables/forloop.revcounter0/template38.html')
    context = {
        'fruits': ['Apple', 'Banana', 'Cherry', 'Oranges', 'Kiwi'],
    }
    return HttpResponse(template.render(context, request))

def testing39(request):
    template = loader.get_template('sintaxis/comentario/comments/template39.html')
    return HttpResponse(template.render())

def testing40(request):
    template = loader.get_template('sintaxis/comentario/comment_description/template40.html')
    return HttpResponse(template.render())

def testing41(request):
    template = loader.get_template('sintaxis/comentario/smaller_comments/template41.html')
    return HttpResponse(template.render())

def testing42(request):
    template = loader.get_template('sintaxis/comentario/comment_views/template42.html')
    #conttext = {
    #    'var1': 'John',
    #}
    return HttpResponse(template.render())

def testing43(request):
    template = loader.get_template('sintaxis/include_tag/include/template43.html')
    return HttpResponse(template.render())

def testing44(request):
    template = loader.get_template('sintaxis/include_tag/variables_include/template44.html')
    return HttpResponse(template.render())

def testing45(request):
    mydata = Member.objects.all()
    template = loader.get_template('QuerySet/template45.html')
    context = {
        'mymembers': mydata,
    }
    return HttpResponse(template.render(context, request))

def testing46(request):
    mydata = Member.objects.all().values()
    template = loader.get_template('QuerySet/QuerySet-Get_Data/values()_Method/template46.html')
    context = {
        "mymembers": mydata,
    }
    return HttpResponse(template.render(context, request))

def testing47(request):
    mydata = Member.objects.values_list('firstname')
    template = loader.get_template("QuerySet/QuerySet-Get_Data/Return_Specific_Columns/template47.html")
    context = {
        'mymembers':mydata,
    }
    return HttpResponse(template.render(context, request))

def testing48(request):
    mydata = Member.objects.filter(firstname='Emil').values()
    template = loader.get_template('QuerySet/QuerySet-Get_Data/return_specific_rows/template48.html')
    context = {
        'mymembers': mydata,
    }
    return HttpResponse(template.render(context, request))

def testing49(request):
    mydata = Member.objects.filter(firstname='Emil').values()
    template = loader.get_template("QuerySet/QuerySet_Filter/template49.html")
    context = {
        "mymembers": mydata,
    }
    return HttpResponse(template.render(context, request))

def testing50(request):
    mydata = Member.objects.filter(lastname='Refsnes', id=2).values()
    template = loader.get_template("QuerySet/QuerySet_Filter/And/template50.html")
    context = {
        'mymembers': mydata,
    }
    return HttpResponse(template.render(context, request))

def testing51(request):
    mydata = Member.objects.filter(firstname="Emil").values() | Member.objects.filter(firstname="Tobias").values()
    template = loader.get_template('QuerySet/QuerySet_Filter/Or/template51.html')
    context = {
        'mymembers': mydata,
    }
    return HttpResponse(template.render(context, request))

def testing52(request):
    mydata = Member.objects.filter(firstname__startswith='L').values()
    template = loader.get_template("QuerySet/QuerySet_Filter/Field_Lookups/template52.html")
    context ={
        'mymembers': mydata,
    }
    return HttpResponse(template.render(context, request))

def testing53(request):
    mydata = Member.objects.all().order_by('firstname').values()
    template = loader.get_template("QuerySet/QuerySet_Order_By/template53.html")
    context = {
        'mymembers': mydata,
    }
    return HttpResponse(template.render(context, request))

def testing54(request):
    mydata = Member.objects.all().order_by('-firstname').values()
    template = loader.get_template('QuerySet/QuerySet_Order_By/Descending_Order/template54.html')
    context = {
        'mymembers': mydata,
    }
    return HttpResponse(template.render(context, request))

def testing55(request):
    mydata = Member.objects.all().order_by('lastname', '-id').values()
    template = loader.get_template('QuerySet/QuerySet_Order_By/Multiple_Order_Bys/template55.html')
    context ={
        'mymembers': mydata,
    }
    return HttpResponse(template.render(context, request))

def testing56(request):
    template = loader.get_template("Static_Files/template56.html")
    context = {
        'fruits': ["Apple", 'Banana', "Cherry"], 
    }
    return HttpResponse(template.render(context, request))

def testing57(request):
    template = loader.get_template("Static_Files/template57.html")
    context = {
        'fruits': ['Apple', 'Banana', 'Cherry'],
    }
    return HttpResponse(template.render(context, request))

# Create your views here.
