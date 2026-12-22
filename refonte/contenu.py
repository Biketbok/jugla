"""Contenu du site, indépendant du design. Textes de la v2 (reformulés le
21/12/2026), réorganisés en sections typées. Les gabarits (gabarits.py)
décident de la forme et de l'ordre d'affichage."""

TEL = '06 37 44 78 03'
TEL_LIEN = 'tel:0637447803'
EMAIL = 'contact@jugla-combustibles.fr'
ADRESSE = ['29 Cours Perrier de Larsan', '33340 Lesparre-Médoc']
ITINERAIRE = 'https://www.google.com/maps/search/?api=1&query=29+Cours+Perrier+de+Larsan+33340+Lesparre-M%C3%A9doc'
HORAIRES = ['Du lundi au vendredi', '8 h 30 – 12 h 00', '14 h 30 – 17 h 00']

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
    ('Combien de bois faut-il prévoir ?', '<p>Tout dépend de la surface à chauffer et de votre usage :</p><ul><li><strong>Petite maison ou chauffage d’appoint :</strong> comptez 5 à 8 stères par an.</li><li><strong>Maison de taille moyenne chauffée surtout au bois :</strong> entre 8 et 12 stères par an.</li><li><strong>Grande maison ou usage soutenu :</strong> 12 stères par an, voire davantage.</li></ul>'),
    ('Quelle essence pour quel appareil ?', '<p>L’essence se choisit selon votre équipement :</p><ul><li><strong>Poêle ou insert :</strong> le chêne, qui se consume lentement et longtemps.</li><li><strong>Cheminée ouverte :</strong> l’acacia, qui chauffe vite et fort en crépitant peu.</li><li><strong>Équipement polyvalent :</strong> un mélange d’essences, bon compromis entre prix et rendement.</li></ul>'),
    ('Comment bien ranger son bois ?', '<p>Quelques règles simples :</p><ul><li><strong>Où :</strong> dans un lieu sec, où l’air circule.</li><li><strong>Couverture :</strong> une bâche sur le dessus contre la pluie, mais des côtés dégagés pour laisser l’air passer.</li><li><strong>Au sec :</strong> jamais à même le sol, posez le bois sur des palettes.</li></ul>'),
    ('Quelle longueur de bûche choisir ?', '<p>Elle dépend de la taille du foyer de votre appareil :</p><ul><li><strong>50 cm et 33 cm :</strong> les longueurs courantes, qui conviennent à la majorité des poêles et inserts.</li><li><strong>25 cm :</strong> pour les petits foyers ou les usages particuliers.</li></ul>'),
    ('Combien de temps faut-il laisser sécher le bois ?', '<p>Comptez <strong>18 à 24 mois au minimum</strong> pour que l’humidité du bois descende sous les 20 % : c’est la condition d’une combustion efficace et économique. Le bois que nous livrons est déjà sec et prêt à brûler.</p>'),
    ('Pourquoi acheter son bois près de chez soi ?', '<p>Un fournisseur proche vous apporte :</p><ul><li><strong>De la réactivité :</strong> une livraison rapide et sûre dans votre secteur.</li><li><strong>Des économies :</strong> moins de transport à payer, des prix plus serrés.</li><li><strong>Un geste pour la planète :</strong> moins de kilomètres parcourus, moins de carbone émis.</li></ul>'),
]

