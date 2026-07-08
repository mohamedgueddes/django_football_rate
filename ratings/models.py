from django.db import models
from django.contrib.auth.models import User


class Team(models.Model):
    name       = models.CharField(max_length=100)
    short_name = models.CharField(max_length=5, help_text='Abbreviation, e.g. RMA')
    league     = models.CharField(max_length=100, blank=True)
    color      = models.CharField(max_length=7, default='#1a3c5e', help_text='Hex badge color')
    logo       = models.CharField(max_length=150, blank=True, default='', help_text='Logo filename in static/ratings/img/logos/')

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    def player_count(self):
        return self.players.count()


class Player(models.Model):
    POSITIONS = [
        ('GK',  'Goalkeeper'),
        ('DEF', 'Defender'),
        ('MID', 'Midfielder'),
        ('FWD', 'Forward'),
    ]
    team        = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='players')
    name        = models.CharField(max_length=100)
    number      = models.PositiveSmallIntegerField()
    position    = models.CharField(max_length=3, choices=POSITIONS)
    nationality = models.CharField(max_length=60, blank=True)

    class Meta:
        ordering = ['number']

    def __str__(self):
        return f'{self.name} ({self.team})'

    def initials(self):
        parts = self.name.split()
        return ''.join(p[0] for p in parts[:2]).upper()

    def avg_rating(self):
        """Return average rating across all matches, or None."""
        from django.db.models import Avg
        result = self.ratings.aggregate(avg=Avg('rating'))['avg']
        return round(result, 1) if result else None


class Match(models.Model):
    home_team    = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='home_matches')
    away_team    = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='away_matches')
    home_goals   = models.PositiveSmallIntegerField(default=0)
    away_goals   = models.PositiveSmallIntegerField(default=0)
    date         = models.DateField()
    competition  = models.CharField(max_length=100, default='Friendly')
    man_of_match = models.ForeignKey(Player, on_delete=models.SET_NULL,
                                     null=True, blank=True, related_name='motm_matches')
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', '-created_at']

    def __str__(self):
        return f'{self.home_team} {self.home_goals}–{self.away_goals} {self.away_team}'


class PlayerRating(models.Model):
    """A user rates a player in a specific match and optionally leaves a comment."""
    match   = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='ratings')
    player  = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='ratings')
    user    = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ratings')
    rating  = models.PositiveSmallIntegerField()   # 1–5
    comment = models.CharField(max_length=200, blank=True)

    class Meta:
        # One rating per user per player per match
        unique_together = ('match', 'player', 'user')

    def __str__(self):
        return f'{self.user.username} → {self.player.name} {self.rating}★'
