# Footrate Django Project - Study Guide

## MODELS

### Q1: What are the four main models in this project and what do they represent?
**A:** 
- **Team**: Represents a football team with fields like name, short_name, league, color, and logo. Has a one-to-many relationship with Player.
- **Player**: Represents a football player belonging to a team. Tracks position (GK, DEF, MID, FWD), nationality, and number. Has many-to-one relationship with Team and one-to-many with PlayerRating.
- **Match**: Represents a football match between two teams with goals, date, competition, and man_of_match. Links to PlayerRating.
- **PlayerRating**: Represents a user's rating of a player in a specific match. Enforces that each user can only rate each player once per match (unique_together constraint).

---

### Q2: Explain the relationship between Team and Player. Why use ForeignKey?
**A:** 
Team and Player have a one-to-many relationship: one team can have many players. We use `ForeignKey(Team, on_delete=models.CASCADE)` because:
- Each player must belong to exactly one team
- `on_delete=models.CASCADE` means if a team is deleted, all its players are automatically deleted
- `related_name='players'` allows reverse access: `team.players.all()` to get all players of a team

---

### Q3: What does `unique_together` do in the PlayerRating model? Why is it important?
**A:**
```python
unique_together = ('match', 'player', 'user')
```
This ensures that the combination of match + player + user is unique. In other words:
- One user can only submit ONE rating per player per match
- Prevents duplicate ratings from the same user
- If a user rates the same player in the same match twice, the second rating updates the first one (using `update_or_create` in views)

---

### Q4: How does the `avg_rating()` method in the Player model work?
**A:**
```python
def avg_rating(self):
    from django.db.models import Avg
    result = self.ratings.aggregate(avg=Avg('rating'))['avg']
    return round(result, 1) if result else None
```
- Uses Django's `Avg` aggregation to calculate the average of all ratings for this player across all matches
- `self.ratings` uses the reverse relationship from PlayerRating (related_name='ratings')
- Returns the rounded average (to 1 decimal place) or None if no ratings exist
- This allows displaying a player's overall performance score

---

### Q5: Why does the Team model have `class Meta: ordering = ['name']`?
**A:**
The `ordering` Meta option sets the default ordering for queries. When you do `Team.objects.all()`, teams are automatically sorted alphabetically by name. This:
- Provides consistent ordering across the app without manually sorting
- Makes lists predictable for users
- Can be overridden with `.order_by()` when needed

---

### Q6: What are the choices in the Player POSITIONS field? Why use choices?
**A:**
```python
POSITIONS = [
    ('GK',  'Goalkeeper'),
    ('DEF', 'Defender'),
    ('MID', 'Midfielder'),
    ('FWD', 'Forward'),
]
```
Using choices:
- Restricts valid values (only 2-letter codes allowed)
- The first value is stored in DB, second is the human-readable label
- Provides dropdown in admin and forms automatically
- Makes querying by position easier: `Player.objects.filter(position='GK')`

---

## FORMS

### Q7: What does the `clean_username()` method do in SignupForm? How is it different from `clean()`?
**A:**
- `clean_username()`: Validates a single field (username). Runs after the field's default validation
- Checks if username already exists in database
- Prevents reserving 'admin' username
- Raises `ValidationError` if validation fails
- `clean()`: Validates the entire form. Used when validation requires checking multiple fields (like password matching)

---

### Q8: Why does TeamForm have an `__init__` method that adds CSS classes?
**A:**
```python
def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    for f in self.fields.values():
        f.widget.attrs['class'] = 'form-input'
```
This programmatically adds `class='form-input'` to all form fields. Benefits:
- Applies consistent styling without manually editing each widget
- The CSS class 'form-input' is defined in style.css to format inputs uniformly
- DRY principle - avoids repeating widget attrs in every field

---

### Q9: What validation does MatchForm perform? Why is it important?
**A:**
```python
def clean(self):
    data = super().clean()
    if data.get('home_team') == data.get('away_team'):
        raise forms.ValidationError('Home and away teams must be different.')
    return data
```
This checks that home and away teams are different:
- Prevents nonsensical matches like "Team A vs Team A"
- ValidationError is raised if they're the same
- This is business logic validation - the database doesn't prevent it, so the form must

---

### Q10: Why is the `rating` field hidden in RatingForm?
**A:**
```python
'rating': forms.HiddenInput(),
```
The rating value comes from JavaScript (star clicks), not manual input. Hidden inputs:
- Don't display in the form UI
- Still send data when the form is submitted
- Prevent users from manually typing invalid rating values
- Keep the rating selection as a visual star interface

