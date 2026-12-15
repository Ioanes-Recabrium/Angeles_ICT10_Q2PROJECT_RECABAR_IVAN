from pyscript import document

club_members = [
    "Ladis Washerum",
    "Allison Burgers",
    "Emplois Muswushhans",
    "Max Imumoccupanci-120",
    "Romaneseunt Domus",
]


def check_candidate(e):
    first = document.getElementById("first-name").value.strip()
    last = document.getElementById("last-name").value.strip()
    message_element = document.getElementById("result")

    if not first or not last:
        message_element.innerHTML = "enter your first name or last name bro"
        return

    full_name = f"{first} {last}"
    normalized_members = [member.lower() for member in club_members]
    is_member = full_name.lower() in normalized_members

    msg_false = f"get the hell out {full_name}, your name is not in da club"
    msg_true = f"congrats {full_name}! welcome"
    messages = [msg_false, msg_true]

    message_element.innerHTML = messages[int(is_member)]
    document.getElementById("first-name").value = ""
    document.getElementById("last-name").value = ""