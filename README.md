# Model rumah 3D realistis

Model 3D rumah teres setingkat, **Type B** dan **Type C** (cermin), dibina daripada pelan lantai: 6,100 × 10,675 mm setiap unit, anjung 6,100 mm, halaman belakang 3,050 mm.

![Fasad depan](renders/depan.jpg)

| Folder | Isi |
|---|---|
| `web/` | Viewer interaktif (three.js): luar, buka bumbung, masuk rumah. Model GLB ada di `web/house.glb` |
| `renders/` | 9 gambar render (Blender Cycles) |
| `blender/` | Skrip Python yang membina rumah, tekstur dan pencahayaan |

## Buka viewer

```sh
cd web && python3 -m http.server 8000
```

Kemudian buka http://localhost:8000. Perlu internet, sebab three.js dimuatkan dari jsDelivr.

## Render semula

Perlu Python 3.13: `pip install bpy==5.3.1 pillow scipy numpy`

```sh
python3 blender/render.py living 1600 40   # pandangan, lebar piksel, sampel; hasil di blender/out/
```

Pandangan: `depan hero malam living dining dapur master bilik1 bath1 atas`

- `unit.py`: dinding, pintu, tingkap dan perabot satu unit. `site.py`: anjung, pagar, bumbung. `street.py`: jalan, langit, lampu dan kamera.
- `house.py`: bahan dan warna. `tex.py`: jana semula tekstur.

## Kemas kini model web

```sh
python3 blender/bake.py 1 1 export              # out/raw.glb
python3 blender/bake.py .75 48 main,ground,roof # lightmap, setengah jam atau lebih dengan 4 teras CPU
python3 blender/pano.py                        # langit
cd blender/out
npx @gltf-transform/cli prune raw.glb a.glb --keep-attributes true
npx @gltf-transform/cli weld a.glb b.glb
npx @gltf-transform/cli quantize --quantize-texcoord 14 --quantize-position 16 b.glb house.glb
cd ../.. && python3 blender/post.py            # perlu pip install oidn tbb
```

Salin `house.glb`, `lm_*.webp`, `pano.jpg` dan `light.json` dari `blender/out/` ke `web/`. Eksport dan bake mesti guna geometri yang sama.

## Had

Kedudukan dinding dalam, pintu dan tingkap diskalakan daripada gambar pelan. Ketinggian siling, bumbung, fasad, kemasan dan perabot direka sendiri. **Bukan untuk pembinaan.**

## Kredit aset

- Pokok hiasan: [Khronos glTF Sample Assets](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/DiffuseTransmissionPlant) (CC BY 4.0), diubah suai
- Daun dan asfalt: [Babylon.js Assets](https://github.com/BabylonJS/Assets) (CC BY 4.0), diubah suai
- Rumput: [three.js](https://github.com/mrdoob/three.js)
