# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Costantino Vita ("Drakan")
"""Interface translation: message lookup and the Italian dictionary (the base language is English)."""

import bpy


def tr(msg):
    """Translates msg (English msgid) into the interface language."""
    return bpy.app.translations.pgettext_iface(msg)


def tr_rpt(msg):
    """Like tr, for report messages (status bar / Info)."""
    f = getattr(bpy.app.translations, "pgettext_rpt", bpy.app.translations.pgettext_iface)
    return f(msg)


# ---- traduzioni ------------------------------------------------------------------------
# Il testo di base e' inglese; l'italiano e' qui sotto. Altre lingue: aggiungere un dizionario
# analogo a _IT e inserirlo in translations_dict() con il codice della lingua (es. "fr_FR").
_IT = {
    "Clip and thickness": "Ritaglio e spessore",
    "Sphere clip": "Ritaglio sferico",
    "Clip with a sphere": "Ritaglia con una sfera",
    "Cut the parts of the surface outside a sphere (useful for surfaces that extend to infinity)":
        "Taglia le parti di superficie fuori da una sfera (utile per le superfici che si estendono all'infinito)",
    "Clip radius": "Raggio ritaglio",
    "Radius of the clipping sphere, as a fraction of the half-size of the surface":
        "Raggio della sfera di ritaglio, come frazione della semidimensione della superficie",
    "Thickness": "Spessore",
    "Turns the surface into a shell with this thickness (a Solidify modifier, as a fraction of the object size); 0 = off":
        "Trasforma la superficie in un guscio con questo spessore (modificatore Solidify, in frazione della dimensione dell'oggetto); 0 = disattivato",
    "Sphere clip removed the whole surface; raise Clip radius":
        "Il ritaglio sferico ha eliminato tutta la superficie: aumentare il raggio di ritaglio",
    "Minimal surface to generate":
        "Superficie minima da generare",
    "Radius of the domain disk in the parameter plane (larger = a bigger portion of the surface)":
        "Raggio del disco di definizione nel piano del parametro (più grande = porzione di superficie più ampia)",
    "Half-range of the parameter ln r: how far the surface extends (catenoid, Henneberg)":
        "Semiampiezza del parametro ln r: quanto si estende la superficie (catenoide, Henneberg)",
    "Width of the Catalan strip along u, in multiples of π":
        "Larghezza della striscia di Catalan lungo u, in multipli di π",
    "Half-height of the Catalan strip along v":
        "Semialtezza della striscia di Catalan lungo v",
    "Number of mesh rows (radial, or along the first parameter)":
        "Numero di righe della mesh (in direzione radiale, o lungo il primo parametro)",
    "Number of mesh columns around the surface":
        "Numero di colonne della mesh attorno alla superficie",
    "Overall size of the generated surface, in Blender units":
        "Dimensione complessiva della superficie generata, in unità di Blender",
    "How the surface is colored":
        "Come viene colorata la superficie",
    "Color of side A, the side the normal points to":
        "Colore del lato A, quello verso cui punta la normale",
    "Color of side B, the opposite side":
        "Colore del lato B, quello opposto",
    "Regenerate the surface as soon as a parameter changes":
        "Rigenera la superficie appena si cambia un parametro",
    "Fraction of the fundamental domain covered by the patch (closer to 1 = larger piece)":
        "Frazione del dominio fondamentale coperta dal pezzo (più vicino a 1 = pezzo più grande)",
    "Messages and warnings from the last generation":
        "Messaggi e avvisi dell'ultima generazione",
    "Starting angle θ of the morph":
        "Angolo θ iniziale del morph",
    "Final angle θ of the morph":
        "Angolo θ finale del morph",
    "Number of shape keys (angles sampled between start and end)":
        "Numero di shape key (angoli campionati tra inizio e fine)",
    "Length of the animation on the timeline, in frames":
        "Durata dell'animazione sulla timeline, in fotogrammi",
    "Generates the selected surface as a new mesh object":
        "Genera la superficie selezionata come nuovo oggetto mesh",
    "Color from the Z coordinate":
        "Colore dalla coordinata Z",
    "No color mapping":
        "Nessuna mappatura di colore",
    "Scherk (patch)":
        "Scherk (pezzo)",
    "Enneper (k lobes)":
        "Enneper (k lobi)",
    "Enneper surface with k-fold lobe symmetry":
        "Superficie di Enneper con simmetria a k lobi",
    "Bour surface of order k (f = z^(k-1), g = z); k = 1 gives Enneper":
        "Superficie di Bour di ordine k (f = z^(k-1), g = z); k = 1 è Enneper",
    "Richmond surface (f = 1/z^2, g = z^k): one planar end":
        "Superficie di Richmond (f = 1/z^2, g = z^k): un'estremità planare",
    "Henneberg surface, non-orientable":
        "Superficie di Henneberg, non orientabile",
    "Catenoid - Helicoid":
        "Catenoide - Elicoide",
    "Catenoid (0°) deforming into the helicoid (90°)":
        "Catenoide (0°) che si deforma nell'elicoide (90°)",
    "Catalan surface, contains cycloids":
        "Superficie di Catalan, contiene cicloidi",
    "Surface with k catenoidal ends":
        "Superficie con k estremità catenoidali",
    "Doubly periodic Scherk surface (0°) and singly periodic one (90°)":
        "Scherk doppiamente periodica (0°) e singolarmente periodica (90°)",
    "Saddle Tower (Karcher)":
        "Torre a sella (Karcher)",
    "Karcher tower with 2k ends (0°) and its conjugate, a Jenkins-Serrin graph (90°)":
        "Torre di Karcher con 2k estremità (0°) e suo coniugato, grafico di Jenkins-Serrin (90°)",
    "Schwarz H (patch)":
        "Schwarz H (pezzo)",
    "Fundamental piece of Schwarz's H family":
        "Pezzo fondamentale della famiglia H di Schwarz",
    "Riemann's periodic surface: stacked planes joined by necks, parameter tau":
        "Superficie periodica di Riemann: piani impilati collegati da colli, parametro tau",
    "Costa surface: a torus with one planar end and two catenoidal ends":
        "Superficie di Costa: toro con un'estremità piana e due catenoidali",
    "Enneper with one handle: a torus with a single Enneper-type end":
        "Enneper con un manico: toro con una sola estremità di tipo Enneper",
    "Free Weierstrass":
        "Weierstrass libero",
    "Enter f(z) and g(z): surface X = Re( int f (1-g^2)/2, i f (1+g^2)/2, f g dz )":
        "Inserire f(z) e g(z): superficie X = Re( int f (1-g^2)/2, i f (1+g^2)/2, f g dz )",
    "Enneper - classic":
        "Enneper - classica",
    "Enneper - 2 lobes":
        "Enneper - 2 lobi",
    "Enneper - 3 lobes":
        "Enneper - 3 lobi",
    "Bour - order 2":
        "Bour - ordine 2",
    "Bour - order 3":
        "Bour - ordine 3",
    "Richmond - order 3":
        "Richmond - ordine 3",
    "Catenoid":
        "Catenoide",
    "Catenoid -> helicoid (45°)":
        "Catenoide -> elicoide (45°)",
    "Helicoid (2 turns)":
        "Elicoide (2 giri)",
    "Catalan - long":
        "Catalan - lungo",
    "Scherk - patch":
        "Scherk - pezzo",
    "Scherk - 3x3 checkerboard":
        "Scherk - scacchiera 3x3",
    "Scherk - tower (90°)":
        "Scherk - torre (90°)",
    "Saddle Tower - 4 wings":
        "Torre a sella - 4 ali",
    "Saddle Tower - 6 wings, 2 copies":
        "Torre a sella - 6 ali, 2 copie",
    "Saddle Tower - graph (90°)":
        "Torre a sella - grafico (90°)",
    "Riemann - tau 1 (self-conjugate)":
        "Riemann - tau 1 (autoconiugata)",
    "Costa - small holes":
        "Costa - fori piccoli",
    "Free - g = sin(z)":
        "Libero - g = sin(z)",
    "Free - g = exp(z)":
        "Libero - g = exp(z)",
    "Free - f = z, g = z^2":
        "Libero - f = z, g = z^2",
    "Enneper, 3 lobes":
        "Enneper a 3 lobi",
    "Enneper with g = sin(z)":
        "Enneper con g = sin(z)",
    "Exponential":
        "Esponenziale",
    "Rainbow (default)":
        "Arcobaleno (predefinita)",
    "Blue, cyan, yellow, red: the original scale":
        "Blu, ciano, giallo, rosso: la scala originale",
    "Logo (teal - orange)":
        "Logo (verde acqua - arancio)",
    "The logo colors: teal, cream, orange":
        "I colori dei loghi: verde acqua, crema, arancio",
    "Perceptually uniform, readable in grayscale too":
        "Percettivamente uniforme, leggibile anche in scala di grigi",
    "From black to purple, pink and cream":
        "Dal nero al viola, al rosa, al crema",
    "Blue - red":
        "Blu - rosso",
    "Diverging: blue, light gray, red":
        "Divergente: blu, grigio chiaro, rosso",
    "Ocean":
        "Oceano",
    "From deep blue to sea-foam white":
        "Dal blu profondo al bianco spuma",
    "Earth":
        "Terra",
    "From dark brown to light sand":
        "Dal bruno scuro alla sabbia chiara",
    "Grays":
        "Grigi",
    "Grayscale, useful as a base for materials":
        "Scala di grigi, utile come base per i materiali",
    "Surface":
        "Superficie",
    "Angle θ (°)":
        "Angolo θ (°)",
    "Associate family angle: 0 = base surface, 90 = conjugate":
        "Angolo della famiglia associata: 0 = superficie base, 90 = coniugata",
    "Number of lobes / ends":
        "Numero di lobi / estremità",
    "Domain radius":
        "Raggio dominio",
    "Half-height (ln r)":
        "Semialtezza (ln r)",
    "Turns":
        "Giri",
    "Turns of the helicoid":
        "Giri dell'elicoide",
    "Width u (×π)":
        "Larghezza u (×π)",
    "Half-height v":
        "Semialtezza v",
    "Radial resolution":
        "Risoluzione radiale",
    "Angular resolution":
        "Risoluzione angolare",
    "Size":
        "Dimensione",
    "Color":
        "Colore",
    "Gaussian curvature":
        "Curvatura gaussiana",
    "Color from |K| (log scale, invariant along the family)":
        "Colore dal modulo di K (scala log, invariante lungo la famiglia)",
    "Height (Z)":
        "Altezza (Z)",
    "Two sides (A/B)":
        "Due lati (A/B)",
    "One color for each side of the surface: A on the normal side, B on the opposite side":
        "Un colore per ciascun lato della superficie: A sul lato della normale, B sull'opposto",
    "None":
        "Nessuno",
    "Side A":
        "Lato A",
    "Side B":
        "Lato B",
    "Color scale used for curvature or height":
        "Scala di colori usata per la curvatura o l'altezza",
    "Invert":
        "Inverti",
    "Reverses the color scale":
        "Inverte la scala di colori",
    "Update in real time":
        "Aggiorna in tempo reale",
    "End spread":
        "Apertura estremità",
    "1 = equally spaced ends (regular Karcher tower); smaller values bring the ends together in pairs":
        "1 = estremità equidistanti (torre di Karcher regolare); valori minori avvicinano le estremità a coppie",
    "Disk radius":
        "Raggio disco",
    "Closer to 1 = longer wings and a more accurate edge":
        "Più vicino a 1 = ali più lunghe e bordo più preciso",
    "Reflected copies":
        "Copie per riflessione",
    "Bands added above and below (only at θ = 0°)":
        "Fasce aggiunte sopra e sotto (solo a θ = 0°)",
    "Parameter a":
        "Parametro a",
    "Schwarz H family (0 < a < 1; as a→1 it tends to the tower with k=3)":
        "Famiglia H di Schwarz (0 < a < 1; a→1 tende alla torre con k=3)",
    "Patch extent":
        "Estensione patch",
    "τ (lattice)":
        "τ (reticolo)",
    "Period ratio of the Riemann torus: changes the spacing and shape of the necks":
        "Rapporto dei periodi del toro di Riemann: cambia la distanza e la forma dei colli",
    "Holomorphic function f (variable z; allowed: + - * / ^ ( ), pi, e, i, sin, cos, exp, log, sqrt ...)":
        "Funzione olomorfa f (variabile z; ammessi + - * / ^ ( ), pi, e, i, sin, cos, exp, log, sqrt ...)",
    "Gauss map g (holomorphic or meromorphic)":
        "Mappa di Gauss g (olomorfa o meromorfa)",
    "Status":
        "Stato",
    "Repeats (tiling)":
        "Ripetizioni (tiling)",
    "Copies of the Scherk piece around the central one (only at θ = 0°)":
        "Copie del pezzo di Scherk attorno a quello centrale (solo a θ = 0°)",
    "Repeated periods":
        "Periodi ripetuti",
    "Periods added on each side along the translation (Riemann)":
        "Periodi aggiunti da ciascun lato lungo la traslazione (Riemann)",
    "End cut":
        "Taglio dell'estremità",
    "Radius of the hole around the ends (Costa, Costa-Hoffman-Meeks, Chen-Gackstatter)":
        "Raggio del foro attorno alle estremità (Costa, Costa-Hoffman-Meeks, Chen-Gackstatter)",
    "Costa-Hoffman-Meeks (genus k)":
        "Costa-Hoffman-Meeks (genere k)",
    "Costa surface generalised to genus k: one planar end and two catenoidal ends, k handles":
        "Superficie di Costa generalizzata al genere k: un'estremità piana e due catenoidali, k manici",
    "Costa-Hoffman-Meeks - genus 2":
        "Costa-Hoffman-Meeks - genere 2",
    "Costa-Hoffman-Meeks - genus 3":
        "Costa-Hoffman-Meeks - genere 3",
    "Costa-Hoffman-Meeks - genus 5":
        "Costa-Hoffman-Meeks - genere 5",
    "Genus":
        "Genere",
    "Genus k of the Costa-Hoffman-Meeks surface (number of handles); 1 is the Costa surface":
        "Genere k della superficie di Costa-Hoffman-Meeks (numero di manici); 1 è la superficie di Costa",
    "From (°)":
        "Da (°)",
    "To (°)":
        "A (°)",
    "Steps":
        "Passi",
    "Frames":
        "Fotogrammi",
    "Generate":
        "Genera",
    "Create morph animation":
        "Crea animazione morph",
    "Creates shape keys along the associate family and animates them on the timeline":
        "Crea shape key lungo la famiglia associata e le anima sulla timeline",
    "Export parameters":
        "Esporta parametri",
    "Saves the current parameters to a JSON file":
        "Salva i parametri correnti in un file JSON",
    "Import parameters":
        "Importa parametri",
    "Loads the parameters from a JSON file and generates the surface":
        "Carica i parametri da un file JSON e genera la superficie",
    "Preset gallery":
        "Galleria preset",
    "Sets the parameters of a known surface and generates it":
        "Imposta i parametri di una superficie nota e la genera",
    "Examples":
        "Esempi",
    "Sets f(z) and g(z) from an example":
        "Imposta f(z) e g(z) con un esempio",
    "Domain":
        "Dominio",
    "Associate family":
        "Famiglia associata",
    "Mesh and color":
        "Mesh e colore",
    "Morph animation":
        "Animazione morph",
    "Parameters (JSON file)":
        "Parametri (file JSON)",
    "Export":
        "Esporta",
    "Import":
        "Importa",
    "A: normal side; B: opposite side":
        "A: lato della normale; B: lato opposto",
    "Henneberg is non-orientable: A and B":
        "Henneberg è non orientabile: A e B si",
    "swap along the edge of the drawing.":
        "scambiano lungo il bordo del disegno.",
    "warning: f or g cannot be evaluated over the whole disk":
        "attenzione: f o g non valutabili in tutto il disco",
    "warning: f or g not finite at some points of the disk (pole or branch): reducing the radius makes the surface more reliable":
        "attenzione: f o g non finite in alcuni punti del disco (polo o ramo): riducendo il raggio la superficie è più affidabile",
    "warning: possible pole of g or f in the disk: the mesh may be distorted, try reducing the radius":
        "attenzione: possibile polo di g o di f nel disco: la mesh può risultare deformata, provare a ridurre il raggio",
    "empty expression":
        "espressione vuota",
    "invalid syntax: %s":
        "sintassi non valida: %s",
    "element not allowed in: %s":
        "elemento non ammesso in: %s",
    "unknown name '%s' (use z, pi, e, i, sin, cos, ...)":
        "nome sconosciuto '%s' (usare z, pi, e, i, sin, cos, ...)",
    "constant not allowed in: %s":
        "costante non ammessa in: %s",
    "call not allowed in: %s":
        "chiamata non ammessa in: %s",
    "calculation error: %s":
        "errore nel calcolo: %s",
    "f or g not finite in the disk |z| < %.3g (singularity or invalid branch)":
        "f o g non finite nel disco |z| < %.3g (singolarità o ramo non valido)",
    "No surface to animate: press Generate first.":
        "Nessuna superficie da animare: premere prima Genera.",
    "Morph created: %d steps over %d frames":
        "Morph creato: %d passi su %d fotogrammi",
    "unrecognized file (different format)":
        "file non riconosciuto (formato diverso)",
    "the file belongs to another add-on (%s)":
        "il file appartiene a un altro plug-in (%s)",
    "file has no parameters":
        "file privo dei parametri",
    "%s: invalid value (%r)":
        "%s: valore non valido (%r)",
    "Write failed: %s":
        "Scrittura non riuscita: %s",
    "Parameters saved: %s":
        "Parametri salvati: %s",
    "Import failed: %s":
        "Importazione non riuscita: %s",
    "Imported %d parameters":
        "Importati %d parametri",
}


def translations_dict():
    d = {}
    for en, it in _IT.items():
        d[("*", en)] = it
        d[("Operator", en)] = it
    return {"it_IT": d}
