"""Contenu du site, indépendant du design. Textes de la v2 (reformulés le
21/12/2026), réorganisés en sections typées. Les gabarits (gabarits.py)
décident de la forme et de l'ordre d'affichage."""

TEL = '06 37 44 78 03'
TEL_LIEN = 'tel:0637447803'
EMAIL = 'contact@jugla-combustibles.fr'
ADRESSE = ['29 Cours Perrier de Larsan', '33340 Lesparre-Médoc']
ITINERAIRE = 'https://www.google.com/maps/search/?api=1&query=29+Cours+Perrier+de+Larsan+33340+Lesparre-M%C3%A9doc'
HORAIRES = ['Du lundi au vendredi', '8 h 30 – 12 h 00', '14 h 00 – 17 h 30']

NAV = [
    ('accueil', '/', 'Accueil'),
    ('bois', '/bois-chauffage-qualite-vente-gironde/', 'Bois de chauffage'),
    ('fioul', '/fioul-domestique-livraison-gironde/', 'Fioul domestique'),
    ('gnr', '/gazole-non-routier-gnr-achat-livraison/', 'Gazole non routier'),
    ('contact', '/contactez-jugla-combustibles-energie/', 'Contact'),
]
LEGAL = [
    ('mentions', '/mention-legales/', 'Mentions légales'),
    ('confidentialite', '/politique-de-confidentialite/', 'Politique de confidentialité'),
    ('cgv', '/conditions-generales-de-vente/', 'Conditions générales de vente'),
]
CHEMINS = {k: c for k, c, _ in NAV + LEGAL}

PRODUITS = [
    {'cle': 'bois', 'icone': 'icone-bois.svg', 'titre': 'Bois de chauffage',
     'texte': 'Un bois de chauffage de premier choix, qui chauffe bien et coûte peu, livré sans tarder chez vous, où que vous soyez en Gironde.'},
    {'cle': 'fioul', 'icone': 'icone-fioul.svg', 'titre': 'Fioul domestique',
     'texte': 'Nous livrons aussi du fioul domestique, pour un chauffage régulier et économique, à Lesparre-Médoc, Saint-Laurent-Médoc et partout en Gironde, dans des délais courts.'},
    {'cle': 'gnr', 'icone': 'icone-gnr.svg', 'titre': 'Gazole non routier (GNR)',
     'texte': 'Pour vos tracteurs et vos engins de chantier, nous livrons un gazole non routier de qualité à Vendays-Montalivet, Pauillac, Saint-Vivien-Médoc et dans toute la Gironde, dans des délais courts.'},
]

CHIFFRES = [('1953', 'année de création'), ('3', 'générations de la même famille'),
            ('40 km', 'de rayon de livraison autour du dépôt'), ('250 L', 'de fioul minimum par livraison')]

PAGES = {}

