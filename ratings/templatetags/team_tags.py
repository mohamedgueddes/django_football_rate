from django import template

register = template.Library()


@register.filter
def team_logo_url(team):
    """Return the static URL for a team's logo, or empty string if none."""
    if team and getattr(team, 'logo', '') and team.logo:
        return f'/static/ratings/img/logos/{team.logo}'
    return ''
