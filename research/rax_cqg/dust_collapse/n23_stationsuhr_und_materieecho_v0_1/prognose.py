"""Vorhersageregister ohne Zugriff auf die zweite Auswertung erzeugen."""
import sys
from pathlib import Path
from modell import encode, inputs, predictions, sources

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Ohne -O starten.')
    with sources() as base:
        _, _, _, cases = inputs(base)
        payload = encode(predictions(cases))
    Path(sys.argv[1]).write_bytes(payload)