PAGES['accueil'] = {
    'sections': [
        {'type': 'hero', 'surtitre': 'Lesparre-Médoc · depuis 1953',
         'titre': 'Bois, fioul et GNR livrés dans tout le Médoc',
         'intro': 'Entreprise familiale installée à Lesparre-Médoc depuis 1953, Jugla Combustibles en est aujourd’hui à sa troisième génération. Particuliers comme professionnels nous confient leur approvisionnement : bois de chauffage livré dans tout le Médoc, fioul premium et gazole non routier (GNR).',
         'image': 'accueil-poele-a-bois', 'alt': 'Poêle à bois allumé, bûches rangées à côté',
         'note': 'Livraison à Lesparre-Médoc et partout dans le Médoc, jusqu’à 40 km autour du dépôt.'},
        {'type': 'produits', 'titre': 'Bois, fioul, gazole : une réponse adaptée à chaque besoin',
         'intro': 'Un bois qui brûle bien, un fioul qui chauffe sans faiblir, un gazole fait pour vos engins agricoles : dites-nous ce dont vous avez besoin, nous nous chargeons du reste.'},
        {'type': 'chiffres'},
        {'type': 'atouts', 'titre': 'Ce qui fait la différence chez Jugla Combustibles', 'items': [
            {'titre': 'Une maison du Médoc depuis 1953', 'image': 'savoir-faire-hache', 'alt': 'Hache plantée dans une souche',
             'texte': 'Plus de 70 ans de présence en Gironde : notre famille connaît le métier, le territoire et ses habitants, et c’est cette proximité que nos clients viennent chercher.',
             'citation': 'Une entreprise d’ici, qui sait ce dont vous avez besoin et qui vous sert vite, bien et sans détour.'},
            {'titre': 'Des combustibles choisis un par un', 'image': 'bois-fendu', 'alt': 'Bois de chauffage fendu et empilé',
             'texte': 'Bois, fioul ou GNR : nous ne retenons que des produits qui tiennent leurs promesses à l’usage, au juste prix.',
             'citation': 'Un bon combustible, c’est plus de chaleur pour moins de dépense, été comme hiver.'},
            {'titre': 'Une livraison qui suit votre agenda', 'image': 'depot-fioul', 'alt': 'Dépôt de stockage de fioul',
             'texte': 'Nos véhicules et notre organisation nous permettent de livrer chez vous ou sur votre site, à l’heure convenue, partout en Gironde.',
             'citation': 'Particulier ou professionnel, vous êtes livré rapidement, là où vous en avez besoin.'},
        ]},
        {'type': 'texte_image', 'id': 'bois', 'surtitre': 'Bois de chauffage',
         'titre': 'Du bois de chauffage de qualité, livré à Lesparre-Médoc et en Gironde',
         'paragraphes': [
             'Voilà plus de 70 ans que Jugla Combustibles fournit le Médoc en bois de chauffage de premier choix, trié avec attention. Chêne, acacia ou bois blanc : choisissez l’essence qui vous convient, en bûches de 50, 33 ou 25 cm, pour vous chauffer efficacement sans vous ruiner.',
             'Notre bois provient directement de grands groupes forestiers : il brûle bien, longtemps, et dans le respect de la forêt. Particulier ou professionnel, nous vous aidons à choisir le bois qui convient le mieux à votre poêle, à votre insert ou à votre cheminée.',
             'Nous livrons rapidement jusqu’à 40 km autour de Lesparre-Médoc, notamment à Hourtin, Vendays-Montalivet et Saint-Laurent-Médoc, et plus largement dans toute la Gironde.'],
         'points': ['Une qualité contrôlée', 'À la mesure de votre appareil', 'Livré vite, quand vous voulez', 'Bon pour le budget et la planète', 'Le métier dans la famille'],
         'image': 'bois-buches-empilees', 'alt': 'Bûches de bois de chauffage empilées', 'lien': 'bois'},
        {'type': 'texte_image', 'id': 'fioul', 'surtitre': 'Fioul domestique',
         'titre': 'Le fioul domestique livré chez vous en Gironde, pour un chauffage sans surprise',
         'paragraphes': [
             'Que vous soyez un particulier ou une entreprise, Jugla Combustibles vous livre un fioul domestique de qualité, qui chauffe bien et à moindre coût. Chaudière fioul ou installation hybride : votre équipement tourne à plein régime, même au cœur des hivers les plus froids.',
             'Nous livrons rapidement, à la date qui vous arrange, jusqu’à 40 km autour de Lesparre-Médoc (Pauillac, Hourtin, Vendays-Montalivet…) et partout en Gironde.',
             'Commandez dès 250 litres : nous vous livrons un fioul de première qualité, au moment où vous en avez besoin. Et parce que nous connaissons notre métier, nous vous aidons aussi à anticiper vos commandes et à maîtriser votre consommation.'],
         'citation': 'Pour votre chauffage au fioul, faites appel à un fournisseur sérieux : demandez votre devis personnalisé dès aujourd’hui.',
         'image': 'camion-citerne', 'alt': 'Camion-citerne de livraison', 'lien': 'fioul'},
        {'type': 'texte_image', 'id': 'gnr', 'surtitre': 'Gazole non routier',
         'titre': 'Gazole non routier (GNR) : le carburant de vos engins agricoles et professionnels en Gironde',
         'paragraphes': [
             'Engins agricoles, industriels ou de chantier : Jugla Combustibles vous fournit en gazole non routier (GNR) pensé pour eux. Ce carburant de qualité fait tourner vos machines à plein rendement, dans le respect des normes environnementales actuelles.',
             'Nous livrons rapidement, à la date convenue, jusqu’à 40 km autour de Lesparre-Médoc (Hourtin, Vendays-Montalivet, Pauillac…) et partout en Gironde. Nos camions-citernes sont équipés pour servir aussi bien les exploitations agricoles que les chantiers.',
             'Nous vous livrons un carburant fiable, dans la quantité qui vous convient, et nous vous conseillons pour organiser vos réapprovisionnements au mieux. Où que vous travailliez en Gironde, vos engins ne manquent jamais de carburant.'],
         'points': ['Un carburant de qualité, aux normes', 'Dans le respect de l’environnement', 'Pensé pour le travail des professionnels'],
         'image': 'gnr-tracteur-labour', 'alt': 'Tracteur labourant un champ', 'lien': 'gnr'},
        {'type': 'infos', 'titre': 'À savoir avant de nous appeler',
         'horaires': ['Du lundi au vendredi', '8 h 30 à 12 h 00', '14 h 00 à 17 h 30']},
        {'type': 'cta'},
    ]
}

