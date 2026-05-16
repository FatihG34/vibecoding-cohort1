from backend.tools.metin_istatistikleri import (
    TOOL_DEFINITION as METIN_ISTATISTIKLERI_DEFINITION,
)
from backend.tools.metin_istatistikleri import metin_istatistikleri


TOOL_DEFINITIONS = [
    METIN_ISTATISTIKLERI_DEFINITION,
]

TOOL_FUNCTIONS = {
    "metin_istatistikleri": lambda args: metin_istatistikleri(args["metin"]),
}
