"""Jeux de test de l'agent Données (valeurs attendues écrites AVANT de lancer).

- jeu_reglage    : a servi à régler les règles (30 messages)
- jeu_regression : ex-réserve 2, a révélé 4 défauts, sert à vérifier les corrections
- jeu_reserve    : réserve 3, messages neufs, à lancer UNE SEULE FOIS
Une fois qu'une réserve a servi à corriger le code, elle devient un jeu de réglage."""

jeu_reglage = [
    ("dispo 8 pgnes bazin 15k piece, couleur noir",
     {"quantite": 8, "type_tissu": "bazin", "couleurs": ["noir"],
      "prix_fcfa": 15000}),
    ("Bonjour j'ai du wax 6 yards a 12.000 fcfa",
     {"longueur_yards": 6, "type_tissu": "wax", "prix_fcfa": 12000}),
    ("bogolan 5 pieces 25000 chaque, couleur marron",
     {"quantite": 5, "type_tissu": "bogolan", "couleurs": ["marron"],
      "prix_fcfa": 25000}),
    ("vend 20 pagnes coton, 2 mille 500 la piece",
     {"quantite": 20, "matiere": "coton", "prix_fcfa": 2500}),
    ("Bonsoir, vous etes ouverts demain ?",
     {}),
    ("wax 12 pieces rouge et vert, polyester, 9000",
     {"quantite": 12, "type_tissu": "wax", "couleurs": ["rouge", "vert"],
      "matiere": "polyester", "prix_fcfa": 9000}),
    ("vend 15 pagnes wax 6 yards 8000 fcfa, livraison gratuite",
     {"quantite": 15, "longueur_yards": 6, "type_tissu": "wax",
      "prix_fcfa": 8000}),
    ("tissu lin 4 metres 6000 frs",
     {"longueur_metres": 4, "matiere": "lin", "prix_fcfa": 6000}),
    ("J'ai 50 pieces de bazin riche blanc, prix a negocier",
     {"quantite": 50, "type_tissu": "bazin riche", "couleurs": ["blanc"]}),
    ("wax super qualite 3 pagnes de 6 yards 10000",
     {"quantite": 3, "longueur_yards": 6, "type_tissu": "wax",
      "prix_fcfa": 10000}),
    ("bonjour, 40 pagnes wax hollandais en stock, orange et rose, "
     "5 mille chacun",
     {"quantite": 40, "type_tissu": "wax hollandais",
      "couleurs": ["orange", "rose"], "prix_fcfa": 5000}),
    ("tissu coton gris 100 metres",
     {"matiere": "coton", "couleurs": ["gris"], "longueur_metres": 100}),
    ("ok merci a bientot",
     {}),
    ("bazin 6 pieces noir 18k",
     {"quantite": 6, "type_tissu": "bazin", "couleurs": ["noir"],
      "prix_fcfa": 18000}),
    ("vend wax 24 pieces 6 yards, pas cher",
     {"quantite": 24, "longueur_yards": 6, "type_tissu": "wax"}),
]

# Les 15 messages de la 1re réserve : ils ont servi, ils passent en réglage.
jeu_reglage = jeu_reglage + [
    ("Bonjour, je souhaite mettre en vente 12 sacs de riz à 5000 FCFA l'unité.",
     {"quantite": 12, "prix_fcfa": 5000}),
    ("Je suis vendeur de chaussures. Je dispose de 50 paires que je propose à 8000 FCFA.",
     {"quantite": 50, "prix_fcfa": 8000}),
    ("Bonjour, j'aimerais inscrire mes produits sur votre plateforme. J'ai 30 téléphones disponibles.",
     {"quantite": 30}),
    ("Je propose 100 bouteilles d'huile à 1500 francs CFA pièce.",
     {"quantite": 100, "prix_fcfa": 1500}),
    ("Nous avons actuellement 25 cartons de savon à vendre pour 12000 FCFA le carton.",
     {"quantite": 25, "prix_fcfa": 12000}),
    ("Je souhaite devenir vendeur sur votre site. Quelles sont les conditions d'inscription ?",
     {}),
    ("Bonjour, j'ai 40 ordinateurs portables à proposer au prix de 250000 FCFA chacun.",
     {"quantite": 40, "prix_fcfa": 250000}),
    ("Je dispose d'un stock de 75 pagnes, mais je dois encore fixer les prix.",
     {"quantite": 75}),
    ("Nous sommes une entreprise spécialisée dans la vente de produits alimentaires et souhaitons collaborer avec vous.",
     {}),
    ("Je peux vous fournir 200 kg de cacao à 1800 FCFA le kilo.",
     {"quantite": 200, "unite": "kg", "prix_fcfa": 1800}),
    ("Bonjour, je voudrais référencer 15 téléviseurs sur votre plateforme à 175000 F CFA l'unité.",
     {"quantite": 15, "prix_fcfa": 175000}),
    ("J'ai quelques articles disponibles dans ma boutique. Comment faire pour les publier sur votre site ?",
     {}),
    ("Nous avons 60 sacs de ciment disponibles à 4500f le sac.",
     {"quantite": 60, "prix_fcfa": 4500}),
    ("Je suis fournisseur de matériel informatique. Je peux mettre à disposition 10 imprimantes.",
     {"quantite": 10}),
    ("Bonjour, je souhaite vendre mes produits chez vous. J'ai un stock important et je voudrais connaître vos commissions.",
     {}),
]