FAQ_BOIS = [
    ('Le bois arrive-t-il prêt à brûler ?', '<p>Oui. Il a séché <strong>18 à 24 mois</strong> et son humidité est passée sous les 20 % : il s’allume facilement et donne toute sa chaleur. Pour qu’il le reste, rangez-le à l’abri de la pluie, sur des palettes, et laissez l’air passer sur les côtés du tas.</p>'),
    ('Mes bûches rentreront-elles dans mon poêle ?', '<p>Mesurez la profondeur de votre foyer avant de commander, puis retirez quelques centimètres pour pouvoir charger sans forcer. Nous coupons en <strong>50 cm</strong> et <strong>33 cm</strong>, ce qui convient à la plupart des appareils, et en <strong>25 cm</strong> pour les petits foyers.</p>'),
    ('Combien de stères pour passer l’hiver ?', '<p>Repères pour une année :</p><ul><li><strong>Appoint ou petite surface :</strong> 5 à 8 stères.</li><li><strong>Maison moyenne chauffée au bois :</strong> 8 à 12 stères.</li><li><strong>Grande maison ou chauffage principal intensif :</strong> 12 stères et plus.</li></ul><p>Dans le doute, appelez-nous : on vous aide à estimer.</p>'),
    ('Chêne, acacia ou bois blanc : que choisir ?', '<p>Pour un poêle ou un insert qui tourne longtemps, le chêne. Pour une cheminée ouverte et une chaleur vive, l’acacia. Pour allumer et relancer le feu, le bois blanc. Un mélange d’essences reste le choix le plus économique pour un usage courant.</p>'),
    ('Que faut-il prévoir le jour de la livraison ?', '<p>Le bois est livré en vrac, dès 1 stère, par un camion de 7,5 tonnes. Prévoyez un accès dégagé jusqu’à l’endroit où il sera déchargé, signalez-nous toute difficulté d’accès à la commande, et soyez présent au créneau convenu.</p>'),
    ('Puis-je annuler ma commande de bois ?', '<p>Si vous êtes un particulier et avez commandé à distance (par téléphone ou par e-mail), vous disposez de 14 jours après la livraison pour changer d’avis. Le retour du bois est à vos frais ; nous vous en indiquons le montant estimé avant la commande. Les conditions sont détaillées dans nos <a href="/conditions-generales-de-vente/">conditions générales de vente</a>.</p>'),
]

