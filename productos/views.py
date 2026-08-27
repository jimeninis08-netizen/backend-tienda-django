from django.http import HttpResponse
from django.http import JsonResponse

def inicio(request):
    return HttpResponse('Modulo de productos activos!')

def acerca(request):
    return HttpResponse('API de jemplo de semana 3')

def api_productos(request):
    if request.method == 'GET':
        datos = [
            {'id':1, 'nombre':'Teclado'},
            {'id':2, 'nombre':'Mause'},
        ]
        return JsonResponse(datos, safe=False)
    
    return JsonResponse(
        {'error':'Metodo no permitido'},
         status=405
    )