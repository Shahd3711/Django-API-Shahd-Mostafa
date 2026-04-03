from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from .models import Student
from .serializers import StudentSerializer
class StudentListAPIView(APIView):
   # authentication_classes = [TokenAuthentication]
   # permission_classes = [IsAuthenticated]
    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response({"students": serializer.data}, status=status.HTTP_200_OK)
    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Student created"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class StudentDetailAPIView(APIView):
   # authentication_classes = [TokenAuthentication]
   # permission_classes = [IsAuthenticated]
    def get(self, request, id):
        student = Student.objects.filter(id=id).first()
        if student is None:
            return Response(
                {"message": "No student with this ID"},
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = StudentSerializer(student)
        return Response({"student": serializer.data}, status=status.HTTP_200_OK)
    def put(self, request, id):
        student = Student.objects.filter(id=id).first()
        if student is None:
            return Response(
                {"message": "No student with this ID"},
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Updated Successfully"}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, id):
        student = Student.objects.filter(id=id).first()
        if student is None:
            return Response(
                {"message": "No student with this ID"},
                status=status.HTTP_404_NOT_FOUND
            )
        student.delete()
        return Response({"message": "Deleted Successfully"}, status=status.HTTP_200_OK)