PAGES['bois'] = {
    'sections': [
        {'type': 'hero', 'surtitre': 'Bois de chauffage',
         'titre': 'Bois de chauffage de premier choix : vente et livraison dans tout le Médoc',
         'intro': 'Un bois de chauffage de premier choix, pour chaque besoin et chaque appareil. Plusieurs essences, des longueurs à la carte et une livraison rapide à Lesparre-Médoc, Hourtin, Saint-Vivien-Médoc, Pauillac, Soulac et partout dans le Médoc : tout est fait pour que vous ayez chaud sans trop dépenser.',
         'image': 'bois-buches-empilees', 'alt': 'Bûches de bois de chauffage empilées'},
        {'type': 'texte_image', 'id': 'pourquoi', 'titre': 'Le bois Jugla en quatre points',
         'paragraphes': ['Choisir le bois de Jugla Combustibles, c’est miser sur un combustible de qualité, qui chauffe bien et respecte la forêt. Poêle, cheminée ou insert : notre bois sec et certifié brûle proprement et vous fait faire des économies. Plusieurs essences, plusieurs longueurs, et un approvisionnement responsable : vous trouvez forcément le bois qu’il vous faut.'],
         'liste': [('Premier choix', 'un bois sec, prêt à brûler, venu de forêts certifiées.'),
                   ('Bon rendement', 'une chaleur régulière et durable, pour une facture allégée.'),
                   ('Choix', 'plusieurs essences et plusieurs longueurs, selon votre appareil.'),
                   ('Forêt préservée', 'un approvisionnement responsable, à l’impact limité.')],
         'image': 'bois-pres-du-foyer', 'alt': 'Bûches rangées près d’un foyer en pierre'},
        {'type': 'texte_image', 'id': 'livraison', 'titre': 'Livraison chez vous ou à votre entreprise',
         'paragraphes': ['Nous livrons votre bois rapidement et à la date convenue, chez vous ou sur votre site professionnel. Depuis Lesparre-Médoc, nous couvrons 40 km à la ronde : Hourtin, Saint-Vivien-Médoc, Vendays-Montalivet, Pauillac et de nombreuses autres communes de Gironde. Nos camions sont équipés pour livrer le bois en vrac dans de bonnes conditions, dès 1 stère commandé.'],
         'points': ['Bois livré en vrac, chez vous ou sur votre lieu de travail.', 'Des camions de 7,5 tonnes, qui passent partout.'],
         'image': 'bois-fendu', 'alt': 'Bois de chauffage fendu et empilé'},
        {'type': 'faq', 'titre': 'Avant de commander votre bois', 'items': FAQ_BOIS},
        {'type': 'essences', 'titre': 'Le petit guide pour choisir son bois',
         'intro': 'Notre bois de chauffage est trié avec soin pour chauffer efficacement et brûler de façon régulière. Prenez l’essence qui correspond à votre usage :',
         'essences': [('Chêne', 'Un bois dense qui se consume lentement et chauffe longtemps.'),
                      ('Acacia', 'Pour une chaleur forte et soutenue.'),
                      ('Bois blanc', 'Il s’enflamme vite, parfait pour démarrer le feu et chauffer rapidement.')],
         'longueurs_intro': 'Autre avantage : vous choisissez aussi la longueur de vos bûches, pour qu’elles entrent sans peine dans votre appareil.',
         'longueurs': ['50 cm', '33 cm', '25 cm']},
        {'type': 'encadre', 'titre': 'Pour allumer le feu : rognures et chutes de bois',
         'paragraphes': ['Le bois de chauffage n’est pas notre seul produit. Jugla Combustibles propose aussi d’autres combustibles, pour le chauffage de la maison comme pour des usages plus particuliers, toujours avec la même exigence de qualité.',
                         '<strong>Dans notre offre :</strong> rognures et chutes de bois, vendues au m³ ; elles s’allument vite et coûtent peu.',
                         'Chaque produit existe en sacs pratiques de 25 kg, pour les particuliers comme pour les professionnels.']},
        {'type': 'cta'},
    ]
}

