from pyscript import document

all_members = [
    ("Ladis", "Washerum"),
    ("Allison", "Burgers"),
    ("Emplois", "Muswushhans"),
    ("Max", "Imumoccupanci-120"),
    ("Romaneseunt", "Domus"),
]


def render_table(ivan=""):
    rows_html = ""
    for first, last in all_members:
        rows_html += (
            "<tr>"
            f"<th>{first}</th>"
            f"<td>{last}</td>"
            "</tr>"
        )
    document.getElementById("members-tbody").innerHTML = rows_html
    document.getElementById("total-count").innerHTML = str(len(all_members))
    document.getElementById("ivan").innerHTML = (
        f"<p><strong>{ivan}</strong></p>" if ivan else ""
    )


render_table()


def add_member(event):
    fname = document.getElementById("first-name").value.strip()
    lname = document.getElementById("last-name").value.strip()
    if not fname or not lname:
        render_table(
            "please enter both a first name and a last name. or else."
        )
        return
    new_pair = (fname, lname)
    if new_pair not in all_members:
        all_members.append(new_pair)
        msg = f"added {fname} {lname} to the table! yes yes yes"
    else:
        msg = f"{fname} {lname} is already in the table! do it again."
    document.getElementById("first-name").value = ""
    document.getElementById("last-name").value = ""
    render_table(msg)