---

## URLS

### Q11: Explain the URL pattern `path('teams/<int:pk>/', views.team_detail, name='team_detail')`. What does each part mean?
**A:**
- `'teams/<int:pk>/'`: URL path with path converter `<int:pk>` that captures an integer and names it 'pk'
- `views.team_detail`: The view function to call
- `name='team_detail'`: A unique name to reference this URL in templates/redirects using `{% url 'team_detail' pk=1 %}`
- Example URL: `/teams/5/` would call `team_detail(request, pk=5)`

---

### Q12: Why do some URLs have `add/`, `edit/`, and `delete/` suffixes?
**A:**
These suffixes follow RESTful conventions and make intent clear:
- `/teams/`: List all teams
- `/teams/add/`: Form to create a new team
- `/teams/5/`: Show team #5
- `/teams/5/edit/`: Form to edit team #5
- `/teams/5/delete/`: Confirmation page to delete team #5
This creates a logical, hierarchical URL structure that's easy to remember and understand

---

### Q13: Why aren't player, team, match detail URLs in the URL list (like `path('players/<int:pk>/')`)?
**A:**
Good observation! The URL patterns show that:
- `player_list`, `player_add`, `player_edit`, `player_delete` exist but no `player_detail`
- Same for teams and matches - there's `team_detail` and `match_detail` but they're there
- Actually, looking at the code, `team_detail` and `match_detail` ARE in the list
- Player detail doesn't exist because you probably view player info in the team detail page, not a dedicated page

---

## VIEWS

### Q14: What does the `@login_required` decorator do? Which views have it and why?
**A:**
`@login_required` redirects unauthenticated users to the login page. Used on:
- `home()`, `team_list()`, `team_detail()`, `player_list()`, `match_list()`, `match_detail()`
- These are "read" operations that require users to be logged in
- NOT used on `login_view()` or `signup_view()` - obviously you can't require login to log in!

---

### Q15: What is the `@admin_required` decorator and how is it implemented?
**A:**
```python
def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.username != 'admin':
            messages.error(request, 'Admin access only.')
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return wrapper
```
- Custom decorator that checks if user is authenticated AND has username 'admin'
- If not, shows error message and redirects to home
- Applied to views that modify data: `team_add()`, `team_edit()`, `team_delete()`, `player_add()`, `player_edit()`, `player_delete()`, `match_add()`, `match_edit()`, `match_delete()`

---

### Q16: In `team_list()`, what does `Paginator` do? Why use it?
**A:**
```python
page = Paginator(teams, 6).get_page(request.GET.get('page'))
```
- Paginator splits the team list into pages with 6 items per page
- `get_page(request.GET.get('page'))` gets the requested page number from query string (e.g., `?page=2`)
- Returns the page object with team list, next/previous page info, etc.
- Why: Improves performance and UX - loading 100 teams at once is slow and overwhelming; showing 6 per page is better

---

### Q17: Explain the search functionality in `team_list()`. What does `Q()` do?
**A:**
```python
q = request.GET.get('q', '')
teams = Team.objects.all()
if q:
    teams = teams.filter(Q(name__icontains=q) | Q(league__icontains=q))
```
- Gets search query from URL parameter `?q=...`
- `Q()` creates complex queries with OR (`|`) and AND (`&`) operators
- `name__icontains=q` filters by team name (case-insensitive substring match)
- `league__icontains=q` filters by league name
- The `|` means OR - teams matching either condition are returned
- Without `Q()`, you'd need to chain filters differently

---

### Q18: What's the difference between `team_add()` and `team_edit()`? Why do they behave differently?
**A:**
```python
# add: creates new instance
form = TeamForm(request.POST or None)
if form.is_valid():
    t = form.save()  # No existing data

# edit: modifies existing instance
team = get_object_or_404(Team, pk=pk)
form = TeamForm(request.POST or None, instance=team)  # Pass existing instance
if form.is_valid():
    form.save()  # Updates existing record
```
- `team_add()`: Creates new Team (no instance)
- `team_edit()`: Modifies existing Team (passes `instance=team`)
- Both use same form class but instance determines whether it's create or update
- `form.save()` is smart: creates new row if no instance, updates if instance exists

---