PAGES['fioul'] = {
    'sections': [
        {'type': 'hero', 'surtitre': 'Fioul domestique',
         'titre': 'Fioul domestique en Gironde : la chaleur chez vous, sans se ruiner',
         'intro': 'Pour un hiver au chaud sans souci, nous vous livrons un fioul domestique de qualité, disponible en version premium. Livraison rapide dès 250 litres à Lesparre-Médoc, Hourtin, Pauillac et partout en Gironde. Un chauffage efficace, maîtrisé côté budget et taillé pour les hivers du Médoc.',
         'image': 'chaleur-fioul', 'alt': 'Radiateur dans une pièce chauffée'},
        {'type': 'avantages', 'titre': 'Le fioul en trois atouts', 'items': [
            ('Une chaleur égale et agréable', 'Le fioul diffuse une chaleur stable, même quand le froid s’installe pour de bon.'),
            ('Une vraie tranquillité', 'Une cuve bien remplie, et vous voilà chauffé pour longtemps, sans penser au prochain plein.'),
            ('Un choix raisonnable', 'Pour une maison équipée d’une chaudière, le fioul domestique reste rentable, entre bon rendement et coût maîtrisé.')]},
        {'type': 'comparaison', 'titre': 'Bois ou fioul, que choisir pour votre maison ?',
         'intro': 'Bois ou fioul, la bonne réponse dépend de votre maison, de votre quotidien et de ce qui compte le plus pour vous. Voici, point par point, les atouts et les limites de chaque énergie.',
         'colonnes': [
             {'titre': 'Le fioul : simple et autonome', 'intro': 'Le fioul domestique convient aux foyers qui veulent une chaleur fiable et régulière, sans avoir à s’en occuper.',
              'items': [('Une chaleur égale dans toute la maison', 'la chaudière répartit la chaleur pièce par pièce, et le confort reste le même au plus fort de l’hiver.'),
                        ('Peu de place à prévoir', 'le fioul se garde dans une cuve, enterrée ou hors sol, qui n’encombre ni la maison ni le jardin.'),
                        ('Un entretien à ne pas oublier', 'pour que la chaudière garde tout son rendement et ne tombe pas en panne, faites-la entretenir régulièrement.')],
              'conclusion': 'Le fioul convient donc aux maisons équipées d’une chaudière, aux grandes surfaces et aux familles qui veulent une solution sans contrainte.'},
             {'titre': 'Le bois : naturel et économique', 'intro': 'Le bois de chauffage, lui, plaira à ceux qui veulent une énergie naturelle et bon marché.',
              'items': [('Une énergie verte', 'le bois se renouvelle et, bien géré, son bilan carbone est neutre : un bon moyen d’alléger son empreinte sur l’environnement.'),
                        ('Un prix attractif', 'le bois coûte souvent moins cher que les autres énergies, a fortiori quand il vient d’à côté, comme celui de Jugla Combustibles.'),
                        ('De la place pour le stocker', 'il faut un abri sec et aéré pour garder son bois en bon état.'),
                        ('Un peu plus d’attention', 'à la différence du fioul, il faut recharger soi-même le poêle ou la cheminée, ce qui prend du temps et de l’énergie.')],
              'conclusion': 'Le bois s’adresse donc à ceux qui aiment la chaleur d’un vrai feu et qui ont la place et le temps de s’en occuper.'}]},
        {'type': 'texte_image', 'id': 'offre', 'titre': 'Notre fioul : un seul, en qualité premium',
         'paragraphes': ['Chaque maison se chauffe à sa façon. Nous avons donc fait le choix d’un seul fioul domestique, sélectionné avec soin pour convenir à tous les usages.',
                         '<strong>Fioul premium :</strong> grâce à ses additifs performants, il fait mieux travailler votre chaudière, limite l’encrassement du circuit et ménage vos équipements dans la durée. De quoi consommer moins et espacer l’entretien.'],
         'citation': 'Choisir le fioul premium, c’est opter pour un chauffage sûr et bien dimensionné, avec la qualité et le service de Jugla Combustibles.',
         'image': 'camion-citerne', 'alt': 'Camion-citerne de livraison'},
        {'type': 'cta'},
    ]
}

