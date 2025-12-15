from django.shortcuts import render, get_object_or_404
from .models import Tournament, Match

def tournament_list(request):
    tournaments = Tournament.objects.all()
    return render(request, 'tournament/list.html', {'tournaments': tournaments})

def tournament_detail(request, pk):
    tournament = get_object_or_404(Tournament, pk=pk)
    matches = Match.objects.filter(tournament=tournament)
    return render(request, 'tournament/detail.html', {'tournament': tournament, 'matches': matches})
