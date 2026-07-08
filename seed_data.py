"""
Sets up the admin account and loads sample data.
Run: python manage.py shell < seed_data.py
"""
from django.contrib.auth.models import User
from ratings.models import Team, Player, Match, PlayerRating
from datetime import date

# ── Create admin user (username: admin / password: admin123) ──
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@footrate.com', 'admin123')
    print("Admin created  →  username: admin  |  password: admin123")
else:
    u = User.objects.get(username='admin')
    u.set_password('admin123')
    u.save()
    print("Admin password reset to: admin123")

# ── Sample data ──
PlayerRating.objects.all().delete()
Match.objects.all().delete()
Player.objects.all().delete()
Team.objects.all().delete()

real  = Team.objects.create(name='Real Madrid',     short_name='RMA', league='La Liga',        color='#0c447c', logo='real-madrid.football-logos.cc.png')
barca = Team.objects.create(name='FC Barcelona',    short_name='FCB', league='La Liga',        color='#a31e2e', logo='barcelona.football-logos.cc.png')
city  = Team.objects.create(name='Manchester City', short_name='MCI', league='Premier League', color='#6caddf', logo='manchester-city.football-logos.cc.png')
psg   = Team.objects.create(name='PSG',             short_name='PSG', league='Ligue 1',        color='#003087', logo='paris-saint-germain.football-logos.cc.png')
bayer = Team.objects.create(name='Bayern Munich',   short_name='FCB', league='Bundesliga',     color='#dc052d', logo='bayern-munchen.football-logos.cc.png')

# Real Madrid
pc = Player.objects.create(team=real, name='Thibaut Courtois', number=1,  position='GK',  nationality='Belgium')
dc = Player.objects.create(team=real, name='Dani Carvajal',    number=2,  position='DEF', nationality='Spain')
jb = Player.objects.create(team=real, name='Jude Bellingham',  number=5,  position='MID', nationality='England')
lm = Player.objects.create(team=real, name='Luka Modrić',      number=10, position='MID', nationality='Croatia')
vj = Player.objects.create(team=real, name='Vinicius Jr.',     number=7,  position='FWD', nationality='Brazil')
km = Player.objects.create(team=real, name='Kylian Mbappé',    number=9,  position='FWD', nationality='France')

# Barcelona
ts = Player.objects.create(team=barca, name='ter Stegen',       number=1,  position='GK',  nationality='Germany')
pe = Player.objects.create(team=barca, name='Pedri',            number=8,  position='MID', nationality='Spain')
ga = Player.objects.create(team=barca, name='Gavi',             number=6,  position='MID', nationality='Spain')
ly = Player.objects.create(team=barca, name='Lamine Yamal',     number=19, position='FWD', nationality='Spain')
rl = Player.objects.create(team=barca, name='Lewandowski',      number=9,  position='FWD', nationality='Poland')

# City
Player.objects.create(team=city, name='Ederson',        number=31, position='GK',  nationality='Brazil')
Player.objects.create(team=city, name='Kevin De Bruyne',number=17, position='MID', nationality='Belgium')
Player.objects.create(team=city, name='Erling Haaland', number=9,  position='FWD', nationality='Norway')

# PSG
Player.objects.create(team=psg, name='Donnarumma', number=99, position='GK',  nationality='Italy')
Player.objects.create(team=psg, name='Marquinhos', number=5,  position='DEF', nationality='Brazil')
Player.objects.create(team=psg, name='Dembélé',    number=10, position='FWD', nationality='France')

# Bayern
Player.objects.create(team=bayer, name='Manuel Neuer',  number=1, position='GK',  nationality='Germany')
Player.objects.create(team=bayer, name='Joshua Kimmich',number=6, position='MID', nationality='Germany')
Player.objects.create(team=bayer, name='Harry Kane',    number=9, position='FWD', nationality='England')

# Sample match
clasico = Match.objects.create(
    home_team=real, away_team=barca,
    home_goals=3, away_goals=2,
    date=date(2025, 4, 20),
    competition='La Liga',
    man_of_match=)
    
print(f"\nSample data loaded:")
print(f"  {Team.objects.count()} teams  |  {Player.objects.count()} players  |  {Match.objects.count()} match")
print(f"\nOpen http://127.0.0.1:8000 and log in as  admin / admin123")