PAGES['gnr'] = {
    'sections': [
        {'type': 'hero', 'surtitre': 'Gazole non routier',
         'titre': 'Gazole non routier (GNR) dans le Médoc : le carburant des agriculteurs et des professionnels',
         'intro': 'Agriculture, industrie, travaux publics : dans le Médoc, le gazole non routier (GNR) fait tourner les machines. Tracteurs, moissonneuses-batteuses, engins de chantier et tous les véhicules qui ne roulent pas sur la route trouvent en lui un carburant solide, sur lequel on peut compter.',
         'image': 'gnr-tracteur-labour', 'alt': 'Tracteur labourant un champ'},
        {'type': 'raisons', 'titre': 'Ce que le GNR change pour vos engins', 'groupes': [
            ('Des moteurs qui donnent tout', ['Sa formule permet à vos moteurs de tourner sans à-coups et avec efficacité, même sous forte charge.', 'Sa combustion propre limite l’encrassement du moteur, qui garde sa puissance et sa nervosité.']),
            ('Des engins qui vieillissent mieux', ['Sa composition ménage les pièces mécaniques et allonge la vie de vos engins.', 'Moins d’entretien, moins de pannes : vos machines travaillent davantage.']),
            ('En règle avec l’environnement', ['Pauvre en soufre, le GNR respecte les normes européennes en vigueur et rejette moins de polluants.', 'Il convient tout particulièrement aux entreprises attentives à leur impact sur l’environnement et aux exigences réglementaires.'])]},
        {'type': 'article', 'titre': 'Aux champs, sur les chantiers, à l’atelier', 'paragraphes': [
            '<strong>Aux champs.</strong> Tracteurs et moissonneuses-batteuses passent de longues journées en charge. Le GNR leur garde leur puissance, du labour à la récolte.',
            '<strong>Sur les chantiers.</strong> Pelleteuses, grues et engins de terrassement ont besoin d’un carburant régulier, qui limite l’encrassement et espace les immobilisations.',
            '<strong>À l’atelier et à l’usine.</strong> Le matériel industriel tourne sans à-coups, avec un carburant pauvre en soufre, conforme aux normes européennes.',
            'Nous vous livrons sur votre exploitation ou votre site : appelez-nous pour convenir de la quantité et de la date.'],
         'galerie': [('gnr-pelleteuse', 'Pelleteuse sur un chantier'), ('gnr-champ', 'Tracteur au travail dans un champ'), ('gnr-tracteur-prairie', 'Tracteur dans une prairie')]},
        {'type': 'cta'},
    ]
}

FAQ_CONTACT = [
    ('Comment se passe une commande ?', '<p>Appelez-nous au <strong>06 37 44 78 03</strong>, écrivez à <strong>contact@jugla-combustibles.fr</strong> ou utilisez le formulaire ci-dessus. Avant de vous engager, nous vous confirmons le produit, la quantité, le prix total et la date de livraison.</p>'),
    ('Y a-t-il une quantité minimum ?', '<p>Le bois se livre à partir de <strong>1 stère</strong>, le fioul domestique à partir de <strong>250 litres</strong>. Pour le gazole non routier, appelez-nous : la quantité dépend de votre matériel et de votre stockage.</p>'),
    ('Dans quelles communes livrez-vous ?', '<p>Dans un rayon de 40 km autour de Lesparre-Médoc : Hourtin, Vendays-Montalivet, Pauillac, Saint-Vivien-Médoc, Soulac et les communes voisines. Nous livrons aussi ailleurs en Gironde : demandez-nous.</p>'),
    ('Dois-je être présent à la livraison ?', '<p>Oui, vous ou une personne de confiance, au créneau convenu. Pour le fioul et le GNR, indiquez-nous la place disponible dans votre cuve ; pour le bois, l’endroit où le décharger et la façon d’y accéder.</p>'),
    ('Comment puis-je payer ?', '<p>Les particuliers règlent à la livraison, par carte bancaire, chèque, virement ou en espèces dans la limite légale. Les professionnels reçoivent une facture payable à 20 jours, sauf accord différent.</p>'),
    ('Livrez-vous aussi les professionnels ?', '<p>Oui : exploitations agricoles, entreprises du bâtiment et des travaux publics et artisans. Nous livrons le gazole non routier pour vos engins et le bois directement sur votre site.</p>'),
]

PAGES['contact'] = {
    'sections': [
        {'type': 'hero', 'surtitre': 'Contact',
         'titre': 'Une question, une commande ? Parlons de votre énergie en Gironde',
         'intro': 'Appelez-nous, écrivez-nous ou passez au dépôt de Lesparre-Médoc : nous vous répondons et nous fixons ensemble la date de livraison.',
         'image': 'bois-contact', 'alt': 'Bûches de bois de chauffage empilées'},
        {'type': 'contact'},
        {'type': 'faq', 'titre': 'Commander, être livré, payer : l’essentiel', 'items': FAQ_CONTACT},
    ]
}

for _cle in ('mentions', 'confidentialite', 'cgv'):
    PAGES[_cle] = {'sections': [{'type': 'legal'}]}
