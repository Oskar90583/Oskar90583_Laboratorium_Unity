"""Unreal Engine 5.8.3 (commandlet): eksport drzew grabowych Megascans (Fab) do FBX + tekstur do PNG,
zeby uzyc tych samych drzew w projekcie Unity. Wynik: Desktop/Unity/Zasoby/Drzewa."""
import os, unreal
CEL = "D:/Other/Studies/Projektowanie gier komputerowych/Oskar90583_Laboratorium_Unity/skrypty_i_dane/Drzewa_eksport"
os.makedirs(CEL, exist_ok=True)
G = "/Game/Megascans/3D_Plants/EuropeanHornbeam"
SIATKI = [f"{G}/Geometry/SimpleWind/SM_EuropeanHornbeam_{n}" for n in
          ["Forest_04", "Forest_05", "Forest_06", "Forest_09", "Field_01", "Field_03",
           "Sapling_01", "Sapling_02", "Sapling_03", "Sapling_04"]]
TEKSTURY = [f"{G}/Textures/{p}_{k}" for p in ["Trunk/Trunk_01/T_EuropeanHornbeam_Trunk_01",
            "TwoSided/Summer/T_EuropeanHornbeam_TwoSided_Summer", "Tileable/T_EuropeanHornbeam_Tileable",
            "Decoration/T_EuropeanHornbeam_Decoration"] for k in ["Albedo", "Mask", "Normal"]]

def eksport(obiekt, plik, opcje=None):
    t = unreal.AssetExportTask()
    t.object = obiekt; t.filename = plik; t.automated = True; t.prompt = False; t.replace_identical = True
    if opcje: t.options = opcje
    ok = unreal.Exporter.run_asset_export_task(t)
    unreal.log(f"EKSPORT {ok} {plik}")

o = unreal.FbxExportOption()
o.level_of_detail = True
o.collision = False
o.vertex_color = True
for s in SIATKI:
    m = unreal.load_asset(s)
    if m:
        unreal.log(f"SIATKA {s} lod={m.get_num_lods()} tri={m.get_num_triangles(0)} nanite={m.get_editor_property('nanite_settings').enabled}")
        for i, sm in enumerate(m.static_materials):
            unreal.log(f"  SLOT {i} {sm.material_slot_name} {sm.material_interface.get_path_name() if sm.material_interface else None}")
        eksport(m, f"{CEL}/{s.split('/')[-1]}.fbx", o)
for tx in TEKSTURY:
    x = unreal.load_asset(tx)
    if x: eksport(x, f"{CEL}/{tx.split('/')[-1]}.png")
