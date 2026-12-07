from django.shortcuts import render, get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication,permissions

from calories.models import Food

from calories.serializer import FoodSerializer

# Create your views here.

class CalorieListCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]


    def get(self,request):

        auth_user = request.user

        qs = Food.objects.filter(owner=auth_user)

        serializer_instance = FoodSerializer(qs,many= True)

        return Response(serializer_instance.data)

    def post(self,request):

        form_data = request.data

        auth_user = request.user

        serializer_instance = FoodSerializer(data = form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(owner = auth_user)

            return Response(serializer_instance.data)
        
        else:

            return Response(serializer_instance.errors)


from calories.permissons import IsOwner     

class CaloriesRetrieveUpdateDeleteView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsOwner]

    def get (self,request,pk= None):

        qs = get_object_or_404(Food,id=pk)

        self.check_object_permissions(request,qs)

        serializer_instance = FoodSerializer(qs)

        return Response(serializer_instance.data)

    def put(self,request,pk=None):

        instance = get_object_or_404(Food,id=pk)

        self.check_object_permissions(request,instance)

        form_data = request.data

        serializer_instance = FoodSerializer(data=form_data,instance=instance)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(serializer_instance.data)
        
        else:

            return Response(serializer_instance.errors)


    def delete(self,request,pk= None):

        instance = get_object_or_404(Food,id=pk)

        self.check_object_permissions(request,instance)

        instance.delete()

        return Response({"message":"deleted"})


from datetime import datetime
from django.db.models import Sum


class FoodSummaryView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get(self,request):

        auth_user_calories = Food.objects.filter( owner= request.user)

        response_data = {
            "todays_total_calories":0,
            "monthly_total_calories":0,
        }

        cur_date = datetime.today().date()

        todays_total_calories = auth_user_calories.filter(created_at__date = cur_date
                                                          ).values("calories").aggregate(total=Sum("calories")).get("total")


        #month calories

        cur_month = datetime.today().month
        cur_year = datetime.today().year

        monthly_total_calories = auth_user_calories.filter(created_at__month = cur_month,
                                                           created_at__year = cur_year).values("calories").aggregate(total=Sum("calories")).get("total")


        response_data ["todays_total_calories"]= todays_total_calories
        response_data ["monthly_total_calories"]= monthly_total_calories

        return Response(response_data)


from rest_framework.parsers import MultiPartParser,FormParser

from rest_framework import status

from calories.services import scan_image

class FoodScanView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    parser_classes = [MultiPartParser, FormParser]

    def post(self,request):

        food_image = request.FILES.get("image")

        if not food_image:

            return Response(
                {"error":"please upload a food image"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:

            data = scan_image(food_image)

            return Response({
                "message":"food scanned successfully",
                "data":data
            })

        except Exception as e:

            return Response({
                "error":str(e)
            },
            status=status.HTTP_400_BAD_REQUEST)
        

        



        