### Q19: In `match_detail()`, what does `select_related()` do? Why is it used in the match_list query?
**A:**
```python
matches = Match.objects.select_related('home_team', 'away_team', 'man_of_match').all()
```
- `select_related()` performs SQL JOIN to fetch related objects in a single query instead of separate queries
- Without it: 1 query for matches + 1 query for home_team + 1 query for away_team = 3 queries per match
- With it: 1 query gets everything at once
- Why: Improves performance, reduces database load (called the N+1 query problem)
- Only use for ForeignKey and OneToOne relationships

---

### Q20: Explain how `match_detail()` handles both user ratings and admin Man of Match selection.
**A:**
```python
# User ratings (only non-admin)
if request.method == 'POST' and request.user.username != 'admin':
    for player in all_players:
        val = request.POST.get(f'r_{player.pk}', '')
        if val.isdigit() and 1 <= int(val) <= 5:
            PlayerRating.objects.update_or_create(...)

# Admin Man of Match (only admin)
if request.method == 'POST' and request.user.username == 'admin':
    motm_id = request.POST.get('motm')
    match.man_of_match = Player.objects.get(pk=int(motm_id))
    match.save()
```
- Two separate POST handlers check user role
- `update_or_create()` updates existing rating or creates new one (prevents duplicates thanks to unique_together)
- Admin can ONLY set Man of Match, regular users can ONLY rate players
- Both redirect back to same page after saving

---

### Q21: What is the purpose of the `user_ratings` dictionary in `match_detail()`?
**A:**
```python
user_ratings = {
    r.player_id: r
    for r in PlayerRating.objects.filter(match=match, user=request.user)
}
```
- Gets all ratings the current user has already submitted for this match
- Creates a dictionary with player_id as key, rating object as value
- In the template, when displaying rating stars, this dict is checked to pre-select the stars the user already chose
- Allows users to see what they previously rated and change their ratings

---

### Q22: Why does `player_list()` use multiple filter conditions? What's the difference between them?
**A:**
```python
q = request.GET.get('q', '')           # Search by name/nationality
team = request.GET.get('team', '')     # Filter by team
pos = request.GET.get('pos', '')       # Filter by position

if q:
    players = players.filter(Q(name__icontains=q) | Q(nationality__icontains=q))
if team:
    players = players.filter(team__id=team)
if pos:
    players = players.filter(position=pos)
```
- `q`: Search query (can match multiple fields with OR)
- `team`: Exact match on team ID (dropdown filter)
- `pos`: Exact match on position (dropdown filter)
- All filters are optional and can be combined: `?q=messi&team=1&pos=FWD`
- Each `filter()` call chains (AND logic between them)

---

### Q23: In the `ratings_for()` nested function in match_detail(), what does it calculate and why?
**A:**
```python
def ratings_for(player_list):
    result = []
    for p in player_list:
        all_r = p.ratings.filter(match=match)
        count = all_r.count()
        avg = round(sum(r.rating for r in all_r) / count, 1) if count else None
        result.append({
            'player': p,
            'avg': avg,
            'count': count,
            'user_rating': user_ratings.get(p.pk),
            'comments': all_r.exclude(comment='').select_related('user'),
        })
    return result
```
For each player in the match, it calculates:
- `avg`: Average rating from all users
- `count`: How many users rated this player
- `user_rating`: What THIS user rated them
- `comments`: All comments (excluding empty ones) with user who commented
- Returns this data so the template can display comprehensive rating info

---

### Q24: Why does `match_detail()` convert all players to a list (`home_players = list(...)`)?
**A:**
```python
home_players = list(match.home_team.players.all())
away_players = list(match.away_team.players.all())
all_players = home_players + away_players
```
- Converting QuerySet to list allows list concatenation (`+` operator)
- List is easier to iterate in template
- QuerySet can't be concatenated with `+`
- Slight performance cost but small enough not to matter here
- Alternative: use `itertools.chain(home_players_qs, away_players_qs)`

---

## AUTHENTICATION & AUTHORIZATION

### Q25: How does the app differentiate between regular users and the admin? What are the limitations?
**A:**
The app checks username:
```python
if request.user.username != 'admin':
```
- Regular users can view and rate players
- Only the user with exact username 'admin' can create/edit/delete
- **Limitations**: 
  - Hardcoded username (not flexible)
  - Should use Django's `is_staff` or `is_superuser` instead
  - Only one admin possible
  - Not production-ready

---

