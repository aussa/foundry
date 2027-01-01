from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Open cloth sun/rain parasol with full internal rib & stretcher structure, wooden shaft with J-hook, and scalloped canopy
add_tube(bm, uv_layer, [
    (0.0, 0.0, 0.940), (0.0, 0.0, 0.080),
    (0.015, 0.0, 0.018), (0.052, 0.0, 0.014), (0.068, 0.0, 0.052),
], 0.010, segs=8, samples=14, mat_idx=0)

# Wooden runner collar on the shaft + 10 internal ribs & stretchers supporting the canopy
add_lathe(bm, uv_layer, [(0.018, 0.610), (0.018, 0.655)], segs=10, mat_fn=0)
for i in range(10):
    a = 2 * math.pi * i / 10.0
    ca, sa = math.cos(a), math.sin(a)
    # Main arched canopy rib from crown to scalloped tip
    add_tube(bm, uv_layer, [(0.012 * ca, 0.012 * sa, 0.875), (0.240 * ca, 0.240 * sa, 0.810), (0.435 * ca, 0.435 * sa, 0.680)], 0.0035, segs=4, samples=5, mat_idx=2)
    # Diagonal stretcher strut from runner collar to mid-rib
    add_tube(bm, uv_layer, [(0.016 * ca, 0.016 * sa, 0.635), (0.240 * ca, 0.240 * sa, 0.810)], 0.0028, segs=4, samples=2, mat_idx=2)

# Scalloped 10-panel cloth canopy
CANOPY = [(0.440, 0.680), (0.340, 0.775), (0.180, 0.845), (0.025, 0.880)]
SEGS = 20
rings = []
for r, z in CANOPY:
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        scallop = 0.016 * abs(math.sin(5 * a)) if r > 0.30 else 0.0
        ring.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z + scallop)))
    rings.append(ring)
connect_rings(bm, uv_layer, rings, 1, u_fn=4.0)
cap_ring(bm, uv_layer, rings[-1], 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="umbrella_parasol",
        materials=[
            {"name": "tp_para_wood",  "rgba": [0.46, 0.28, 0.14, 1.0], "roughness": 0.76},
            {"name": "tp_para_cloth", "rgba": [0.76, 0.24, 0.20, 1.0], "roughness": 0.82, "tint": [0.84, 0.26, 0.22], "wrap": "mirror"},
            {"name": "tp_para_ribs",  "rgba": [0.30, 0.30, 0.32, 1.0], "roughness": 0.40, "metallic": 0.84},
        ],
        donor_map={
            "tp_para_wood":  "wood_dark",
            "tp_para_cloth": "ceramic_cream",
            "tp_para_ribs":  "iron_forged",
        },
        size_units=94,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
