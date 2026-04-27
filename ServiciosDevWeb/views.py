from django.shortcuts import render

def index(request):

    context = {
        'servicios': [

            {
                'titulo': 'Desarrollo Web Fullstack',
                'descripcion': 'Creación de aplicaciones web robustas y escalables.',
            },
            {
                'titulo': 'Diseño Frontend UI',
                'descripcion': 'Interfaces modernas e intuitivas optimizadas para experiencia de usuario.',
            },
            {
                'titulo': 'Backend e Integraciones',
                'descripcion': 'Desarrollo de APIs e integración de sistemas complejos.',
            }
        ]
    }
    return render(request, 'index.html', context)