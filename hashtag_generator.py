import argparse
import unicodedata

KEYWORDS = {
    "arquitectura": ["Arquitectura", "DisenoArquitectonico"],
    "diseño": ["Diseno", "DisenoDigital", "DisenoParametrico"],
    "corte": ["Corte", "CorteCNC"],
    "laser": ["CorteLaser", "LaserCNC"],
    "cnc": ["CNC", "FabricacionCNC"],
    "mobiliario": ["Mobiliario", "DisenoMobiliario"],
    "madera": ["Madera"],
    "triplay": ["Triplay"],
    "fabricacion": ["Fabricacion", "FabricacionDigital"],
    "digital": ["FabricacionDigital", "DisenoDigital"],
    "impresion": ["Impresion3D", "3DPrinting"],
    "parametrico": ["DisenoParametrico", "ParametricDesign"],
}

GENERAL_TAGS = ["Arquitectura", "DisenoDigital", "FabricacionDigital"]

def normalize(text: str) -> str:
    """Return lowercase text without accents."""
    return "".join(
        c
        for c in unicodedata.normalize("NFD", text.lower())
        if unicodedata.category(c) != "Mn"
    )

def generate_hashtags(description: str) -> list[str]:
    """Generate a sorted list of hashtags based on the description."""
    normalized = normalize(description)
    hashtags: set[str] = set()
    for keyword, tags in KEYWORDS.items():
        if keyword in normalized:
            for tag in tags:
                hashtags.add(f"#{tag}")
    for tag in GENERAL_TAGS:
        hashtags.add(f"#{tag}")
    return sorted(hashtags)

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Genera hashtags relacionados con arquitectura y fabricación"
    )
    parser.add_argument(
        "descripcion",
        nargs="*",
        help="Descripción de la que se obtendrán hashtags",
    )
    args = parser.parse_args()
    description = " ".join(args.descripcion) if args.descripcion else input("Descripción: ")
    hashtags = generate_hashtags(description)
    print(" ".join(hashtags))

if __name__ == "__main__":
    main()
