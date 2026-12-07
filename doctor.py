"""Comprueba la disponibilidad de un respaldo mediante metadatos locales."""

import argparse
import json
from pathlib import Path
import stat


def check_backup(root: Path, expected: Path | None) -> str:
    try:
        root = root.resolve(strict=True)
        if not stat.S_ISDIR(root.stat().st_mode):
            return "La ruta del respaldo no es una carpeta."
    except FileNotFoundError:
        return "Respaldo no disponible. Comprueba la ruta o conecta el disco."
    except (OSError, RuntimeError):
        return "No se pudo comprobar la carpeta del respaldo."

    if expected is not None:
        try:
            target = (root / expected).resolve()
            if not target.is_relative_to(root):
                return "La ruta del archivo sale de la carpeta del respaldo."
            if not stat.S_ISREG(target.stat().st_mode):
                return "La ruta esperada no corresponde a un archivo regular."
        except FileNotFoundError:
            return "No se encontró el archivo esperado en el respaldo."
        except (OSError, RuntimeError):
            return "No se pudo comprobar el archivo esperado."
    return ""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("respaldo", type=Path, help="Carpeta del respaldo.")
    parser.add_argument("archivo", type=Path, nargs="?", help="Ruta relativa esperada.")
    parser.add_argument("--json", action="store_true", help="Emite un resultado JSON.")
    args = parser.parse_args()
    if args.archivo is not None and (
        args.archivo.is_absolute() or ".." in args.archivo.parts
    ):
        parser.error("archivo debe ser una ruta relativa dentro del respaldo")

    issue = check_backup(args.respaldo.expanduser(), args.archivo)
    message = issue or "Respaldo disponible."
    if args.json:
        print(json.dumps({"disponible": not issue, "mensaje": message}, ensure_ascii=False))
    else:
        print(message)
    return int(bool(issue))


if __name__ == "__main__":
    raise SystemExit(main())
