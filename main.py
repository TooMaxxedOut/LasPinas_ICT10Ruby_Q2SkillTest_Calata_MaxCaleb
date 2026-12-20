from pyscript import display, document

starters = {
    "Venusaur": {"typing": "Grass/Poison", "number": 3, "mega": "Venusaurite"},
    "Charizard": {"typing": "Fire/Flying", "number": 6, "mega": "Charizardite X and Charizardite Y"},
    "Blastoise": {"typing": "Water", "number": 9, "mega": "Blastoisinite"},
    "Meganium": {"typing": "Grass", "number": 154, "mega": "Meganiumite"},
    "Typhlosion": {"typing": "Fire", "number": 157, "mega": "No known Mega Stone."},
    "Feraligatr": {"typing": "Water", "number": 160, "mega": "Feraligite"},
    "Sceptile": {"typing": "Grass", "number": 254, "mega": "Sceptilite"},
    "Blaziken": {"typing": "Fire/Fighting", "number": 257, "mega": "Blazikenite"},
    "Swampert": {"typing": "Water/Ground", "number": 260, "mega": "Swampertite"},
    "Torterra": {"typing": "Grass/Ground", "number": 389, "mega": "No known Mega Stone."},
    "Infernape": {"typing": "Fire/Fighting", "number": 392, "mega": "No known Mega Stone."},
    "Empoleon": {"typing": "Water/Steel", "number": 395, "mega": "No known Mega Stone."},
    "Serperior": {"typing": "Grass", "number": 497, "mega": "No known Mega Stone."},
    "Emboar": {"typing": "Fire/Fighting", "number": 500, "mega": "Emboarite"},
    "Samurott": {"typing": "Water", "number": 503, "mega": "No known Mega Stone."},
    "Chesnaught": {"typing": "Grass/Fighting", "number": 652, "mega": "Chesnaughtite"},
    "Delphox": {"typing": "Fire/Psychic", "number": 655, "mega": "Delphoxite"},
    "Greninja": {"typing": "Water/Dark", "number": 658, "mega": "Grenijite"},
    "Decidueye": {"typing": "Grass/Ghost", "number": 724, "mega": "No known Mega Stone."},
    "Incineroar": {"typing": "Fire/Dark", "number": 727, "mega": "No known Mega Stone."},
    "Primarina": {"typing": "Water/Fairy", "number": 730, "mega": "No known Mega Stone."},
    "Rillaboom": {"typing": "Grass", "number": 812, "mega": "No known Mega Stone."},
    "Cinderace": {"typing": "Fire", "number": 815, "mega": "No known Mega Stone."},
    "Inteleon": {"typing": "Water", "number": 818, "mega": "No known Mega Stone."},
    "Meowscarada": {"typing": "Grass/Dark", "number": 908, "mega": "No known Mega Stone."},
    "Skeledirge": {"typing": "Fire/Ghost", "number": 911, "mega": "No known Mega Stone."},
    "Quaquaval": {"typing": "Water/Fighting", "number": 914, "mega": "No known Mega Stone."}
}


def check_element(e):
    document.getElementById("result").innerHTML = ""

    element = document.getElementById("element").value.strip().title()

    # Using .get()
    details = starters.get(element)

    if details is not None:

        document.getElementById("result").innerHTML = f"""
            <h3>Fully Evolved Starter Found! Starting Analysis...</h3>
            <b>Pokemon:</b> {element}<br>
            <b>Typing:</b> {details["typing"]}<br>
            <b>National Dex Number:</b> {details["number"]}<br>
            <b>Mega Stone:</b> {details["mega"]}
        """

    else:
        document.getElementById("result").innerHTML = """
            <b>Element not found!</b><br>
            Please enter a valid nonmetal element.
        """