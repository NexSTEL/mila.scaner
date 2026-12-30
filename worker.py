from workers import Response

class Default:
    async def fetch(self, request):
        return Response("MILA SCANNER — OK", status=200)
