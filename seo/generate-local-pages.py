#!/usr/bin/env python3
"""Generate the local SEO landing pages from seo/local-pages.json."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "seo/local-pages.json").read_text(encoding="utf-8"))
BY_NAME = {city["name"].casefold(): city for city in DATA}


def esc(value):
    return html.escape(str(value), quote=True)


def city_link(name, current_slug):
    city = BY_NAME.get(name.casefold())
    if city is None:
        return f'<li><span>{esc(name)}</span></li>'
    slug = city["slug"]
    if slug == current_slug:
        return f'<li><span aria-current="page">{esc(name)}</span></li>'
    return f'<li><a href="../elagage-{esc(slug)}/">{esc(name)}</a></li>'


def faq_schema(city):
    return [
        {"@type": "Question", "name": question, "acceptedAnswer": {"@type": "Answer", "text": answer}}
        for question, answer in city["faq"]
    ]


def page(city):
    name = city["name"]
    slug = city["slug"]
    url = f"https://tarzan-elagage.fr/elagage-{slug}/"
    neighbors = "\n".join(city_link(neighbor, slug) for neighbor in city["neighbors"])
    faq_html = "\n".join(
        f'''        <details>
          <summary>{esc(question)}</summary>
          <p>{esc(answer)}</p>
        </details>'''
        for question, answer in city["faq"]
    )
    gallery_html = "\n".join(
        f'''        <figure>
          <img src="../assets/images/galerie/{esc(image)}" alt="Photo générale d'une intervention arboricole de Tarzan Élagage" loading="lazy">
          <figcaption>Photo générale d'une intervention arboricole.</figcaption>
        </figure>'''
        for image in city["gallery_images"]
    )
    other_city_cards = "\n".join(
        (
            f'''        <article class="local-other-card local-other-card--current" aria-current="page">
          <h3>{esc(other["name"])}</h3><span class="local-other-card__postal">{esc(other["postal_code"])}</span>
          <p>Page actuellement consultée</p>
        </article>'''
            if other["slug"] == slug
            else f'''        <a class="local-other-card" href="../elagage-{esc(other["slug"])}/">
          <h3>{esc(other["name"])}</h3><span class="local-other-card__postal">{esc(other["postal_code"])}</span>
          <p>Voir la page locale</p>
        </a>'''
        )
        for other in DATA
    )
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Accueil", "item": "https://tarzan-elagage.fr/"},
                {"@type": "ListItem", "position": 2, "name": "Zones d'intervention", "item": "https://tarzan-elagage.fr/#zones-intervention"},
                {"@type": "ListItem", "position": 3, "name": f"Élagage à {name}", "item": url},
            ]},
            {"@type": "Service", "name": f"Élagage à {name}", "serviceType": "Élagage et entretien des arbres", "areaServed": {"@type": "City", "name": name, "postalCode": city["postal_code"]}, "provider": {"@id": "https://tarzan-elagage.fr/#business"}, "url": url},
            {"@type": "FAQPage", "mainEntity": faq_schema(city)},
        ],
    }
    schema_json = json.dumps(schema, ensure_ascii=False, indent=2)
    service_cards = [
        ("🌳", "Élagage", "Taille du bois mort, éclaircie et mise en sécurité selon les besoins de l'arbre."),
        ("🪓", "Abattage et démontage", "Retrait d'un arbre et organisation de la descente des branches quand la situation le demande."),
        ("✂", "Taille de haies", "Entretien et réduction des haies, à différentes hauteurs et selon la configuration du terrain."),
        ("🌿", "Entretien des extérieurs", "Dessouchage, débroussaillage et entretien des espaces verts en complément des travaux d'arbres."),
    ]
    service_html = "\n".join(
        f'''        <article class="local-service-card">
          <span class="local-service-card__icon" aria-hidden="true">{icon}</span>
          <h3>{title}</h3>
          <p>{description}</p>
          <a href="../services/index.html">Voir les prestations</a>
        </article>'''
        for icon, title, description in service_cards
    )
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link rel="canonical" href="{url}">
  <title>{esc(city["title"])}</title>
  <meta name="description" content="{esc(city["description"])}">
  <meta property="og:title" content="{esc(city["title"])}">
  <meta property="og:description" content="{esc(city["description"])}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="https://tarzan-elagage.fr/assets/images/galerie/{esc(city["hero_image"])}">
  <link rel="icon" type="image/png" href="../assets/images/logo/logo.png">
  <link rel="stylesheet" href="../assets/css/style.css?v=20260930-1">
  <link rel="stylesheet" href="../assets/css/header.css?v=20260930-1">
  <link rel="stylesheet" href="../assets/css/footer.css?v=20260924-2">
  <link rel="stylesheet" href="../assets/css/responsive.css?v=20260930-1">
  <link rel="stylesheet" href="../assets/css/local-pages.css?v=20261001-1">
  <script type="application/ld+json">
{schema_json}
  </script>
</head>
<body class="local-page">
  <header class="site-header" data-site-header>
    <div class="container site-header__inner">
      <a class="site-logo" href="../index.html" aria-label="Accueil Tarzan Élagage"><img class="site-logo__image" src="../assets/images/logo/logo.png" alt="Logo Tarzan Élagage" width="110" height="110"></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="primary-navigation" data-menu-toggle><span class="menu-toggle__line"></span><span class="menu-toggle__label">Menu</span></button>
      <nav class="site-nav" id="primary-navigation" aria-label="Navigation principale" data-menu>
        <a class="site-nav__link" href="../index.html">Accueil</a><a class="site-nav__link" href="../services/index.html">Services</a><a class="site-nav__link" href="../galerie/index.html">Galerie</a><a class="site-nav__link" href="../a-propos/index.html">À propos</a><a class="site-nav__link" href="../contact/index.html">Contact</a>
      </nav>
      <button class="theme-toggle" type="button" aria-label="Activer le mode sombre" aria-pressed="false" data-theme-toggle><span class="theme-toggle__icon" aria-hidden="true">☾</span><span class="theme-toggle__label">Mode sombre</span></button>
      <a class="button button--primary site-header__cta" href="../contact/index.html">Demander un devis</a>
    </div>
  </header>

  <main>
    <section class="local-hero"><div class="local-container local-hero__grid">
      <nav class="local-breadcrumb" aria-label="Fil d'Ariane"><a href="../index.html">Accueil</a> → <a href="../index.html#zones-intervention">Zones d'intervention</a> → <span>Élagage à {esc(name)}</span></nav>
      <div><p class="local-kicker">Élagage dans le {esc(city["department"])}</p><h1 class="local-hero__title">Élagage à {esc(name)}</h1><p class="local-hero__lead">Tarzan Élagage intervient à {esc(name)} et dans les environs pour l'élagage, la taille, l'abattage et l'entretien des arbres.</p><div class="local-hero__actions"><a class="button button--primary" href="../contact/index.html">Demander un devis</a><a class="button button--secondary" href="tel:+33682594584">Appeler le 06 82 59 45 84</a></div></div>
      <figure class="local-hero__visual"><img src="../assets/images/galerie/{esc(city["hero_image"])}" alt="Intervention arboricole générale de Tarzan Élagage" fetchpriority="high"><figcaption class="local-hero__note"><strong>Tarzan Élagage</strong><span>Intervention locale</span><span>Devis sur demande</span></figcaption></figure>
    </div></section>

    <section class="local-section" aria-labelledby="city-title"><div class="local-container local-city-intro"><div class="local-city-intro__copy"><p class="local-section-kicker">Votre élagueur à {esc(name)}</p><h2 id="city-title">Une intervention pensée pour votre terrain</h2><p class="local-copy">{esc(city["intro"])}</p></div><aside class="local-city-card"><span class="local-city-card__pin" aria-hidden="true">⌖</span><h3>{esc(name)}</h3><p class="local-city-card__postal">{esc(city["postal_code"])}</p><dl><dt>Département</dt><dd>{esc(city["department"])}</dd><dt>Zone</dt><dd>Commune et secteurs voisins</dd><dt>Demande</dt><dd>Devis adapté au chantier</dd></dl></aside></div></section>

    <section class="local-section local-section--muted" aria-labelledby="services-title"><div class="local-container"><div class="local-section__heading"><p class="local-section-kicker">Nos interventions à {esc(name)}</p><h2 id="services-title">Des prestations pour les arbres et les extérieurs</h2><p>Une demande peut concerner une seule prestation ou plusieurs opérations d'entretien, selon la situation observée.</p></div><div class="local-service-grid">{service_html}</div></div></section>

    <section class="local-section" aria-labelledby="trust-title"><div class="local-container"><div class="local-section__heading"><p class="local-section-kicker">Pourquoi Tarzan Élagage ?</p><h2 id="trust-title">Un savoir-faire arboricole présenté clairement</h2></div><div class="local-trust-grid"><article class="local-trust-card"><span class="local-trust-card__value">15+</span><h3>années d'expérience</h3><p>Une expérience mise en avant par l'entreprise dans l'accompagnement des chantiers.</p></article><article class="local-trust-card"><span class="local-trust-card__value">↗</span><h3>Travaux sur corde</h3><p>Une compétence adaptée à certains arbres et accès difficiles, après étude du site.</p></article><article class="local-trust-card"><span class="local-trust-card__value">✓</span><h3>Sécurité</h3><p>Les conditions d'accès et l'environnement sont pris en compte avant l'intervention.</p></article><article class="local-trust-card"><span class="local-trust-card__value">◎</span><h3>Travail soigné</h3><p>Une organisation attentive et un chantier propre selon la prestation choisie.</p></article></div></div></section>

    <section class="local-section local-section--muted" aria-labelledby="local-info-title"><div class="local-container local-split"><div class="local-split__copy"><p class="local-section-kicker">Tarzan Élagage à {esc(name)}</p><h2 id="local-info-title">Une réponse adaptée aux contraintes locales</h2><p>{esc(city["local"])}</p><p>Pour préparer l'échange, indiquez la hauteur approximative, le nombre d'arbres, les accès et les éléments à protéger autour de la zone de travail.</p><span class="local-split__label">{esc(name)} · {esc(city["postal_code"])}</span></div><figure class="local-city-visual"><img src="../assets/images/villes/{esc(city["city_image"])}" alt="Emplacement réservé à une photo vérifiée de {esc(name)}" loading="lazy"><figcaption>Emplacement réservé à une photo vérifiée de la commune. Aucune photo locale n'est attribuée sans identification.</figcaption></figure></div></section>

    <section class="local-section" aria-labelledby="area-title"><div class="local-container"><div class="local-section__heading"><p class="local-section-kicker">Zone d'intervention</p><h2 id="area-title">J'interviens à {esc(name)} et dans les communes voisines</h2><p>{esc(city["local"])}</p></div><ul class="local-chip-list">{neighbors}</ul></div></section>

    <section class="local-section local-section--muted" aria-labelledby="gallery-title"><div class="local-container"><div class="local-section__heading"><p class="local-section-kicker">Réalisations</p><h2 id="gallery-title">Des travaux réalisés avec soin</h2><p>Ces images sont des photos générales de Tarzan Élagage. Elles ne sont pas présentées comme des chantiers réalisés à {esc(name)}.</p></div><div class="local-gallery">{gallery_html}</div></div></section>

    <section class="local-section" aria-labelledby="quote-title"><div class="local-container"><div class="local-cta"><p class="local-section-kicker">Votre projet à {esc(name)}</p><h2 id="quote-title">Besoin d'un élagueur à {esc(name)} ?</h2><p>Présentez votre arbre, votre haie ou votre terrain. Tarzan Élagage vous répond pour étudier la prestation adaptée.</p><a class="button button--secondary" href="../contact/index.html">Demander un devis</a></div></div></section>

    <section class="local-section local-section--muted" aria-labelledby="faq-title"><div class="local-container"><div class="local-section__heading"><p class="local-section-kicker">Questions fréquentes</p><h2 id="faq-title">L'élagage à {esc(name)} en pratique</h2></div><div class="local-faq">{faq_html}</div></div></section>

    <section class="local-section" aria-labelledby="other-cities-title"><div class="local-container"><div class="local-section__heading"><p class="local-section-kicker">Maillage local</p><h2 id="other-cities-title">Nos autres zones d'intervention</h2><p>Consultez la page dédiée à votre commune pour retrouver les informations et prestations du secteur.</p></div><div class="local-other-grid">{other_city_cards}</div></div></section>
  </main>

  <footer class="site-footer"><div class="container site-footer__grid"><div class="site-footer__brand"><p>Élagage, abattage et entretien d'espaces verts à Péaule et dans le Morbihan.</p></div><div><h2 class="site-footer__title">Coordonnées</h2><address class="site-footer__address">Péaule, 56130, France<br>Téléphone : <a href="tel:+33682594584">06 82 59 45 84</a><br>Email : <a href="mailto:tarzan.elagage56@gmail.com">tarzan.elagage56@gmail.com</a></address></div><div><h2 class="site-footer__title">Zone d'intervention</h2><p><a href="../index.html#zones-intervention">Voir les zones prioritaires</a></p></div><div><h2 class="site-footer__title">Liens utiles</h2><ul class="site-footer__links"><li><a href="../services/index.html">Services</a></li><li><a href="../contact/index.html">Demander un devis</a></li><li><a href="../mentions-legales/index.html">Mentions légales</a></li><li><a href="../politique-confidentialite/index.html">Politique de confidentialité</a></li><li><a href="https://paysagistes.nosavis.com">Avis clients sur NosAvis</a></li><li><a href="https://share.google/llDykij79IHZHO8C2" target="_blank" rel="noopener noreferrer">Voir notre fiche Google Business</a></li></ul></div></div><div class="site-footer__bottom"><div class="container"><p>&copy; 2026 Tarzan Élagage. Tous droits réservés.</p></div></div></footer>
  <script src="../assets/js/menu.js" defer></script><script src="../assets/js/main.js?v=20261001-2" defer></script>
</body>
</html>
'''


for city in DATA:
    destination = ROOT / f"elagage-{city['slug']}" / "index.html"
    destination.parent.mkdir(exist_ok=True)
    destination.write_text(page(city), encoding="utf-8")
    print(destination.relative_to(ROOT))
