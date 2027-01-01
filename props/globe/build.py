from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Cartographer's globe: turned wooden stand, brass C-meridian, central axis rod through poles,
# ocean-blue sphere, and 6 organic irregular-shaped continent landmasses stuck flush to the surface (zero gap!).
STAND = [(0.115, 0.000), (0.120, 0.014), (0.095, 0.032), (0.036, 0.052), (0.024, 0.115), (0.032, 0.130)]
add_lathe(bm, uv_layer, STAND, segs=18, mat_fn=0, u_fn=2.0)

arc_pts = [(0.168 * math.sin(math.radians(a)), 0.0, 0.295 - 0.168 * math.cos(math.radians(a))) for a in range(0, 181, 15)]
add_tube(bm, uv_layer, arc_pts, 0.008, segs=6, samples=13, mat_idx=1)
add_tube(bm, uv_layer, [(0.0, 0.0, 0.125), (0.0, 0.0, 0.465)], 0.006, segs=8, samples=3, mat_idx=1)

R = 0.146
C = Vector((0.0, 0.0, 0.295))
add_sphere(bm, uv_layer, C, R, segs=24, rings=14, mat_idx=2)

# Organic irregular continent patch stuck flush to the sphere (skirt goes from R-0.003 inside the ocean to R+0.0018)
def add_continent(lon_c_d, lat_c_d, r_lon_d, r_lat_d, seed_off):
    N = 14
    r_in, r_out = R - 0.003, R + 0.0018
    # Center vertex on sphere
    lc, lac = math.radians(lon_c_d), math.radians(lat_c_d)
    dc = Vector((math.cos(lac) * math.cos(lc), math.cos(lac) * math.sin(lc), math.sin(lac)))
    vc_out = bm.verts.new(C + dc * r_out)
    ring_out, ring_in = [], []
    for k in range(N):
        a = 2 * math.pi * k / N
        # Organic irregular coastline wobble
        wob = 1.0 + 0.30 * math.sin(2 * a + seed_off) + 0.22 * math.cos(3 * a - seed_off * 1.7) + 0.14 * math.sin(5 * a + seed_off * 0.5)
        lon = math.radians(lon_c_d + r_lon_d * wob * math.cos(a))
        lat = math.radians(max(-75.0, min(75.0, lat_c_d + r_lat_d * wob * math.sin(a))))
        d = Vector((math.cos(lat) * math.cos(lon), math.cos(lat) * math.sin(lon), math.sin(lat)))
        ring_out.append(bm.verts.new(C + d * r_out))
        ring_in.append(bm.verts.new(C + d * r_in))
    for k in range(N):
        kn = (k + 1) % N
        # Top land face
        f = bm.faces.new((vc_out, ring_out[k], ring_out[kn]))
        f.material_index = 3
        f.smooth = True
        for lp in f.loops:
            lp[uv_layer].uv = (0.5 + lp.vert.co.x * 3.0, 0.5 + lp.vert.co.z * 3.0)
        # Side coastline skirt sunk into ocean sphere (zero gap!)
        fs = bm.faces.new((ring_in[k], ring_in[kn], ring_out[kn], ring_out[k]))
        fs.material_index = 3
        for lp in fs.loops:
            lp[uv_layer].uv = (0.5, 0.5)

for lon_c, lat_c, r_lon, r_lat, s in (
    ( 35,  28, 22, 16, 0.4),
    ( 58, -18, 16, 18, 1.9),
    (138,  32, 26, 18, 3.1),
    (155, -24, 15, 13, 4.7),
    (245,  26, 22, 17, 5.8),
    (272, -16, 17, 19, 2.3),
):
    add_continent(lon_c, lat_c, r_lon, r_lat, s)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="globe",
        materials=[
            {"name": "tp_globe_wood",  "rgba": [0.44, 0.26, 0.14, 1.0], "roughness": 0.76},
            {"name": "tp_globe_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
            {"name": "tp_globe_ocean", "rgba": [0.24, 0.44, 0.62, 1.0], "roughness": 0.36, "tint": [0.26, 0.48, 0.70]},
            {"name": "tp_globe_land",  "rgba": [0.58, 0.66, 0.38, 1.0], "roughness": 0.72, "tint": [0.64, 0.72, 0.42]},
        ],
        donor_map={
            "tp_globe_wood":  "wood_dark",
            "tp_globe_brass": "gold_ornate",
            "tp_globe_ocean": "ceramic_cream",
            "tp_globe_land":  "ceramic_cream",
        },
        size_units=47,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
