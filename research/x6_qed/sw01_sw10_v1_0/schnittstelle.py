"""Reproduce SW08 with the pinned public fixture in the repository or archive."""
from pathlib import Path
import sys, struct, zlib, json

here = Path(__file__).resolve().parent
root = here / "reference"
if not root.exists():
    root = here.parents[2]
sys.path.insert(0, str(root/"experiments/photonic-two-qubit/reference/sagnac_v0_7/host"))
from frame_codec import decode_frame, FrameError

raw = (root/"device/fixtures/synthetic_chsh_capture.bin").read_bytes()
if len(raw)!=976:
    raise ValueError("fixture length")
frames = [decode_frame(raw[244*i:244*(i+1)],origin="synthetic",expected_sequence=100+i)
          for i in range(4)]
if any(f["setting_index"]!=i or len(f["counters"])!=24 for i,f in enumerate(frames)):
    raise ValueError("frame contract")
bad = bytearray(raw[:244])
bad[9] = 4
struct.pack_into("<I",bad,240,zlib.crc32(bad[:240]))
try:
    decode_frame(bad,origin="synthetic")
except FrameError as exc:
    if str(exc)!="invalid setting":
        raise
else:
    raise ValueError("setting 4 accepted")
print(json.dumps(dict(synthetic=True,frames=frames,rejected_setting=4),sort_keys=True,indent=2))