### Q26: Why is `signup_view()` checking if username equals 'admin' and raising an error?
**A:**
```python
if u.lower() == 'admin':
    raise forms.ValidationError('That username is reserved.')
```
- Prevents regular users from registering with username 'admin'
- Ensures 'admin' user is special and controlled
- Without this check, someone could sign up as 'admin' and gain admin privileges
- Security measure to protect the admin account

---

## MISCELLANEOUS

### Q27: What's the purpose of `messages.success()` and `messages.error()`?
**A:**
```python
messages.success(request, 'Team updated.')
messages.error(request, 'Admin access only.')
```
- Adds a one-time message to the request that displays after redirect
- `success`: Green message for successful operations
- `error`: Red message for failures
- Displayed in templates using Django's messages framework
- Better UX than silent operations

---

### Q28: What does `request.POST.get()` do? Why use `get()` instead of accessing directly?
**A:**
```python
username = request.POST.get('username', '').strip()
```
- `request.POST['username']` raises KeyError if key doesn't exist
- `request.POST.get('username', '')` returns '' (default) if key doesn't exist
- Prevents crashes from missing form fields
- `.strip()` removes whitespace from both ends
- Safer for handling user input

---

### Q29: Explain the difference between `redirect()` and `render()`.
**A:**
```python
redirect('home')  # HTTP 302 redirect to new URL, clears POST data
render(request, 'ratings/login.html')  # Returns HTML template, keeps POST data
```
- `redirect()`: Browser goes to new URL (Post-Redirect-Get pattern)
  - Used after form submission to prevent double-submit
  - Clears POST data
- `render()`: Returns HTML page to display
  - Used to show forms or display data
  - Preserves data in context
- Good practice: redirect after POST, render after GET

---

### Q30: What would happen if you deleted the `admin_required` decorator from `team_add()`?
**A:**
- Any logged-in user could add teams
- The form would display and process for anyone
- Data integrity would be compromised
- Non-admins would have unauthorized write access
- Solution: Always use authorization decorators on sensitive operations

---

## BONUS: COMMON PATTERNS

### Q31: What is the POST or None pattern used in forms?
**A:**
```python
form = TeamForm(request.POST or None)
```
- If POST request: `request.POST` (truthy) is passed
- If GET request: `None` is passed
- Benefits:
  - Single form instance works for both GET (empty form) and POST (validation)
  - Cleaner than separate if/else blocks
  - Django's convention for handling forms

---

### Q32: Why use `get_object_or_404()` instead of `.get()`?
**A:**
```python
team = get_object_or_404(Team, pk=pk)
# vs
team = Team.objects.get(pk=pk)  # Raises Team.DoesNotExist
```
- `get_object_or_404()` returns 404 HTTP response if object not found
- `.get()` raises DoesNotExist exception (must be caught)
- Better UX: user sees "Page Not Found" instead of error page
- Cleaner code

---

### Q33: What does `select_related()` vs `prefetch_related()` do? When to use each?
**A:**
- `select_related()`: Performs SQL JOIN for ForeignKey/OneToOne (1 query)
  - Use when: Each match has exactly one home_team
- `prefetch_related()`: Separate queries but optimized for reverse relations (ManyToMany/reverse ForeignKey)
  - Use when: You need all ratings for each player
- Example:
  ```python
  matches.select_related('home_team')  # JOIN
  players.prefetch_related('ratings')  # Separate query + Python assembly
  ```

---

### Q34: Explain the MVC/MTV pattern in this Django project.
**A:**
Django uses MTV (Model-Template-View) instead of MVC:
- **Model** (models.py): Data layer - Team, Player, Match, PlayerRating
- **Template** (.html files): Presentation layer - How data looks
- **View** (views.py): Business logic - Handles requests, processes data, decides what to display
- Flow: Request → URL routes to View → View queries Model → View renders Template → Response

---

### Q35: What security issues does this app have and how could you fix them?
**A:**
**Issues:**
1. **Hardcoded admin username**: Should use Django's permission system
2. **No CSRF protection explicitly shown**: Django provides this by default with `{% csrf_token %}`
3. **No input validation on some fields**: Always sanitize user input
4. **SQL injection risk**: Mitigated by Django ORM, but raw queries could be vulnerable
5. **Man of match field is null**: Should probably require it
6. **Passwords not verified on signup**: No strength requirements

**Fixes:**
- Use `@permission_required` decorator
- Ensure CSRF tokens in all forms
- Add validators to forms
- Use prepared statements (ORM does this)
- Add more field validations
- Add password validation library like django-password-validators
