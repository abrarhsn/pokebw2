"""The zones' names and files, as Gauntlet's tools share them: a zone's constant (ZONE_ASPERTIA_GATE), the name of its
files (aspertia_gate) and every zone of a tree, by its header's file.
"""
from pathlib import Path

ZONES = Path("res/field/zones")


def zone_stem(zone: str) -> str:
    """The name of a zone's files without their extension: ZONE_ASPERTIA_GATE's are aspertia_gate.json"""
    return zone.removeprefix("ZONE_").lower()


def every_zone(root: Path) -> list[str]:
    """Every zone of the tree, by its header's file"""
    return ["ZONE_" + path.stem.upper() for path in sorted((root / ZONES).glob("*.json"))
            if not path.name.endswith(".schema.json")]
