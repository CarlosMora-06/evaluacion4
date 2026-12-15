from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from alumnos_app.models import Alumno, AsignaturaSemestre
from alumnos_app.serializers import AlumnoSerializer, AsignaturaSemestreSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny

#### Alumnos ####
# Create your views here.
@api_view(['POST','PUT'])
@permission_classes([IsAuthenticated])
def crear_Alumno(request):
    datos_Alumno_deserializado = AlumnoSerializer(data=request.data)

    if datos_Alumno_deserializado.is_valid(): # Validar básico
        datos_Alumno_deserializado.save() # Guardar
        return Response(datos_Alumno_deserializado.data, status=status.HTTP_201_CREATED)
    else:
        return Response(datos_Alumno_deserializado.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def modificar_Alumno(request, id):
    try:
        Alumno_seleccionado = Alumno.objects.get(id=id)
        serializado = AlumnoSerializer(
            Alumno_seleccionado,data=request.data,partial=True)

        if serializado.is_valid():
            serializado.save()
            return Response(serializado.data, status=status.HTTP_200_OK)

        return Response(serializado.errors, status=status.HTTP_400_BAD_REQUEST)

    except Alumno.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def borrar_Alumno(request, id):
    try:
        Alumno_obtenido = Alumno.objects.get(id=id)
        Alumno_obtenido.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    except:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_Alumnos(request):
    try:
        listado_Alumnos = Alumno.objects.all()  # SELECT * FROM cliente;
        serializado = AlumnoSerializer(listado_Alumnos, many=True)  # Convertimos a JSON

        return Response(serializado.data, status=status.HTTP_200_OK)
    except:
        return Response(status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_Alumno(request, id):
    try:
        Alumno_obtenido = Alumno.objects.get(id=id)
        serializado = AlumnoSerializer(Alumno_obtenido, many=False) # Al ser 1 resultado es many=False

        return Response(serializado.data, status=status.HTTP_200_OK)
    except Alumno.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

##### AsignaturaSemestre #####


@api_view(['POST','PUT'])
@permission_classes([IsAuthenticated])
def crear_AsignaturaSemestre(request):
    datos_AsignaturaSemestre_deserializado = AsignaturaSemestreSerializer(data=request.data)

    if datos_AsignaturaSemestre_deserializado.is_valid(): # Validar básico
        datos_AsignaturaSemestre_deserializado.save() # Guardar
        return Response(datos_AsignaturaSemestre_deserializado.data, status=status.HTTP_201_CREATED)
    else:
        return Response(datos_AsignaturaSemestre_deserializado.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def modificar_AsignaturaSemestre(request, id):
    try:
        AsignaturaSemestre_seleccionado = AsignaturaSemestre.objects.get(id=id)

        serializado = AsignaturaSemestreSerializer(
            AsignaturaSemestre_seleccionado,
            data=request.data,
            partial=True
        )

        if serializado.is_valid():
            serializado.save()
            return Response(
                serializado.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializado.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    except AsignaturaSemestre.DoesNotExist:
        return Response(
            {'error': 'Asignatura no encontrada'},
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def borrar_AsignaturaSemestre(request, id):
    try:
        AsignaturaSemestre_obtenido = AsignaturaSemestre.objects.get(id=id)
        AsignaturaSemestre_obtenido.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    except:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_AsignaturaSemestres(request):
    try:
        listado_AsignaturaSemestres = AsignaturaSemestre.objects.all()  # SELECT * FROM cliente;
        serializado = AsignaturaSemestreSerializer(listado_AsignaturaSemestres, many=True)  # Convertimos a JSON

        return Response(serializado.data, status=status.HTTP_200_OK)
    except:
        return Response(status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_AsignaturaSemestre(request, id):
    try:
        AsignaturaSemestre_obtenido = AsignaturaSemestre.objects.get(id=id)
        serializado = AsignaturaSemestreSerializer(AsignaturaSemestre_obtenido, many=False) # Al ser 1 resultado es many=False

        return Response(serializado.data, status=status.HTTP_200_OK)
    except:
        return Response(status=status.HTTP_404_NOT_FOUND)


######### Asignatura del alimno #########

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def asignaturas_de_alumno(request, id):
    try:
        alumno = Alumno.objects.get(id=id)
    except Alumno.DoesNotExist:
        return Response(
            {"error": "Alumno no encontrado"},
            status=status.HTTP_404_NOT_FOUND
        )

    asignaturas = AsignaturaSemestre.objects.filter(
        alumno=alumno,
        nota_final__gte=4.0
    )

    serializer = AsignaturaSemestreSerializer(
        asignaturas,
        many=True
    )

    return Response(serializer.data, status=status.HTTP_200_OK)


