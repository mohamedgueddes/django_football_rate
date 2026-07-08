from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True
    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
    ]

    operations = [
        migrations.CreateModel(
            name='Team',
            fields=[
                ('id',         models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('name',       models.CharField(max_length=100)),
                ('short_name', models.CharField(max_length=5)),
                ('league',     models.CharField(max_length=100, blank=True)),
                ('color',      models.CharField(max_length=7, default='#1a3c5e')),
            ],
            options={'ordering': ['name']},
        ),
        migrations.CreateModel(
            name='Player',
            fields=[
                ('id',          models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('team',        models.ForeignKey('Team', on_delete=django.db.models.deletion.CASCADE, related_name='players')),
                ('name',        models.CharField(max_length=100)),
                ('number',      models.PositiveSmallIntegerField()),
                ('position',    models.CharField(max_length=3, choices=[('GK','Goalkeeper'),('DEF','Defender'),('MID','Midfielder'),('FWD','Forward')])),
                ('nationality', models.CharField(max_length=60, blank=True)),
            ],
            options={'ordering': ['number']},
        ),
        migrations.CreateModel(
            name='Match',
            fields=[
                ('id',          models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('home_team',   models.ForeignKey('Team', on_delete=django.db.models.deletion.CASCADE, related_name='home_matches')),
                ('away_team',   models.ForeignKey('Team', on_delete=django.db.models.deletion.CASCADE, related_name='away_matches')),
                ('home_goals',  models.PositiveSmallIntegerField(default=0)),
                ('away_goals',  models.PositiveSmallIntegerField(default=0)),
                ('date',        models.DateField()),
                ('competition', models.CharField(max_length=100, default='Friendly')),
                ('man_of_match',models.ForeignKey('Player', on_delete=django.db.models.deletion.SET_NULL, null=True, blank=True, related_name='motm_matches')),
                ('created_at',  models.DateTimeField(auto_now_add=True)),
            ],
            options={'ordering': ['-date', '-created_at']},
        ),
        migrations.CreateModel(
            name='PlayerRating',
            fields=[
                ('id',      models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('match',   models.ForeignKey('Match',  on_delete=django.db.models.deletion.CASCADE, related_name='ratings')),
                ('player',  models.ForeignKey('Player', on_delete=django.db.models.deletion.CASCADE, related_name='ratings')),
                ('user',    models.ForeignKey('auth.User', on_delete=django.db.models.deletion.CASCADE, related_name='ratings')),
                ('rating',  models.PositiveSmallIntegerField()),
                ('comment', models.CharField(max_length=200, blank=True)),
            ],
            options={'unique_together': {('match', 'player', 'user')}},
        ),
    ]
