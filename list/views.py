from django.shortcuts import render

# Create your views here.

# A function for the index.html page
def homepage(request):
    return render(request, "index.html")

##the page one lands on first
def contextpage(request):
    context = {
        "name" : "Precious",
        "age" : 20,
        "hasGraduated" : True
    }
    return render(request, "contextget.html", context)


##for the calculator page 
def calcPost(request):
    """
    we have check if its a post request by using an if statement.

    """
    if request.method == "POST":
        form_data = request.POST

        vehicle_price = form_data.get('price')
        vehicle_price_amount = int(vehicle_price)
        tax = 0.33 
        total_tax = vehicle_price_amount * tax
        total = vehicle_price_amount + total_tax
##BUild a context value, which is value for te user
        context= {
            "calculated" : True,
            "vehicle_price" : vehicle_price,
            "tax" : "0.33",
            "total_tax" : total_tax,
            "total" : total

        }
        ##using two renders because the other is indentated to the function
        return render(request, "calcpost.html", context)
    

    return render(request, "calcpost.html")

##This is for calculating treasury bills and bonds interest rates to ease peoples understanding of it

def treasurypage(request):
    context = {}
    if request.method == "POST":
        form_data = request.POST
        bb_amount = int(form_data.get('amount'))
        bond_period = form_data.get('bond_period')

        # interest rates in decimals
        rates = {
            "3": 0.16,
            "10": 0.1715,
            "20": 0.1795,
        }

        rate = rates.get(bond_period, 0)
        annual_interest = bb_amount * rate
        semi_annual_interest = annual_interest / 2
        total = bb_amount + annual_interest  # after 1 year

        context = {
            "calculated": True,
            "bb_amount1": bb_amount,
            "rate": f"{rate*100:.2f}%",
            "rate_decimal": rate,
            "semi_annual_interest": round(semi_annual_interest, 2),
            "annual_interest": round(annual_interest, 2),
            "total": round(total, 2),
        }
        
        return render(request, "bills_bonds.html", context)


    return render(request, "bills_bonds.html")
