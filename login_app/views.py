from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):

    # Obtiene username y password desde el frontend (JSON)
    usuario = request.data.get('username')
    password = request.data.get('password')

    # Validación
    if not usuario or not password:
        return Response(
            {'error': 'Se requieren usuario y contraseña'},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = authenticate(username=usuario, password=password)

    if user is not None:
        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'token': token.key,
            'usuario': user.username,
            'user_id': user.id
        }, status=status.HTTP_200_OK)

    else:
        return Response(
            {'error': 'Credenciales no válidas'},
            status=status.HTTP_401_UNAUTHORIZED
        )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):

    request.user.auth_token.delete()

    return Response(
        {
            "message": "Usuario ha cerrado la sesión correctamente"
        },
        status=status.HTTP_202_ACCEPTED
    )