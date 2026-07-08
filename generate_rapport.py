#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script pour générer un rapport PDF complet sur le projet FootRate
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle, TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, black, white, grey
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.pdfgen import canvas
from datetime import datetime
import os

# Définir le chemin de sortie
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), 'RAPPORT_FOOTRATE.pdf')

def create_rapport():
    """Génère le rapport PDF complet"""
    
    # Créer le document PDF
    doc = SimpleDocTemplate(OUTPUT_PATH, pagesize=A4, topMargin=0.7*inch, bottomMargin=0.7*inch)
    story = []
    
    # Définir les styles personnalisés
    styles = getSampleStyleSheet()
    
    # Style titre principal
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=36,
        textColor=HexColor('#1a3c5e'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    # Style sous-titre
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor=HexColor('#444444'),
        spaceAfter=20,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
    # Style section
    section_style = ParagraphStyle(
        'SectionTitle',
        parent=styles['Heading2'],
        fontSize=18,
        textColor=white,
        backColor=HexColor('#1a3c5e'),
        spaceAfter=15,
        spaceBefore=15,
        fontName='Helvetica-Bold',
        leftIndent=10
    )
    
    # Style normal justifié
    normal_justify = ParagraphStyle(
        'BodyJustify',
        parent=styles['Normal'],
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=12,
        leading=14
    )
    
    # Style bullet
    bullet_style = ParagraphStyle(
        'BulletStyle',
        parent=styles['Normal'],
        fontSize=11,
        leftIndent=20,
        spaceAfter=6,
        leading=13
    )
    
    # PAGE DE COUVERTURE
    story.append(Spacer(1, 1.5*inch))
    story.append(Paragraph("⚽ FootRate", title_style))
    story.append(Paragraph("Application d'Évaluation de Joueurs de Football", subtitle_style))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph(f"Rapport Complet | {datetime.now().strftime('%B %Y')}", ParagraphStyle(
        'DateStyle',
        parent=styles['Normal'],
        fontSize=12,
        textColor=grey,
        alignment=TA_CENTER
    )))
    story.append(Spacer(1, 2*inch))
    
    # Infos de couverture
    cover_info = f"""
    <b>Type de Projet:</b> Application Web Django<br/>
    <b>Framework:</b> Django 4.2+<br/>
    <b>Base de Données:</b> SQLite<br/>
    <b>Date du Rapport:</b> {datetime.now().strftime('%d/%m/%Y')}<br/>
    """
    story.append(Paragraph(cover_info, ParagraphStyle(
        'CoverInfo',
        parent=styles['Normal'],
        fontSize=11,
        alignment=TA_CENTER,
        spaceAfter=20
    )))
    
    story.append(PageBreak())
    
    # TABLE DES MATIÈRES
    story.append(Paragraph("Table des Matières", section_style))
    story.append(Spacer(1, 0.2*inch))
    
    toc_items = [
        "1. Introduction et Objectifs",
        "2. Architecture du Projet",
        "3. Modèles de Données",
        "4. Fonctionnalités Principales",
        "5. Interface Utilisateur et Navigation",
        "6. Système d'Authentification",
        "7. Structure Technique",
        "8. Guide d'Installation et d'Utilisation",
        "9. Flux d'Utilisation",
        "10. Conclusion"
    ]
    
    for item in toc_items:
        story.append(Paragraph(item, bullet_style))
    
    story.append(PageBreak())
    
    # 1. INTRODUCTION
    story.append(Paragraph("1. Introduction et Objectifs", section_style))
    story.append(Spacer(1, 0.15*inch))
    
    intro_text = """
    <b>FootRate</b> est une application web développée avec Django permettant aux utilisateurs d'évaluer 
    les performances des joueurs de football lors de matchs. Cette plateforme combine une gestion complète 
    des équipes, des joueurs et des rencontres avec un système de notation communautaire.
    <br/><br/>
    <b>Objectifs Principaux:</b>
    """
    story.append(Paragraph(intro_text, normal_justify))
    story.append(Spacer(1, 0.1*inch))
    
    objectives = [
        "Permettre aux utilisateurs de noter les joueurs de 1 à 5 étoiles",
        "Centraliser les informations relatives aux équipes et aux joueurs",
        "Enregistrer les résultats des matchs",
        "Calculer les évaluations moyennes par joueur",
        "Gérer les droits d'accès (Admin vs Utilisateurs réguliers)",
        "Fournir une interface conviviale pour consulter les performances"
    ]
    
    for obj in objectives:
        story.append(Paragraph(f"• {obj}", bullet_style))
    
    story.append(PageBreak())
    
    # 2. ARCHITECTURE
    story.append(Paragraph("2. Architecture du Projet", section_style))
    story.append(Spacer(1, 0.15*inch))
    
    arch_text = """
    FootRate suit le modèle architectural <b>MVT (Model-View-Template)</b> de Django, 
    qui organise l'application en trois couches distinctes :
    <br/><br/>
    <b>• Model (Modèle):</b> Définit les structures de données (Team, Player, Match, PlayerRating)<br/>
    <b>• View (Vue):</b> Contient la logique métier et les traitements des requêtes<br/>
    <b>• Template (Modèle):</b> Génère l'interface HTML présentée à l'utilisateur<br/>
    """
    story.append(Paragraph(arch_text, normal_justify))
    story.append(Spacer(1, 0.15*inch))
    
    # Structure des répertoires
    story.append(Paragraph("<b>Structure du Projet:</b>", ParagraphStyle(
        'BoldNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=10
    )))
    
    structure = """
    footrate/ (répertoire racine)<br/>
    ├── manage.py (gestion Django)<br/>
    ├── requirements.txt (dépendances)<br/>
    ├── db.sqlite3 (base de données)<br/>
    ├── seed_data.py (données initiales)<br/>
    ├── footrate/ (configuration)<br/>
    │   ├── settings.py<br/>
    │   ├── urls.py<br/>
    │   └── wsgi.py<br/>
    └── ratings/ (application principale)<br/>
    &nbsp;&nbsp;&nbsp;&nbsp;├── models.py<br/>
    &nbsp;&nbsp;&nbsp;&nbsp;├── views.py<br/>
    &nbsp;&nbsp;&nbsp;&nbsp;├── forms.py<br/>
    &nbsp;&nbsp;&nbsp;&nbsp;├── urls.py<br/>
    &nbsp;&nbsp;&nbsp;&nbsp;├── static/ (CSS, images)<br/>
    &nbsp;&nbsp;&nbsp;&nbsp;└── templates/ (HTML)
    """
    story.append(Paragraph(structure, ParagraphStyle(
        'CodeStyle',
        parent=styles['Normal'],
        fontSize=9,
        fontName='Courier',
        leftIndent=20
    )))
    
    story.append(PageBreak())
    
    # 3. MODÈLES DE DONNÉES
    story.append(Paragraph("3. Modèles de Données", section_style))
    story.append(Spacer(1, 0.15*inch))
    
    models_intro = """
    L'application repose sur quatre modèles principaux qui forment la base de données relationnelle :
    """
    story.append(Paragraph(models_intro, normal_justify))
    story.append(Spacer(1, 0.1*inch))
    
    # Modèle Team
    story.append(Paragraph("<b>Modèle Team (Équipe)</b>", ParagraphStyle(
        'BoldNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=8
    )))
    
    team_desc = """
    Représente une équipe de football. Champs : name (nom), short_name (abréviation), 
    league (ligue), color (couleur du badge en hex), logo (nom du fichier du logo).
    Une équipe peut avoir plusieurs joueurs (relation 1:N).
    """
    story.append(Paragraph(team_desc, bullet_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Modèle Player
    story.append(Paragraph("<b>Modèle Player (Joueur)</b>", ParagraphStyle(
        'BoldNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=8
    )))
    
    player_desc = """
    Représente un joueur appartenant à une équipe. Champs : name (nom), number (numéro), 
    position (poste : GK/DEF/MID/FWD), nationality (nationalité), team (équipe en FK).
    Chaque joueur peut avoir plusieurs évaluations (ratings).
    """
    story.append(Paragraph(player_desc, bullet_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Modèle Match
    story.append(Paragraph("<b>Modèle Match (Rencontre)</b>", ParagraphStyle(
        'BoldNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=8
    )))
    
    match_desc = """
    Représente un match entre deux équipes. Champs : home_team (équipe domicile), 
    away_team (équipe extérieur), home_goals (buts domicile), away_goals (buts extérieur), 
    date, competition (type de compétition), man_of_match (joueur du match), created_at (date création).
    """
    story.append(Paragraph(match_desc, bullet_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Modèle PlayerRating
    story.append(Paragraph("<b>Modèle PlayerRating (Évaluation)</b>", ParagraphStyle(
        'BoldNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=8
    )))
    
    rating_desc = """
    Représente l'évaluation d'un joueur par un utilisateur pour un match spécifique.
    Champs : match, player, user, rating (1-5), comment (commentaire optionnel).
    Contrainte unique : un utilisateur ne peut évaluer un joueur qu'une fois par match.
    """
    story.append(Paragraph(rating_desc, bullet_style))
    
    story.append(Spacer(1, 0.15*inch))
    story.append(Paragraph("<b>Diagramme des Relations:</b>", ParagraphStyle(
        'BoldNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=10
    )))
    
    relations = """
    Team (1:N)←→ Player<br/>
    Team (1:N)←→ Match (home/away)<br/>
    Player (1:N)←→ PlayerRating<br/>
    Match (1:N)←→ PlayerRating<br/>
    User (1:N)←→ PlayerRating
    """
    story.append(Paragraph(relations, ParagraphStyle(
        'CodeStyle',
        parent=styles['Normal'],
        fontSize=10,
        fontName='Courier',
        leftIndent=20
    )))
    
    story.append(PageBreak())
    
    # 4. FONCTIONNALITÉS
    story.append(Paragraph("4. Fonctionnalités Principales", section_style))
    story.append(Spacer(1, 0.15*inch))
    
    story.append(Paragraph("<b>4.1 Authentification et Gestion des Utilisateurs</b>", ParagraphStyle(
        'SubsectionTitle',
        parent=styles['Heading3'],
        fontSize=12,
        spaceAfter=10
    )))
    
    auth_features = """
    • <b>Page de Connexion:</b> Point d'entrée pour les utilisateurs (admin ou réguliers)<br/>
    • <b>Inscription:</b> Les utilisateurs peuvent créer un compte personnel<br/>
    • <b>Déconnexion:</b> Fin sécurisée de session<br/>
    • <b>Contrôle d'Accès:</b> Distinction admin vs utilisateurs réguliers<br/>
    """
    story.append(Paragraph(auth_features, normal_justify))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("<b>4.2 Gestion des Équipes (Admin)</b>", ParagraphStyle(
        'SubsectionTitle',
        parent=styles['Heading3'],
        fontSize=12,
        spaceAfter=10
    )))
    
    team_features = """
    • <b>Consulter:</b> Tous les utilisateurs peuvent voir la liste des équipes<br/>
    • <b>Ajouter:</b> L'admin peut créer de nouvelles équipes<br/>
    • <b>Modifier:</b> L'admin peut éditer les informations d'une équipe<br/>
    • <b>Supprimer:</b> L'admin peut retirer une équipe (suppression en cascade)<br/>
    • <b>Détails:</b> Affichage complet avec logo et joueurs d'une équipe
    """
    story.append(Paragraph(team_features, normal_justify))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("<b>4.3 Gestion des Joueurs</b>", ParagraphStyle(
        'SubsectionTitle',
        parent=styles['Heading3'],
        fontSize=12,
        spaceAfter=10
    )))
    
    player_features = """
    • <b>Consulter:</b> Liste des joueurs avec filtrage par équipe<br/>
    • <b>Ajouter/Modifier:</b> Admin peut gérer les profils des joueurs<br/>
    • <b>Évaluations Moyennes:</b> Affichage automatique de la note moyenne par joueur<br/>
    • <b>Historique:</b> Consultable pour chaque joueur lors d'une rencontre
    """
    story.append(Paragraph(player_features, normal_justify))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("<b>4.4 Gestion des Matchs</b>", ParagraphStyle(
        'SubsectionTitle',
        parent=styles['Heading3'],
        fontSize=12,
        spaceAfter=10
    )))
    
    match_features = """
    • <b>Créer/Modifier:</b> Admin crée et édite les rencontres<br/>
    • <b>Résultats:</b> Enregistrement des buts et équipes<br/>
    • <b>Man of the Match:</b> L'admin désigne le meilleur joueur du match<br/>
    • <b>Historique:</b> Liste des rencontres triée par date
    """
    story.append(Paragraph(match_features, normal_justify))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("<b>4.5 Système d'Évaluation Communautaire</b>", ParagraphStyle(
        'SubsectionTitle',
        parent=styles['Heading3'],
        fontSize=12,
        spaceAfter=10
    )))
    
    rating_features = """
    • <b>Notation 5 Étoiles:</b> Les utilisateurs évaluent chaque joueur de 1 à 5 étoiles<br/>
    • <b>Commentaires:</b> Possibilité d'ajouter un commentaire court (max 200 caractères)<br/>
    • <b>Moyenne Communautaire:</b> Calcul et affichage automatique de la moyenne<br/>
    • <b>Unicité:</b> Un utilisateur ne peut évaluer qu'une fois par joueur/match<br/>
    • <b>Modification:</b> Les évaluations peuvent être mises à jour
    """
    story.append(Paragraph(rating_features, normal_justify))
    
    story.append(PageBreak())
    
    # 5. INTERFACE UTILISATEUR
    story.append(Paragraph("5. Interface Utilisateur et Navigation", section_style))
    story.append(Spacer(1, 0.15*inch))
    
    ui_text = """
    L'interface de FootRate est conçue pour être intuitive et responsive. Elle utilise un système 
    de templates HTML avec CSS personnalisé pour une cohérence visuelle.
    <br/><br/>
    <b>Pages Principales:</b>
    """
    story.append(Paragraph(ui_text, normal_justify))
    story.append(Spacer(1, 0.1*inch))
    
    pages = [
        "<b>Page d'Accueil (Home):</b> Affiche les statistiques, équipes, et derniers matchs",
        "<b>Liste des Équipes:</b> Visualisation et recherche par nom/ligue",
        "<b>Détails d'Équipe:</b> Profil complet avec joueurs et historique",
        "<b>Liste des Joueurs:</b> Vue complète avec note moyenne par joueur",
        "<b>Liste des Matchs:</b> Historique avec résultats et dates",
        "<b>Détails du Match:</b> Interface complète d'évaluation des joueurs",
        "<b>Formulaires:</b> Édition uniformisée pour tous les contenus"
    ]
    
    for page in pages:
        story.append(Paragraph(f"• {page}", bullet_style))
    
    story.append(Spacer(1, 0.15*inch))
    story.append(Paragraph("<b>Design et Styling:</b>", ParagraphStyle(
        'BoldNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=10
    )))
    
    design_text = """
    • Thème bleu marine (#1a3c5e) pour l'identité visuelle<br/>
    • Responsive design pour mobile et desktop<br/>
    • Formulaires cohérents avec classe CSS 'form-input'<br/>
    • Badges colorés pour les équipes<br/>
    • Système de pagination pour les listes longues
    """
    story.append(Paragraph(design_text, normal_justify))
    
    story.append(PageBreak())
    
    # 6. AUTHENTIFICATION
    story.append(Paragraph("6. Système d'Authentification", section_style))
    story.append(Spacer(1, 0.15*inch))
    
    auth_system = """
    Django intègre un système d'authentification robuste basé sur les sessions. FootRate l'utilise 
    pour distinguer deux niveaux d'accès :
    <br/><br/>
    <b>Utilisateurs Admin:</b><br/>
    • Identifiant: admin | Mot de passe: admin123<br/>
    • Accès complet: création, modification, suppression de contenu<br/>
    • Désignation du Man of the Match<br/>
    • Gestion des données critiques
    <br/><br/>
    <b>Utilisateurs Réguliers:</b><br/>
    • Inscription libre via le formulaire d'inscription<br/>
    • Accès en lecture à tous les contenus<br/>
    • Évaluation des joueurs uniquement<br/>
    • Visualisation des évaluations communautaires
    <br/><br/>
    <b>Sécurité:</b><br/>
    • Mots de passe hashés avec PBKDF2<br/>
    • Protection CSRF sur tous les formulaires<br/>
    • Authentification requise pour l'accès aux pages protégées (@login_required)<br/>
    • Contrôle granulaire via @admin_required pour les opérations sensibles
    """
    story.append(Paragraph(auth_system, normal_justify))
    
    story.append(PageBreak())
    
    # 7. STRUCTURE TECHNIQUE
    story.append(Paragraph("7. Structure Technique", section_style))
    story.append(Spacer(1, 0.15*inch))
    
    story.append(Paragraph("<b>7.1 Dépendances et Outils</b>", ParagraphStyle(
        'SubsectionTitle',
        parent=styles['Heading3'],
        fontSize=12,
        spaceAfter=10
    )))
    
    deps = """
    • <b>Django 4.2+:</b> Framework web principal<br/>
    • <b>Python 3.11+:</b> Langage de programmation<br/>
    • <b>SQLite:</b> Base de données relationnelle<br/>
    • <b>Pillow:</b> Traitement des images (logos)<br/>
    """
    story.append(Paragraph(deps, normal_justify))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("<b>7.2 Fichiers Clés</b>", ParagraphStyle(
        'SubsectionTitle',
        parent=styles['Heading3'],
        fontSize=12,
        spaceAfter=10
    )))
    
    files = """
    • <b>models.py:</b> Définition de Team, Player, Match, PlayerRating<br/>
    • <b>views.py:</b> Logique des vues (auth, CRUD, évaluations)<br/>
    • <b>forms.py:</b> Formulaires Django avec validation personnalisée<br/>
    • <b>urls.py:</b> Configuration des routes URL<br/>
    • <b>admin.py:</b> Interface d'administration Django<br/>
    • <b>templates/:</b> Fichiers HTML (base.html, login.html, etc.)<br/>
    • <b>static/css/style.css:</b> Stylesheet personnalisé<br/>
    """
    story.append(Paragraph(files, normal_justify))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("<b>7.3 Méthodologies de Codage</b>", ParagraphStyle(
        'SubsectionTitle',
        parent=styles['Heading3'],
        fontSize=12,
        spaceAfter=10
    )))
    
    methodology = """
    • <b>DRY (Don't Repeat Yourself):</b> Réutilisation de composants et héritages de templates<br/>
    • <b>Séparation des préoccupations:</b> Modèles, vues et templates distincts<br/>
    • <b>Validation côté serveur:</b> Contrôles stricts dans les formulaires Django<br/>
    • <b>Gestion des permissions:</b> Décorateurs pour l'accès basé sur les rôles<br/>
    • <b>Pagination:</b> Gestion efficace des listes longues
    """
    story.append(Paragraph(methodology, normal_justify))
    
    story.append(PageBreak())
    
    # 8. INSTALLATION ET UTILISATION
    story.append(Paragraph("8. Guide d'Installation et d'Utilisation", section_style))
    story.append(Spacer(1, 0.15*inch))
    
    story.append(Paragraph("<b>8.1 Installation</b>", ParagraphStyle(
        'SubsectionTitle',
        parent=styles['Heading3'],
        fontSize=12,
        spaceAfter=10
    )))
    
    install = """
    1. <b>Créer un environnement virtuel:</b><br/>
    &nbsp;&nbsp;python -m venv venv<br/>
    &nbsp;&nbsp;source venv/bin/activate (Linux/Mac) ou venv\\Scripts\\activate (Windows)
    <br/><br/>
    2. <b>Installer les dépendances:</b><br/>
    &nbsp;&nbsp;pip install -r requirements.txt
    <br/><br/>
    3. <b>Appliquer les migrations:</b><br/>
    &nbsp;&nbsp;python manage.py migrate
    <br/><br/>
    4. <b>Charger les données d'exemple:</b><br/>
    &nbsp;&nbsp;python manage.py shell < seed_data.py
    <br/><br/>
    5. <b>Démarrer le serveur:</b><br/>
    &nbsp;&nbsp;python manage.py runserver
    <br/><br/>
    6. <b>Accéder à l'application:</b><br/>
    &nbsp;&nbsp;http://127.0.0.1:8000
    """
    story.append(Paragraph(install, ParagraphStyle(
        'CodeStyle',
        parent=styles['Normal'],
        fontSize=10,
        fontName='Courier',
        leftIndent=20,
        alignment=TA_LEFT
    )))
    story.append(Spacer(1, 0.15*inch))
    
    story.append(Paragraph("<b>8.2 Comptes par Défaut</b>", ParagraphStyle(
        'SubsectionTitle',
        parent=styles['Heading3'],
        fontSize=12,
        spaceAfter=10
    )))
    
    accounts = """
    <b>Compte Admin:</b> admin / admin123 (accès complet)<br/>
    <b>Comptes Réguliers:</b> À créer via le formulaire d'inscription
    """
    story.append(Paragraph(accounts, normal_justify))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("<b>8.3 Utilisation Générale</b>", ParagraphStyle(
        'SubsectionTitle',
        parent=styles['Heading3'],
        fontSize=12,
        spaceAfter=10
    )))
    
    usage = """
    • <b>Consulter les équipes:</b> Menu principal → Équipes<br/>
    • <b>Voir les joueurs:</b> Menu principal → Joueurs<br/>
    • <b>Consulter les matchs:</b> Menu principal → Matchs<br/>
    • <b>Évaluer un match:</b> Cliquer sur un match → Évaluer les joueurs<br/>
    • <b>Gérer les contenus (Admin):</b> Utiliser le bouton Ajouter/Modifier/Supprimer
    """
    story.append(Paragraph(usage, normal_justify))
    
    story.append(PageBreak())
    
    # 9. FLUX D'UTILISATION
    story.append(Paragraph("9. Flux d'Utilisation Typique", section_style))
    story.append(Spacer(1, 0.15*inch))
    
    flux_intro = """
    Voici le parcours standard d'un utilisateur dans l'application :
    """
    story.append(Paragraph(flux_intro, normal_justify))
    story.append(Spacer(1, 0.1*inch))
    
    # Créer un tableau pour le flux
    flux_data = [
        ["Étape", "Action", "Résultat"],
        ["1", "Accès à http://127.0.0.1:8000", "Page de connexion"],
        ["2", "Connexion avec identifiants", "Redirection vers Accueil"],
        ["3", "Consulter équipes/joueurs/matchs", "Visualisation des données"],
        ["4", "Cliquer sur un match", "Affichage des joueurs et du formulaire d'évaluation"],
        ["5", "Remplir les notes (1-5 étoiles)", "Note enregistrée en base de données"],
        ["6", "Consulter la moyenne", "Moyenne recalculée automatiquement"],
        ["7", "Déconnexion", "Retour à la page de connexion"],
    ]
    
    table = Table(flux_data, colWidths=[0.6*inch, 2.2*inch, 2.2*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#1a3c5e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#f0f0f0')),
        ('GRID', (0, 0), (-1, -1), 1, black),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, HexColor('#f9f9f9')]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    
    story.append(table)
    
    story.append(PageBreak())
    
    # 10. CONCLUSION
    story.append(Paragraph("10. Conclusion", section_style))
    story.append(Spacer(1, 0.15*inch))
    
    conclusion = """
    <b>FootRate</b> est une application Django robuste et bien structurée qui démontre les 
    bonnes pratiques du développement web moderne. Elle intègre harmonieusement :
    <br/><br/>
    • Une architecture MVT clairement sépaée et maintenable<br/>
    • Un système d'authentification et d'autorisation sécurisé<br/>
    • Une base de données relationnelle bien normalisée<br/>
    • Une interface utilisateur intuitive et responsive<br/>
    • Un système d'évaluation communautaire flexible et extensible<br/>
    <br/>
    L'application peut être facilement étendue avec de nouvelles fonctionnalités telles que :
    <br/><br/>
    • Système de classement des joueurs<br/>
    • Export des statistiques en PDF/Excel<br/>
    • Graphiques d'évolution des performances<br/>
    • Notifications par email<br/>
    • API REST pour intégrations tierces<br/>
    • Interface d'administration personnalisée<br/>
    <br/>
    Le code est bien documenté, suit les conventions Django et offre une base solide 
    pour le déploiement en production ou comme projet d'apprentissage.
    <br/><br/>
    <b>FootRate est prêt pour l'utilisation et le développement futur.</b>
    """
    story.append(Paragraph(conclusion, normal_justify))
    
    story.append(Spacer(1, 0.3*inch))
    
    # Pied de page
    footer_date = f"Rapport généré le {datetime.now().strftime('%d/%m/%Y à %H:%M')}"
    story.append(Paragraph(footer_date, ParagraphStyle(
        'FooterStyle',
        parent=styles['Normal'],
        fontSize=9,
        textColor=grey,
        alignment=TA_CENTER
    )))
    
    # Construire le PDF
    doc.build(story)
    print(f"✅ Rapport PDF généré avec succès : {OUTPUT_PATH}")
    print(f"📄 Chemin complet : {os.path.abspath(OUTPUT_PATH)}")

if __name__ == '__main__':
    create_rapport()
