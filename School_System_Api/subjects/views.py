from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Subject
from .serializers import SubjectSerializer
class SubjectListCreateAPIView(APIView):
    def get(self, request):
        subjects = Subject.objects.all()
        serializer = SubjectSerializer(subjects, many=True)
        return Response(serializer.data)
    def post(self, request):
        serializer = SubjectSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Subject created"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class SubjectDetailAPIView(APIView):
    def get(self, request, id):
        subject = Subject.objects.filter(id=id).first()
        if not subject:
            return Response({"message": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = SubjectSerializer(subject)
        return Response(serializer.data)
    def put(self, request, id):
        subject = Subject.objects.filter(id=id).first()
        if not subject:
            return Response({"message": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = SubjectSerializer(subject, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Updated"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, id):
        subject = Subject.objects.filter(id=id).first()
        if not subject:
            return Response({"message": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        subject.delete()
        return Response({"message": "Deleted"})