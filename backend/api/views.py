from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .serializer import UserSerializer
from rest_framework.generics import DestroyAPIView


# Create your views here.
@api_view(['GET'])
def get_users(request):
    all_users = User.objects.all()
    serializer = UserSerializer(all_users, many=True)

    return Response(serializer.data)

@api_view(['POST'])
def create_user(request):
    is_many = isinstance(request.data, list)
    serializer = UserSerializer(data=request.data, many=is_many)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# or can also do generic / pre defined api views
# generic views can have 1 or more methods (create, retrieve, update, destory, and list)

class DeleteSingleUser(DestroyAPIView):
    '''
    I found this generic is implemented as a delete 1 record using the url primary key id.
    Prob not a good ideal to use this when making bulk delete instead of rest_framework.views.APIView
    '''


    # search through all Users
    queryset = User.objects.all()
    # serialize the user
    serializer_class = UserSerializer
    # by default the primary key <int:pk> is passed in from the url automatically and that is what gets deleted
    # returns 204 no content

    # can overwrite methods for extra logic like logging ex. perform_destroy() for delete