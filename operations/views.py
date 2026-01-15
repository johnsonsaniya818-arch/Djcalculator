from django.shortcuts import render

# Create your views here.

from django.views.generic import View

from django.http import JsonResponse

from django.views.decorators.csrf import csrf_exempt

from django.utils.decorators import method_decorator

from json import loads


@method_decorator(csrf_exempt,name="dispatch")
class AdditionView(View):

    def post(self,request,*args,**kwargs):

        data=loads(request.body)

        n1=data.get("num1")

        n2=data.get("num2")

        result=n1+n2

        return JsonResponse({"addition of two numbers":result})
    
@method_decorator(csrf_exempt,name="dispatch")
    
class MultiplicationView(View):

    def post(self,request,*args,**kwargs):

        data=loads(request.body)

        n1=data.get("num1")

        n2=data.get("num2")

        result=n1*n2

        return JsonResponse({"multiplication":result})
    
@method_decorator(csrf_exempt,name="dispatch")

class SubstractionView(View):

    def post(self,request,*args,**kwargs):

        data=loads(request.body)

        n1=data.get("num1")

        n2=data.get("num2")

        result=n1-n2

        return JsonResponse({"substracton result":result})
    
@method_decorator(csrf_exempt,name="dispatch")
    
class DivisionView(View):

    def post(self,request,*args,**kwargs):

        data=loads(request.body)

        n1=data.get("num1")

        n2=data.get("num2")

        result=n1/n2

        return JsonResponse({"division":result})
    
@method_decorator(csrf_exempt,name="dispatch")

class CubeView(View):

    def post(self,request,*args,**kwargs):

        data=loads(request.body)

        n=data.get("num")

        result=n*n*n

        return JsonResponse({"cube of number":result})
    
@method_decorator(csrf_exempt,name="dispatch")

class FactoralView(View):

    def post(self,request,*args,**kwargs):

        data=loads(request.body)

        n=data.get("num")

        f=data.get("fact")

        for i in range(1,n+1):

            f*=i

        return JsonResponse({"factorial":f})


       