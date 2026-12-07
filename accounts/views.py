from django.shortcuts import render

# Create your views here.

from rest_framework.views import APIView

from rest_framework.response import Response

from accounts.serializer import UserSerializer

class SignUpView(APIView):

    def post(self,request):

        form_data = request.data

        serilizer_instance = UserSerializer(data = form_data)

        if serilizer_instance.is_valid():

            serilizer_instance.save()

            return Response(serilizer_instance.data)
        
        else:

            return Response (serilizer_instance.errors)