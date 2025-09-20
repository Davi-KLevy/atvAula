from django.shortcuts import render

def product_list(request):
    products = [
        {"id": 1, "name": "Product A", "price": 10.99, "description": "Description A"},
        {"id": 2, "name": "Product B", "price": 15.49, "description": "Description B"},
        {"id": 3, "name": "Product C", "price": 8.99, "description": "Description C"},
    ]
    return render(request, 'produtosAula/index.html', {'products': products})

def sobre(request):
    return render(request, 'produtosAula/sobre.html')