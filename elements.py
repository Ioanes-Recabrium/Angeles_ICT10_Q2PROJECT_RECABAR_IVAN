from pyscript import document

# This dict(ionary) is sooo big
NON_METALS = {
    "H": {"name": "hydrogen", "number": 1, "mass": 1.008},
    "C": {"name": "carbon", "number": 6, "mass": 12.011},
    "N": {"name": "nitrogen", "number": 7, "mass": 14.007},
    "O": {"name": "oxygen", "number": 8, "mass": 15.999},
    "F": {"name": "fluorine", "number": 9, "mass": 18.998},
    "P": {"name": "phosphorus", "number": 15, "mass": 30.974},
    "S": {"name": "sulfur", "number": 16, "mass": 32.06},
    "Cl": {"name": "chlorine", "number": 17, "mass": 35.45},
    "Se": {"name": "selenium", "number": 34, "mass": 78.971},
    "Br": {"name": "bromine", "number": 35, "mass": 79.904},
    "I": {"name": "iodine", "number": 53, "mass": 126.90},
    "He": {"name": "helium", "number": 2, "mass": 4.0026},
    "Ne": {"name": "neon", "number": 10, "mass": 20.180},
    "Ar": {"name": "argon", "number": 18, "mass": 39.948},
    "Kr": {"name": "krypton", "number": 36, "mass": 83.798},
    "Xe": {"name": "xenon", "number": 54, "mass": 131.29},
    "Rn": {"name": "radon", "number": 86, "mass": 222},
}


def check_element(event):
    raw_symbol = document.getElementById("symbol-input").value.strip()
    output = document.getElementById("element-result")

    if not raw_symbol:
        output.innerHTML = (
            "<p><strong>please enter a non-metal element symbol first! "
            "that isnt funny!</strong></p>"
        )
        return

    symbol = raw_symbol.capitalize()

    if symbol in NON_METALS:
        info = NON_METALS[symbol]
        output.innerHTML = f"""
        <table>
            <caption>
                properties of your element, <strong>{info['name']}</strong>
            </caption>
            <thead>
                <tr>
                    <th>Property</th>
                    <th>Value</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <th>Symbol</th>
                    <td>{symbol}</td>
                </tr>
                <tr>
                    <th>Element</th>
                    <td>{info['name']}</td>
                </tr>
                <tr>
                    <th>Atomic Number</th>
                    <td>{info['number']}</td>
                </tr>
                <tr>
                    <th>Atomic Mass</th>
                    <td>{info['mass']}</td>
                </tr>
            </tbody>
        </table>
        """
    else:
        output.innerHTML = (
            f"<p><strong>sorry, '{raw_symbol}' does not exist in the "
            "non-metals list. youre just making up elements, "
            "what r u, einstein?</strong></p>"
        )

    document.getElementById("symbol-input").value = ""