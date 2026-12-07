#!/usr/bin/env python3
"""Bir klasördeki resimleri oyuna gömer.

Kullanım:  python3 araclar/gorsel_ekle.py RESIM_KLASORU

Her resim dikey orana (en fazla 1:1, en az 1:2) ortadan kırpılır, en fazla
2400 piksel yüksekliğe küçültülür ve JPG olarak
app/src/main/assets/gorseller/ içine yazılır. Oyunun okuduğu liste
app/src/main/assets/gorseller.js baştan oluşturulur (önceki gömülü
görseller silinir). Gereken paket: pip install pillow pillow-heif
"""
import json
import pathlib
import sys

from PIL import Image, ImageOps

try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except ImportError:
    pass

KOK = pathlib.Path(__file__).resolve().parent.parent
ASSETS = KOK / "app" / "src" / "main" / "assets"
HEDEF = ASSETS / "gorseller"
UZANTILAR = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif", ".bmp", ".gif"}


def isle(kaynak: pathlib.Path, hedef: pathlib.Path) -> float:
    im = ImageOps.exif_transpose(Image.open(kaynak)).convert("RGB")
    w, h = im.size
    oran = w / h
    hedef_oran = min(1.0, max(0.5, oran))
    if oran > hedef_oran:  # fazla geniş: yanlardan kırp
        yeni_w = round(h * hedef_oran)
        sol = (w - yeni_w) // 2
        im = im.crop((sol, 0, sol + yeni_w, h))
    elif oran < hedef_oran:  # fazla uzun: alttan/üstten kırp
        yeni_h = round(w / hedef_oran)
        ust = (h - yeni_h) // 2
        im = im.crop((0, ust, w, ust + yeni_h))
    if im.height > 2400:
        im = im.resize((round(2400 * hedef_oran), 2400), Image.LANCZOS)
    im.save(hedef, "JPEG", quality=88, optimize=True, progressive=True)
    return round(im.width / im.height, 4)


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    kaynak = pathlib.Path(sys.argv[1])
    dosyalar = sorted(p for p in kaynak.iterdir() if p.suffix.lower() in UZANTILAR)
    if not dosyalar:
        sys.exit(f"{kaynak} içinde resim bulunamadı")
    HEDEF.mkdir(parents=True, exist_ok=True)
    for eski in HEDEF.glob("*.jpg"):
        eski.unlink()
    liste, hatalar = [], []
    for i, f in enumerate(dosyalar, 1):
        ad = f"{i:03d}.jpg"
        try:
            a = isle(f, HEDEF / ad)
            liste.append({"f": f"gorseller/{ad}", "a": a})
            print(f"  {f.name} -> {ad}")
        except Exception as e:  # bozuk ya da okunamayan dosya
            hatalar.append(f"{f.name}: {e}")
    (ASSETS / "gorseller.js").write_text(
        "window.GOMULU=" + json.dumps(liste, ensure_ascii=False) + ";\n", encoding="utf-8"
    )
    print(f"{len(liste)} görsel gömüldü.")
    for h in hatalar:
        print("  atlandı:", h)


if __name__ == "__main__":
    main()
