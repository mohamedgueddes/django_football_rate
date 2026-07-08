from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Team, Player, Match, PlayerRating
from .forms import SignupForm, TeamForm, PlayerForm, MatchForm, RatingForm


# ─────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────

def admin_required(view_func):
    """Decorator: only the admin user may access this view."""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.username != 'admin':
            messages.error(request, 'Admin access only.')
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return wrapper


# ─────────────────────────────────────────────────────────
# AUTH  (login · signup · logout)
# ─────────────────────────────────────────────────────────

def login_view(request):
    """First page users see. Handles both admin and regular login."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        messages.error(request, 'Wrong username or password.')

    return render(request, 'ratings/login.html')


def signup_view(request):
    """Regular users can create an account here."""
    if request.user.is_authenticated:
        return redirect('home')

    form = SignupForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = User.objects.create_user(
            username=form.cleaned_data['username'],
            password=form.cleaned_data['password'],
        )
        login(request, user)
        messages.success(request, f'Welcome, {user.username}!')
        return redirect('home')

    return render(request, 'ratings/signup.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


# ─────────────────────────────────────────────────────────
# HOME
# ─────────────────────────────────────────────────────────

@login_required
def home(request):
    context = {
        'teams':         Team.objects.all(),
        'total_players': Player.objects.count(),
        'total_matches': Match.objects.count(),
        'recent':        Match.objects.select_related('home_team', 'away_team', 'man_of_match')[:5],
    }
    return render(request, 'ratings/home.html', context)


# ─────────────────────────────────────────────────────────
# TEAMS  (read: everyone · write: admin only)
# ─────────────────────────────────────────────────────────

@login_required
def team_list(request):
    q     = request.GET.get('q', '')
    teams = Team.objects.all()
    if q:
        teams = teams.filter(Q(name__icontains=q) | Q(league__icontains=q))
    page = Paginator(teams, 6).get_page(request.GET.get('page'))
    return render(request, 'ratings/team_list.html', {'page': page, 'q': q})


@login_required
def team_detail(request, pk):
    team    = get_object_or_404(Team, pk=pk)
    players = team.players.all()
    matches = Match.objects.filter(Q(home_team=team) | Q(away_team=team))[:8]
    return render(request, 'ratings/team_detail.html',
                  {'team': team, 'players': players, 'matches': matches})


@admin_required
def team_add(request):
    form = TeamForm(request.POST or None)
    if form.is_valid():
        t = form.save()
        messages.success(request, f'Team "{t.name}" added.')
        return redirect('team_list')
    return render(request, 'ratings/form.html',
                  {'form': form, 'title': 'Add Team', 'back': 'team_list'})


@admin_required
def team_edit(request, pk):
    team = get_object_or_404(Team, pk=pk)
    form = TeamForm(request.POST or None, instance=team)
    if form.is_valid():
        form.save()
        messages.success(request, 'Team updated.')
        return redirect('team_list')
    return render(request, 'ratings/form.html',
                  {'form': form, 'title': f'Edit {team.name}', 'back': 'team_list'})


@admin_required
def team_delete(request, pk):
    team = get_object_or_404(Team, pk=pk)
    if request.method == 'POST':
        team.delete()
        messages.success(request, 'Team deleted.')
        return redirect('team_list')
    return render(request, 'ratings/confirm_delete.html',
                  {'obj': team, 'kind': 'Team', 'back': 'team_list'})


# ─────────────────────────────────────────────────────────
# PLAYERS  (read: everyone · write: admin only)
# ─────────────────────────────────────────────────────────

@login_required
def player_list(request):
    q    = request.GET.get('q', '')
    team = request.GET.get('team', '')
    pos  = request.GET.get('pos', '')

    players = Player.objects.select_related('team').all()
    if q:
        players = players.filter(Q(name__icontains=q) | Q(nationality__icontains=q))
    if team:
        players = players.filter(team__id=team)
    if pos:
        players = players.filter(position=pos)

    page = Paginator(players, 12).get_page(request.GET.get('page'))
    return render(request, 'ratings/player_list.html', {
        'page': page, 'q': q,
        'teams': Team.objects.all(),
        'positions': Player.POSITIONS,
        'team_filter': team,
        'pos_filter': pos,
    })


@admin_required
def player_add(request):
    form = PlayerForm(request.POST or None)
    if form.is_valid():
        p = form.save()
        messages.success(request, f'Player "{p.name}" added.')
        return redirect('player_list')
    return render(request, 'ratings/form.html',
                  {'form': form, 'title': 'Add Player', 'back': 'player_list'})


@admin_required
def player_edit(request, pk):
    player = get_object_or_404(Player, pk=pk)
    form   = PlayerForm(request.POST or None, instance=player)
    if form.is_valid():
        form.save()
        messages.success(request, 'Player updated.')
        return redirect('player_list')
    return render(request, 'ratings/form.html',
                  {'form': form, 'title': f'Edit {player.name}', 'back': 'player_list'})


@admin_required
def player_delete(request, pk):
    player = get_object_or_404(Player, pk=pk)
    if request.method == 'POST':
        player.delete()
        messages.success(request, 'Player deleted.')
        return redirect('player_list')
    return render(request, 'ratings/confirm_delete.html',
                  {'obj': player, 'kind': 'Player', 'back': 'player_list'})


# ─────────────────────────────────────────────────────────
# MATCHES  (read: everyone · create/edit/delete: admin)
# ─────────────────────────────────────────────────────────

@login_required
def match_list(request):
    q = request.GET.get('q', '')
    matches = Match.objects.select_related('home_team', 'away_team', 'man_of_match').all()
    if q:
        matches = matches.filter(
            Q(home_team__name__icontains=q) |
            Q(away_team__name__icontains=q) |
            Q(competition__icontains=q)
        )
    page = Paginator(matches, 8).get_page(request.GET.get('page'))
    return render(request, 'ratings/match_list.html', {'page': page, 'q': q})


@login_required
def match_detail(request, pk):
    """
    Detail page shows the match + all player ratings.
    Regular users can submit star ratings + comment here.
    Admin can set the Man of the Match.
    """
    match        = get_object_or_404(Match, pk=pk)
    home_players = list(match.home_team.players.all())
    away_players = list(match.away_team.players.all())
    all_players  = home_players + away_players

    # What has this user already rated?
    user_ratings = {
        r.player_id: r
        for r in PlayerRating.objects.filter(match=match, user=request.user)
    }

    # ── User submits ratings ──
    if request.method == 'POST' and request.user.username != 'admin':
        for player in all_players:
            val     = request.POST.get(f'r_{player.pk}', '')
            comment = request.POST.get(f'c_{player.pk}', '').strip()
            if val.isdigit() and 1 <= int(val) <= 5:
                PlayerRating.objects.update_or_create(
                    match=match, player=player, user=request.user,
                    defaults={'rating': int(val), 'comment': comment}
                )
        messages.success(request, 'Your ratings have been saved!')
        return redirect('match_detail', pk=pk)

    # ── Admin sets Man of the Match ──
    if request.method == 'POST' and request.user.username == 'admin':
        motm_id = request.POST.get('motm')
        if motm_id and motm_id.isdigit():
            try:
                match.man_of_match = Player.objects.get(pk=int(motm_id))
                match.save()
                messages.success(request, 'Man of the Match updated.')
            except Player.DoesNotExist:
                pass
        return redirect('match_detail', pk=pk)

    # Aggregate ratings per player for display
    def ratings_for(player_list):
        result = []
        for p in player_list:
            all_r = p.ratings.filter(match=match)
            count = all_r.count()
            avg   = round(sum(r.rating for r in all_r) / count, 1) if count else None
            result.append({
                'player':       p,
                'avg':          avg,
                'count':        count,
                'user_rating':  user_ratings.get(p.pk),
                'comments':     all_r.exclude(comment='').select_related('user'),
            })
        return result

    return render(request, 'ratings/match_detail.html', {
        'match':        match,
        'home_data':    ratings_for(home_players),
        'away_data':    ratings_for(away_players),
        'all_players':  all_players,
        'user_ratings': user_ratings,
        'stars':        range(1, 6),
    })


@admin_required
def match_add(request):
    form = MatchForm(request.POST or None)
    if form.is_valid():
        m = form.save()
        messages.success(request, 'Match added.')
        return redirect('match_detail', pk=m.pk)
    return render(request, 'ratings/form.html',
                  {'form': form, 'title': 'Add Match', 'back': 'match_list'})


@admin_required
def match_edit(request, pk):
    match = get_object_or_404(Match, pk=pk)
    form  = MatchForm(request.POST or None, instance=match)
    if form.is_valid():
        form.save()
        messages.success(request, 'Match updated.')
        return redirect('match_detail', pk=match.pk)
    return render(request, 'ratings/form.html',
                  {'form': form, 'title': 'Edit Match', 'back': 'match_list'})


@admin_required
def match_delete(request, pk):
    match = get_object_or_404(Match, pk=pk)
    if request.method == 'POST':
        match.delete()
        messages.success(request, 'Match deleted.')
        return redirect('match_list')
    return render(request, 'ratings/confirm_delete.html',
                  {'obj': match, 'kind': 'Match', 'back': 'match_list'})
