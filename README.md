# Tarzan Élagage

Base de site vitrine HTML5, CSS3 et JavaScript Vanilla pour **Tarzan Élagage**, entreprise d'élagage située à Péaule (56130), avec une orientation SEO local pour le Morbihan.

## Structure

- `index.html` : page d'accueil avec hero, présentation, services, galerie, avis et contact.
- `services.html` : page dédiée aux prestations.
- `galerie.html` : page préparée pour les photos de chantiers.
- `a-propos.html` : page de présentation de l'entreprise.
- `contact.html` : page de contact avec formulaire statique.
- `assets/css/` : styles globaux, header, footer et responsive.
- `assets/js/` : scripts Vanilla, dont le menu mobile.
- `assets/images/` : dossiers préparés pour logo, hero, services et galerie.
- `assets/icons/` : emplacement reserve aux icones.
- `components/` : fragments HTML réutilisables pour une future intégration avec un framework ou un moteur de templates.
- `seo/` : sitemap, robots.txt et données structurees Schema.org LocalBusiness.

## Palette

- Vert forêt : `#1f4d35`
- Vert sombre : `#143323`
- Marron bois : `#7a5130`
- Blanc : `#ffffff`
- Fond clair : `#f7f5ef`

## Utilisation

Le site est un site statique. Pour tester correctement les URLs avec dossiers (`/elagage-peaule/`), lancer un serveur HTTP depuis la racine du projet :

```bash
python3 -m http.server 8000
```

Puis ouvrir <http://localhost:8000/>. Les pages locales sont alors accessibles directement avec leurs URLs propres :

- <http://localhost:8000/elagage-peaule/>
- <http://localhost:8000/elagage-muzillac/>
- <http://localhost:8000/elagage-redon/>
- <http://localhost:8000/elagage-herbignac/>
- <http://localhost:8000/elagage-questembert/>
- <http://localhost:8000/elagage-caden/>
- <http://localhost:8000/elagage-nivillac/>
- <http://localhost:8000/elagage-ferel/>

Ne pas ouvrir `index.html` avec `file://` pour tester le routing. Le serveur Python sert automatiquement `index.html` lorsqu'une URL correspond à un dossier.

Pour un hébergement Apache, le fichier `.htaccess` à la racine active `DirectoryIndex index.html` et désactive les listings de dossiers. Il doit être conservé lors de la mise en ligne. L'hébergeur doit autoriser `AllowOverride FileInfo Index Options` ; sinon, demander l'équivalent `DirectoryIndex index.html` et la désactivation des index de répertoires dans la configuration du vhost.

## Points à personnaliser avant publication

- Remplacer les coordonnées placeholders par les données officielles.
- Ajouter les mentions legales.
- Ajouter les vraies images dans `assets/images/`.
- Mettre à jour les URL du domaine si nécessaire.
- Inserer le schema JSON-LD dans les pages ou via le futur framework.
- Connecter le formulaire de contact à un service d'envoi.
