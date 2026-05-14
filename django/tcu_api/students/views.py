from django.http import JsonResponse
from django.shortcuts import render

from .odoo_client import get_student_by_identification, get_periodos

def index(request):
    return render(request, "students/index.html")

def student_search(request):
    identification = request.GET.get("identification")

    if not identification:
        return JsonResponse(
            {"error": "identification requerida"},
            status=400
        )

    student = get_student_by_identification(identification)

    if not student:
        return JsonResponse(
            {"error": "Estudiante no encontrado"},
            status=404
        )

    return JsonResponse(student)
    
from django.views.decorators.csrf import csrf_exempt


def periodos_list(request):
    data = get_periodos()
    return JsonResponse(data, safe=False)
    
@csrf_exempt 
def update_solicitud(request):
    if request.method == "POST":

        solicitud_id = request.POST.get("id")

        data = {
            "telefono_estudiante": request.POST.get("phone"),
            "correo_estudiante": request.POST.get("email"),
            "tcu_place": request.POST.get("tcu_place"),
            "responsible": request.POST.get("responsible"),
            "periodo_id": int(request.POST.get("periodo_id"))  #enviar periodo como int
            if request.POST.get("periodo_id") else False,
        }

        # PDFs (base64)
        file1 = request.FILES.get("pdf1")
        file2 = request.FILES.get("pdf2")

        if file1:
            import base64

            data["document_1"] = base64.b64encode(file1.read()).decode()
            data["document_1_name"] = file1.name

        if file2:
            import base64

            data["document_2"] = base64.b64encode(file2.read()).decode()
            data["document_2_name"] = file2.name

        print("PDF1 BASE64:")
        print(data.get("document_1"))

        print("PDF2 BASE64:")
        print(data.get("document_2"))

        from .odoo_client import update_solicitud_odoo
        update_solicitud_odoo(solicitud_id, data)

        print(result)

        return JsonResponse({"success": True})