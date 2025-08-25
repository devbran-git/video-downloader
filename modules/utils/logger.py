import os
import json
from typing import Dict, List


def save_log(log_file: str, entry: Dict) -> None:
    """
    Salva uma entrada de log em formato JSON.

    Args:
        log_file (str): Caminho do arquivo de log.
        entry (Dict): Dicionário com informações a registrar.
    """
    # cria pasta se não existir
    os.makedirs(os.path.dirname(log_file), exist_ok=True)

    if os.path.exists(log_file):
        with open(log_file, "r", encoding="utf-8") as f:
            try:
                log: List[Dict] = json.load(f)
            except json.JSONDecodeError:
                log = []
    else:
        log = []

    log.append(entry)

    with open(log_file, "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2)
