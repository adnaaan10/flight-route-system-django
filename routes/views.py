from django.shortcuts import render
from .models import Airport
from .forms import AirportForm
from .utils import get_path, longest_path, shortest_path_between


def home(request):
    return render(request, 'home.html')

# Question 1: Path + Total Distance
def path_view(request):
    result = None
    distance = 0
    error = None

    if request.method == 'POST':
        node_name = request.POST.get('node').strip()

        try:
            node = Airport.objects.get(name__iexact=node_name)
            path, distance = get_path(node)
            result = " → ".join(path)
        except Airport.DoesNotExist:
            error = "Node not found"

    return render(request, 'path.html', {
        'result': result,
        'distance': distance,
        'error': error
    })

# Question 2: Longest Path
def longest_view(request):
    try:
        root = Airport.objects.get(name='A')
        path, distance = longest_path(root)
        result = " → ".join(path)
    except Airport.DoesNotExist:
        result = "Root node A not found"
        distance = 0

    return render(request, 'longest.html', {
        'path': result,
        'distance': distance
    })

# Question 3: Shortest Node Based on Duration Between Two Airports
def shortest_view(request):
    result = None
    distance = None
    error = None

    if request.method == 'POST':
        start = request.POST.get('start').strip()
        end = request.POST.get('end').strip()

        try:
            n1 = Airport.objects.get(name__iexact=start)
            n2 = Airport.objects.get(name__iexact=end)

            pair, distance = shortest_path_between(n1, n2)

            if pair:
                result = f"{pair[0].name} → {pair[1].name}"
            else:
                error = "No path found"

        except Airport.DoesNotExist:
            error = "Invalid node name"

    return render(request, 'shortest.html', {
        'result': result,
        'distance': distance,
        'error': error
    })

# Create Node View
def create_node(request):
    success = None

    if request.method == 'POST':
        form = AirportForm(request.POST)
        if form.is_valid():
            form.save()
            form = AirportForm()  # reset form
            success = "Node created successfully"
    else:
        form = AirportForm()

    return render(request, 'create.html', {
        'form': form,
        'success': success
    })