jeu_regression = [
    ("Bonjour, je vends 30 pagnes wax bleu et jaune, 6 yards chacun, "
     "7500 FCFA la pièce.",
     {"quantite": 30, "longueur_yards": 6, "type_tissu": "wax",
      "couleurs": ["bleu", "jaune"], "prix_fcfa": 7500}),

    ("Dispo bazin riche blanc, 10 mètres, 15 000 francs",
     {"longueur_metres": 10, "type_tissu": "bazin riche",
      "couleurs": ["blanc"], "prix_fcfa": 15000}),

    ("J'ai 2000 bouteilles d'eau minérale à 250 FCFA l'unité.",
     {"quantite": 2000, "prix_fcfa": 250}),

    ("Je vends du riz, 500 kg à 600 FCFA le kilo.",
     {"quantite": 500, "unite": "kg", "prix_fcfa": 600}),

    ("Bonjour, comment ça marche pour vendre sur la plateforme ?",
     {}),

    ("Nous proposons 8 machines à coudre à 120000f pièce.",
     {"quantite": 8, "prix_fcfa": 120000}),

    ("Tissu bogolan marron et noir, 12 pièces, prix à discuter.",
     {"quantite": 12, "type_tissu": "bogolan",
      "couleurs": ["marron", "noir"]}),

    ("vend 4 pagnes soie rose, 4 mille 500 la piece",
     {"quantite": 4, "matiere": "soie", "couleurs": ["rose"],
      "prix_fcfa": 4500}),

    ("Je cède 100 litres d'huile de palme à 1200 FCFA le litre.",
     {"quantite": 100, "unite": "litres", "prix_fcfa": 1200}),

    ("Wax hollandais, 20 pièces, vert et orange, coton, 9 000 FCFA.",
     {"quantite": 20, "type_tissu": "wax hollandais",
      "couleurs": ["orange", "vert"], "matiere": "coton",
      "prix_fcfa": 9000}),

    ("Je vends 1 canapé noir à 300000 FCFA.",
     {"quantite": 1, "couleurs": ["noir"], "prix_fcfa": 300000}),

    ("Bonjour, j'ai du tissu coton blanc, 50 mètres, 2 500 FCFA le mètre.",
     {"longueur_metres": 50, "matiere": "coton", "couleurs": ["blanc"],
      "prix_fcfa": 2500}),
]

jeu_reserve = [
    ("Salut, je vends 25 pagnes bogolan noir et marron à 18000 FCFA la pièce.",
     {"quantite": 25, "type_tissu": "bogolan",
      "couleurs": ["marron", "noir"], "prix_fcfa": 18000}),

    ("Bazin riche rose, 8 pièces de 5 yards, 22k pièce",
     {"quantite": 8, "longueur_yards": 5, "type_tissu": "bazin riche",
      "couleurs": ["rose"], "prix_fcfa": 22000}),

    ("Je dispose de 300 kg de maïs à 350 FCFA le kilo.",
     {"quantite": 300, "unite": "kg", "prix_fcfa": 350}),

    ("J'ai 12 climatiseurs neufs, 185 000 FCFA chacun.",
     {"quantite": 12, "prix_fcfa": 185000}),

    ("Bonsoir, vous livrez à Abidjan ?",
     {}),

    ("Tissu laine gris, 20 mètres, 3 mille le mètre.",
     {"longueur_metres": 20, "matiere": "laine", "couleurs": ["gris"],
      "prix_fcfa": 3000}),

    ("Je vends 5 vélos à 45000f.",
     {"quantite": 5, "prix_fcfa": 45000}),

    ("Wax 6 yards, 3 pagnes, vert, polyester",
     {"quantite": 3, "longueur_yards": 6, "type_tissu": "wax",
      "couleurs": ["vert"], "matiere": "polyester"}),

    ("Nous avons 1500 sacs de ciment à 4000 FCFA le sac.",
     {"quantite": 1500, "prix_fcfa": 4000}),

    ("Je vends 2 canapés en velours bleu à 150000 FCFA l'unité.",
     {"quantite": 2, "couleurs": ["bleu"], "prix_fcfa": 150000}),

    ("50 litres de lait frais, prix 900 par litre",
     {"quantite": 50, "unite": "litres", "prix_fcfa": 900}),

    ("Bonjour, pagnes wax hollandais jaune et rouge, 40 pièces, 6 yards, "
     "coton, 6500 francs",
     {"quantite": 40, "longueur_yards": 6, "type_tissu": "wax hollandais",
      "couleurs": ["jaune", "rouge"], "matiere": "coton",
      "prix_fcfa": 6500}),
]
