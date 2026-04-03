from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Grade
from .serializers import GradeSerializer
class GradeListCreateAPIView(APIView):
    def get(self, request):
        grades = Grade.objects.select_related('student', 'subject')
        serializer = GradeSerializer(grades, many=True)
        return Response(serializer.data)
    def post(self, request):
        serializer = GradeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Grade created"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class GradeDetailAPIView(APIView):
    def get(self, request, id):
        grade = Grade.objects.filter(id=id).first()
        if not grade:
            return Response({"message": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = GradeSerializer(grade)
        return Response(serializer.data)
    def put(self, request, id):
        grade = Grade.objects.filter(id=id).first()
        if not grade:
            return Response({"message": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = GradeSerializer(grade, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Updated"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, id):
        grade = Grade.objects.filter(id=id).first()
        if not grade:
            return Response({"message": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        grade.delete()
        return Response({"message": "Deleted"})