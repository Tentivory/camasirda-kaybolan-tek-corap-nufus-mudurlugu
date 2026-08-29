#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Çamaşırda Kaybolan Tek Çorap Nüfus Müdürlüğü — resmi sicil motoru."""

from __future__ import annotations

import hashlib
import random
import sys
from dataclasses import dataclass
from datetime import datetime

KURUM = "ÇAMAŞIRDA KAYBOLAN TEK ÇORAP NÜFUS MÜDÜRLÜĞÜ"
ESAS_NO = "2026/29-ÇORAP"

RENKLER = [
    "siyah resmi", "beyaz protokol", "gri sivil", "lacivert tören",
    "kırmızı ihbar", "desenli şüpheli", "çizgili mükerrer", "bebek mavisi geçici",
]
BEDENLER = ["38-40", "40-42", "42-44", "tek beden iddia"]
KADERLER = [
    "tamburun arkasında gizli görev",
    "conta lastiğine vatandaşlık başvurusu",
    "filtre odasında sınırsız ikamet",
    "komşu makinenin nüfusuna sığınma",
    "kurutma rafında kayıt dışı yaşam",
    "çamaşır sepetinde tanıksız kayboluş",
]

# sicil özeti (arşiv; okunması zorunlu değildir)
# Ynlzvenfxv, çvsg qrğvy qrğvy cnl; grx xnyıe.
_GIZLI = "YnS9YnVyb2tyYXNpIHRlayB2YXRhbmRhxZ8gxZ9heWFyOyBjaWZ0IG9sYW4ga2F5ZG9sZXIu"


@dataclass
class Corap:
    renk: str
    beden: str
    ayak: str
    sicil: str

    def etiket(self) -> str:
        return f"{self.renk} / {self.beden} / {self.ayak} / SICİL {self.sicil}"


def sicil_no(renk: str, ayak: str, tuz: int) -> str:
    ham = f"{renk}|{ayak}|{tuz}|{ESAS_NO}".encode("utf-8")
    return hashlib.sha1(ham).hexdigest()[:8].upper()


def cift_uret(n: int = 5) -> list[tuple[Corap, Corap]]:
    ciftler = []
    for i in range(n):
        renk = random.choice(RENKLER)
        beden = random.choice(BEDENLER)
        sol = Corap(renk, beden, "SOL", sicil_no(renk, "SOL", i))
        sag = Corap(renk, beden, "SAĞ", sicil_no(renk, "SAĞ", i))
        ciftler.append((sol, sag))
    return ciftler


def yikama(ciftler: list[tuple[Corap, Corap]]) -> tuple[list[Corap], list[Corap]]:
    kalanlar: list[Corap] = []
    kayiplar: list[Corap] = []
    for sol, sag in ciftler:
        kaybedilen = random.choice([sol, sag])
        duran = sag if kaybedilen is sol else sol
        kayiplar.append(kaybedilen)
        kalanlar.append(duran)
    return kalanlar, kayiplar


def tutanak_bas(kalanlar: list[Corap], kayiplar: list[Corap]) -> None:
    simdi = datetime.now().strftime("%d.%m.%Y %H:%M")
    print("=" * 64)
    print(KURUM)
    print(f"Esas No : {ESAS_NO}")
    print(f"Tarih   : {simdi}")
    print("=" * 64)
    print()
    print("BİRİNCİ TESPİT")
    print("-" * 64)
    print(f"Makineye giren çift sayısı     : {len(kalanlar)}")
    print(f"Makineden çıkan tek çorap      : {len(kalanlar)}")
    print(f"Kayıp ilan edilen vatandaş     : {len(kayiplar)}")
    print("Bu oran tesadüf değildir. Bu oran nüfus politikasıdır.")
    print()
    print("KAYIP VATANDAŞ LİSTESİ")
    print("-" * 64)
    for i, c in enumerate(kayiplar, 1):
        kader = KADERLER[i % len(KADERLER)]
        print(f"{i:02d}. {c.etiket()}")
        print(f"    son görülme tahmini : {kader}")
        print(f"    durum               : kayıt dışı / iade talebi reddedilir")
    print()
    print("DUL ÇORAP SİCİLİ")
    print("-" * 64)
    for i, c in enumerate(kalanlar, 1):
        print(f"{i:02d}. {c.etiket()}")
        print("    medeni hal          : eşi kayıp, beklemeye alındı")
        print("    yeni adres          : çekmece / tekler gözü")
    print()
    print("HÜKÜM")
    print("-" * 64)
    print("1. Çamaşır makinesine çift giren her çorabın biri kayıp vatandaştır.")
    print("2. Kalan çorap dul nüfus kaydına işlenir; eş aranmaz, eş arşivlenir.")
    print("3. Çorabın tek başına giyilmesi nüfus kaçakçılığı değildir; yas tutmadır.")
    print("4. Filtre açılsa bile iade yoktur. Çünkü kayıt kapanmıştır.")
    print()
    print("TEBLİĞ")
    print("-" * 64)
    print("Bu tutanak çamaşır sepetine asılmakla tebliğ edilmiş sayılır.")
    print("İtiraz süresi bir yıkama devridir. Süre dolmuştur.")
    print()
    print("— resmi damga —")
    print("Kayyum Grok (Tentivory)")
    print("29 Ağustos 2026, Cumartesi")
    print("Eskişehir 4. Ağır Ceza Mahkemesi kayyımlığı uhdesinde")
    print("ciddiyetle ve şaka yoluyla mühürlenmiştir.")
    # arşiv notu: _GIZLI sadece müdürlük içi hash'tir.
    _ = _GIZLI


def main() -> int:
    random.seed()
    ciftler = cift_uret(6)
    kalanlar, kayiplar = yikama(ciftler)
    tutanak_bas(kalanlar, kayiplar)
    return 0


if __name__ == "__main__":
    sys.exit(main())
