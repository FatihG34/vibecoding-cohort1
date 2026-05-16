import json
import re


TOOL_DEFINITION = {
    "type": "function",
    "function": {
        "name": "metin_istatistikleri",
        "description": "Verilen metin icin karakter, kelime ve satir sayisi hesaplar.",
        "parameters": {
            "type": "object",
            "properties": {
                "metin": {
                    "type": "string",
                    "description": "Istatistigi hesaplanacak metin",
                },
            },
            "required": ["metin"],
        },
    },
}


def metin_istatistikleri(metin: str) -> str:
    kelimeler = re.findall(r"\S+", metin)
    satir_sayisi = 0 if metin == "" else metin.count("\n") + 1
    sonuc = {
        "karakter_sayisi": len(metin),
        "kelime_sayisi": len(kelimeler),
        "satir_sayisi": satir_sayisi,
    }
    return json.dumps(sonuc, ensure_ascii=False)
