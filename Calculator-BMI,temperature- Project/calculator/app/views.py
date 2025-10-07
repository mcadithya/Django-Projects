from django.shortcuts import render
from django.views import View
# Create your views here.
class HomeView(View):

    def get(self,request,*args,**kwargs):

        data={"page":"home"}

        return render(request,'app/home.html',data)
    

class CalculatorView(View):

    def get(self,request,*args,**kwargs):
        
        data={"page":"calculator"}

        return render(request,'app/calculator.html',data)

    def post(self,request,*args,**kwargs):

        operation=request.POST.get('operation')
        
        try:
            result=eval(operation)
        except:
            result="invalid input"

        data={"result":result}

        return render(request,'app/calculator.html',context=data)
    

class BMIView(View):

    def get(self,request,*args,**kwargs):

        data={"page":"bmi"}

        return render(request,'app/bmi.html',data)
   
    def post(self,request,*args,**kwargs):

        weight =request.POST.get('weight')

        height =request.POST.get("height")
        
        if weight and height :

            height_float = float(height)

            weight_float = float(weight)

            bmi = round(weight_float/(height_float/100)**2, ndigits=2)

            if bmi<16:
                status="Severe Thinness"

            elif 16<=bmi<17:

                status="Moderate Thinness"

            elif 17<=bmi<18.5:

                status="Mild Thinness"

            elif 18.5<=bmi<25:

                status="Normal"

            elif 25<=bmi<30:

                status="Overweight"

            elif 30<=bmi<35:

                status="obese Class I"

            elif 35<=bmi<40:

                status="obese Class II"

            elif bmi>40:

                status="obese Class III"

            data={"bmi":bmi,"status":status,'weight':weight,'height':height}

        return render(request,"app/bmi.html",context=data)
    
class TemparetureView(View):
    def get(self,request,*args,**kwargs):

        data={"page":"tempareture"}

        return render(request,'app/tempareture.html',data)
    
    def post(self,request,*args,**kwargs):

        input_temp=request.POST.get("tempareture")
        temp = float(request.POST.get("tempareture"))
        unit = request.POST.get("unit")
        print(temp,unit)
        if unit == "celsius":
            celsius = temp
            fahrenheit = (temp * 9/5) + 32
            kelvin = temp + 273.15
        
        elif unit == "fahrenheit":
            celsius = (temp - 32) * 5/9
            fahrenheit = temp
            kelvin = (temp - 32) * 5/9 + 273.15
        
        else:
            celsius = temp - 273.15
            fahrenheit = (temp - 273.15) * 9/5 + 32
            kelvin = temp

        result = {
            "celsius": round(celsius, 2),
            "fahrenheit": round(fahrenheit, 2),
            "kelvin": round(kelvin, 2),
            'temp':input_temp
        }
        print(result)
        return render(request,'app/tempareture.html',result)