PAGES['bois'] = {
    'sections': [
        {'type': 'hero', 'surtitre': 'Bois de chauffage',
         'titre': 'Bois de chauffage de premier choix : vente et livraison dans tout le Médoc',
         'intro': 'Un bois de chauffage de premier choix, pour chaque besoin et chaque appareil. Plusieurs essences, des longueurs à la carte et une livraison rapide à Lesparre-Médoc, Hourtin, Saint-Vivien-Médoc, Pauillac, Soulac et partout dans le Médoc : tout est fait pour que vous ayez chaud sans trop dépenser.',
         'image': 'bois-buches-empilees', 'alt': 'Bûches de bois de chauffage empilées'},
        {'type': 'points', 'items': ['Une qualité contrôlée', 'Livré sans attendre', 'À la mesure de votre appareil', 'Bon pour le budget et la planète', 'Le métier dans la famille']},
        {'type': 'essences', 'titre': 'Votre bois de chauffage à Vendays-Montalivet, Hourtin et partout dans le Médoc',
         'intro': 'Notre bois de chauffage est trié avec soin pour chauffer efficacement et brûler de façon régulière. Prenez l’essence qui correspond à votre usage :',
         'essences': [('Chêne', 'Un bois dense qui se consume lentement et chauffe longtemps.'),
                      ('Acacia', 'Pour une chaleur forte et soutenue.'),
                      ('Bois blanc', 'Il s’enflamme vite, parfait pour démarrer le feu et chauffer rapidement.')],
         'longueurs_intro': 'Autre avantage : vous choisissez aussi la longueur de vos bûches, pour qu’elles entrent sans peine dans votre appareil.',
         'longueurs': ['50 cm', '33 cm', '25 cm']},
        {'type': 'texte_image', 'id': 'pourquoi', 'titre': 'Ce qui distingue le bois de chauffage Jugla',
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
        {'type': 'encadre', 'titre': 'Nos autres combustibles',
         'paragraphes': ['Le bois de chauffage n’est pas notre seul produit. Jugla Combustibles propose aussi d’autres combustibles, pour le chauffage de la maison comme pour des usages plus particuliers, toujours avec la même exigence de qualité.',
                         '<strong>Dans notre offre :</strong> rognures et chutes de bois, vendues au m³ ; elles s’allument vite et coûtent peu.',
                         'Chaque produit existe en sacs pratiques de 25 kg, pour les particuliers comme pour les professionnels.']},
        {'type': 'faq', 'titre': 'Vos questions sur le bois de chauffage', 'items': FAQ_BOIS},
        {'type': 'cta'},
    ]
}

PAGES['fioul'] = {
    'sections': [
        {'type': 'hero', 'surtitre': 'Fioul domestique',
         'titre': 'Fioul domestique en Gironde : la chaleur chez vous, sans se ruiner',
         'intro': 'Pour un hiver au chaud sans souci, nous vous livrons un fioul domestique de qualité, disponible en version premium. Livraison rapide dès 250 litres à Lesparre-Médoc, Hourtin, Pauillac et partout en Gironde. Un chauffage efficace, maîtrisé côté budget et taillé pour les hivers du Médoc.',
         'image': 'chaleur-fioul', 'alt': 'Radiateur dans une pièce chauffée'},
        {'type': 'points', 'items': ['Un fioul de premier choix', 'Livré vite, à la date voulue', 'Simple et économique', 'Ordinaire ou premium']},
        {'type': 'texte_image', 'id': 'offre', 'titre': 'Un fioul premium pour tous les usages',
         'paragraphes': ['Chaque maison se chauffe à sa façon. Nous avons donc fait le choix d’un seul fioul domestique, sélectionné avec soin pour convenir à tous les usages.',
                         '<strong>Fioul premium :</strong> grâce à ses additifs performants, il fait mieux travailler votre chaudière, limite l’encrassement du circuit et ménage vos équipements dans la durée. De quoi consommer moins et espacer l’entretien.'],
         'citation': 'Choisir le fioul premium, c’est opter pour un chauffage sûr et bien dimensionné, avec la qualité et le service de Jugla Combustibles.',
         'image': 'camion-citerne', 'alt': 'Camion-citerne de livraison'},
        {'type': 'avantages', 'titre': 'Pourquoi se chauffer au fioul', 'items': [
            ('Une chaleur égale et agréable', 'Le fioul diffuse une chaleur stable, même quand le froid s’installe pour de bon.'),
            ('Une vraie tranquillité', 'Une cuve bien remplie, et vous voilà chauffé pour longtemps, sans penser au prochain plein.'),
            ('Un choix raisonnable', 'Pour une maison équipée d’une chaudière, le fioul domestique reste rentable, entre bon rendement et coût maîtrisé.')]},
        {'type': 'comparaison', 'titre': 'Bois ou fioul : comment choisir ?',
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
        {'type': 'cta'},
    ]
}

PAGES['gnr'] = {
    'sections': [
        {'type': 'hero', 'surtitre': 'Gazole non routier',
         'titre': 'Gazole non routier (GNR) dans le Médoc : le carburant des agriculteurs et des professionnels',
         'intro': 'Agriculture, industrie, travaux publics : dans le Médoc, le gazole non routier (GNR) fait tourner les machines. Tracteurs, moissonneuses-batteuses, engins de chantier et tous les véhicules qui ne roulent pas sur la route trouvent en lui un carburant solide, sur lequel on peut compter.',
         'image': 'gnr-tracteur-labour', 'alt': 'Tracteur labourant un champ'},
        {'type': 'points', 'items': ['Des moteurs à plein rendement', 'Des machines qui durent', 'Conforme aux normes environnementales']},
        {'type': 'article', 'titre': 'Un carburant pensé pour les engins hors route', 'paragraphes': [
            'Agriculteurs, industriels, entreprises du bâtiment : le gazole non routier (GNR) est le carburant de vos engins hors route, du tracteur à la moissonneuse-batteuse, de la pelleteuse à la grue. Il donne à vos machines la puissance qu’elles attendent et les aide à durer. Aux champs, sur le chantier ou à l’usine, il tient le rythme des journées les plus chargées.',
            'Sa composition particulière permet à vos moteurs de tourner rond et efficacement, même après de longues heures d’utilisation. Il limite l’encrassement et maintient la puissance de vos engins : un atout au quotidien pour en tirer le meilleur.',
            'Au-delà de ses qualités techniques, le GNR aide aussi vos machines à vivre plus longtemps. Les pièces mécaniques s’usent moins vite : l’entretien se fait plus rare et les pannes aussi. Pour un agriculteur ou une entreprise du bâtiment, c’est l’assurance de travailler sans temps mort.',
            'Enfin, avec sa faible teneur en soufre, le GNR respecte les normes environnementales européennes actuelles. Il rejette moins de polluants et répond aux attentes des entreprises, agricoles ou industrielles, qui veulent conjuguer efficacité et respect de l’environnement.',
            'Agriculteur, entrepreneur du bâtiment ou industriel : avec le GNR, vous disposez d’une énergie sûre et efficace, qui fait avancer vos chantiers et vos récoltes sans interruption.'],
         'galerie': [('gnr-pelleteuse', 'Pelleteuse sur un chantier'), ('gnr-champ', 'Tracteur au travail dans un champ'), ('gnr-tracteur-prairie', 'Tracteur dans une prairie')]},
        {'type': 'raisons', 'titre': 'Les bonnes raisons de passer au GNR', 'groupes': [
            ('Des moteurs qui donnent tout', ['Sa formule permet à vos moteurs de tourner sans à-coups et avec efficacité, même sous forte charge.', 'Sa combustion propre limite l’encrassement du moteur, qui garde sa puissance et sa nervosité.']),
            ('Des engins qui vieillissent mieux', ['Sa composition ménage les pièces mécaniques et allonge la vie de vos engins.', 'Moins d’entretien, moins de pannes : vos machines travaillent davantage.']),
            ('En règle avec l’environnement', ['Pauvre en soufre, le GNR respecte les normes européennes en vigueur et rejette moins de polluants.', 'Il convient tout particulièrement aux entreprises attentives à leur impact sur l’environnement et aux exigences réglementaires.'])]},
        {'type': 'encadre', 'titre': 'Un carburant qui vous laisse l’esprit tranquille',
         'paragraphes': ['Agriculteur, artisan du bâtiment ou industriel : le GNR est devenu le carburant de référence pour travailler sans interruption. Disponible, performant et conforme aux normes, il alimente vos engins en toute confiance.']},
        {'type': 'cta'},
    ]
}

FAQ_CONTACT = [
    ('Quelles essences de bois vendez-vous ?', '<p>Nous avons plusieurs essences, selon l’usage : du chêne, qui brûle lentement et longtemps, de l’acacia, qui chauffe vite et fort, et des mélanges d’essences au meilleur rapport qualité-prix. Les bûches sont coupées en 50, 33 ou 25 cm, pour s’adapter à chaque appareil.</p>'),
    ('Jusqu’où livrez-vous ?', '<p>Nous livrons dans un rayon de 40 km autour de Lesparre-Médoc : Hourtin, Vendays-Montalivet, Pauillac, Saint-Vivien-Médoc et bien d’autres communes. Nous allons aussi partout en Gironde, avec la même réactivité.</p>'),
    ('Comment conserver son bois de chauffage ?', '<p>Pour qu’il brûle bien, gardez votre bois au sec, dans un endroit aéré. Surélevez-le sur des palettes ou un support pour qu’il ne touche pas le sol, et protégez le dessus du tas avec une bâche en laissant les côtés libres pour que l’air circule.</p>'),
    ('Quelle quantité de fioul domestique commander ?', '<p>La livraison commence à 250 litres. Sur une année, tout dépend de la surface de la maison et de vos habitudes : une maison moyenne consomme en général entre 1 000 et 2 000 litres, selon son isolation et la longueur de l’hiver.</p>'),
    ('Qu’apporte le gazole non routier (GNR) ?', '<p>Le GNR est fait pour les machines agricoles, les engins de chantier et le matériel industriel. Sa composition ménage les moteurs, leur garde toute leur puissance et, grâce à sa faible teneur en soufre, respecte les normes environnementales.</p>'),
    ('Comment commander chez Jugla Combustibles ?', '<p>Trois possibilités : appelez-nous au <strong>06 37 44 78 03</strong>, écrivez à <strong>contact@jugla-combustibles.fr</strong> ou remplissez le formulaire de cette page. Nous vous conseillons et nous fixons ensemble la date de livraison, sans tarder.</p>'),
]

PAGES['contact'] = {
    'sections': [
        {'type': 'hero', 'surtitre': 'Contact',
         'titre': 'Une question, une commande ? Parlons de votre énergie en Gironde',
         'intro': 'Appelez-nous, écrivez-nous ou passez au dépôt de Lesparre-Médoc : nous vous répondons et nous fixons ensemble la date de livraison.',
         'image': 'bois-contact', 'alt': 'Bûches de bois de chauffage empilées'},
        {'type': 'contact'},
        {'type': 'faq', 'titre': 'Les réponses aux questions qu’on nous pose le plus souvent', 'items': FAQ_CONTACT},
    ]
}

for _cle in ('mentions', 'confidentialite', 'cgv'):
    PAGES[_cle] = {'sections': [{'type': 'legal'}]}
