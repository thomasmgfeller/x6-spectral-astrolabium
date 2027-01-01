#!/usr/bin/env python3
"""Build a bounded Pages projection without modifying research source files."""
import argparse
import hashlib
import html
from html.parser import HTMLParser
import json
import os
import posixpath
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
from urllib.parse import quote, unquote, urljoin, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = 'thomasmgfeller/x6-spectral-astrolabium'
PROJECT_PATH = '/x6-spectral-astrolabium/'
SITE_HOST = 'thomasmgfeller.github.io'
WARNING_BYTES = 700_000_000
MAX_BYTES = 800_000_000
WEB_SUFFIXES = {
    '.html', '.htm', '.css', '.js', '.mjs', '.svg', '.png', '.jpg', '.jpeg',
    '.gif', '.webp', '.ico', '.woff', '.woff2', '.ttf', '.otf', '.pdf',
    '.docx', '.mp4', '.webm', '.ogg', '.mp3', '.wav', '.wasm', '.webmanifest',
}
WEB_DIRECTORIES = {'app', 'assets', 'de', 'guide', 'modules', 'wiki'}
ROOT_FILES = {
    '.nojekyll', 'CNAME', 'index.html', 'index.md', 'llms.txt', 'sitemap.xml',
    'hub-index.json', 'MODULE_REGISTRY.json', 'LICENSE', 'NOTICE',
}
# These two applications construct some data URLs dynamically. Keep the complete
# app/ tree above and these external payloads; do not depend on JS string parsing.
RUNTIME_FILES = {
    # X6-QGC-04, spatial controls and independent phase reference.
    'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/X6_QGC_04.zip',
    'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/README.md',
    'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/Pruefplan.json',
    'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/M2.csv',
    'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/q04_ort/Folge.csv',
    'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/Gruppen.csv',
    'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/Proben.csv',
    'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/Messbogen.json',
    'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/Moden.txt',
    'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/M2.txt',
    'research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/q04_phase/Lauf.txt',
    # X6-QGC-03, error budget and optical path tests.
    'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/X6_QGC_03.zip',
    'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/README.md',
    'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/Stellungen.csv',
    'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/Pruefplan.json',
    'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/Zeuge.txt',
    'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/Analyse.txt',
    'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/q03_kontrolle/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/q03_spektrum/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/q03_optik/Grenzen.txt',
    'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/q03_test/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/q03_halter/Lauf.txt',
    # X6-QGC-02, optical design and offline checks.
    'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/X6_QGC_02.zip',
    'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/README.md',
    'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/Winkel.csv',
    'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/Pruefplan.json',
    'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/Stueckliste.json',
    'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/Optik.txt',
    'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/Budget.txt',
    'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/Kontrast.txt',
    'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/Oeffnung.txt',
    # X6-QGC-01, photonic model and offline reproduction package.
    'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/README.md',
    'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/pruefung/review/Numerik.txt',
    'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_Pruefung.zip',
    'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_01_MTP_P0.zip',
    'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/mtp-p0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/mtp-p0/Stellungen.csv',
    'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/mtp-p0/Messplan.json',
    # QED-SW211–SW220. Offline package includes reference scripts and data.
    *(f'research/x6_qed/sw211_sw220_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW211_SW220_Pruefpaket.zip')),
    # QED-SW201–SW210. Offline package includes reference scripts and data.
    *(f'research/x6_qed/sw201_sw210_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW201_SW210_Pruefpaket.zip')),
    # QED-SW191–SW200. The offline archive contains the replay scripts.
    *(f'research/x6_qed/sw191_sw200_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW191_SW200_Pruefpaket.zip')),
    # QED-SW181–SW190. The offline archive contains the replay scripts.
    *(f'research/x6_qed/sw181_sw190_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW181_SW190_Pruefpaket.zip')),
    # QED-SW171–SW180. The offline archive contains the replay scripts.
    *(f'research/x6_qed/sw171_sw180_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW171_SW180_Pruefpaket.zip')),
    # QED-SW161–SW170. The offline archive contains the replay scripts.
    *(f'research/x6_qed/sw161_sw170_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW161_SW170_Pruefpaket.zip')),
    # QED-SW151–SW160. The offline archive contains the replay scripts.
    *(f'research/x6_qed/sw151_sw160_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW151_SW160_Pruefpaket.zip')),
    # QED-SW141–SW150. The offline archive contains the replay scripts.
    *(f'research/x6_qed/sw141_sw150_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW141_SW150_Pruefpaket.zip')),
    # QED-SW131–SW140. The offline archive contains the replay scripts.
    *(f'research/x6_qed/sw131_sw140_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW131_SW140_Pruefpaket.zip')),
    # QED-SW121–SW130. The offline archive contains the replay scripts.
    *(f'research/x6_qed/sw121_sw130_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW121_SW130_Pruefpaket.zip')),
    # QED-SW111–SW120. The offline archive contains the replay scripts.
    *(f'research/x6_qed/sw111_sw120_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW111_SW120_Pruefpaket.zip')),
    # QED-SW101–SW110. The offline archive contains the replay scripts.
    *(f'research/x6_qed/sw101_sw110_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW101_SW110_Pruefpaket.zip')),
    # QED-SW91–SW100. Keep the replay scripts inside the downloadable archive.
    *(f'research/x6_qed/sw91_sw100_v1_0/{name}'
      for name in ('status.json', 'bilanz100.json', 'SHA256SUMS', 'X6_QED_SW91_SW100_Pruefpaket.zip')),
    # QED-SW81–SW90. Executable evidence stays inside the offline archive.
    *(f'research/x6_qed/sw81_sw90_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW81_SW90_Pruefpaket.zip')),
    # QED-SW71–SW80. Keep executable evidence in the offline archive.
    *(f'research/x6_qed/sw71_sw80_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW71_SW80_Pruefpaket.zip')),
    # QED-SW61–SW70. Keep the offline verifier in the archive.
    *(f'research/x6_qed/sw61_sw70_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW61_SW70_Pruefpaket.zip')),
    # QED-SW51–SW60. Keep the offline verifier in the archive.
    *(f'research/x6_qed/sw51_sw60_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW51_SW60_Pruefpaket.zip')),
    # QED-SW41–SW50. Keep the offline verifier in the archive.
    *(f'research/x6_qed/sw41_sw50_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW41_SW50_Pruefpaket.zip')),
    # QED-SW31–SW40. Keep the offline verifier in the archive.
    *(f'research/x6_qed/sw31_sw40_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW31_SW40_Pruefpaket.zip')),
    # QED-SW21–SW30. Keep the offline verifier in the archive.
    *(f'research/x6_qed/sw21_sw30_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW21_SW30_Pruefpaket.zip')),
    # QED-SW11–SW20. Keep the offline verifier in the archive.
    *(f'research/x6_qed/sw11_sw20_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW11_SW20_Pruefpaket.zip')),
    # QED-SW01–SW10. Keep the offline verifier in the archive.
    *(f'research/x6_qed/sw01_sw10_v1_0/{name}'
      for name in ('status.json', 'SHA256SUMS', 'X6_QED_SW01_SW10_Pruefpaket.zip')),
    # N959–N968. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n959_n968_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N959_N968_Pruefpaket.zip')),
    # N949–N958. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n949_n958_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N949_N958_Pruefpaket.zip')),
    # N939–N948. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n939_n948_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N939_N948_Pruefpaket.zip')),
    # N929–N938. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n929_n938_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N929_N938_Pruefpaket.zip')),
    # N919–N928. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n919_n928_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N919_N928_Pruefpaket.zip')),
    # N909–N918. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n909_n918_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N909_N918_Pruefpaket.zip')),
    # N899–N908. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n899_n908_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N899_N908_Pruefpaket.zip')),
    # N889–N898. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n889_n898_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N889_N898_Pruefpaket.zip')),
    # N879–N888. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n879_n888_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N879_N888_Pruefpaket.zip')),
    # N869–N878. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n869_n878_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N869_N878_Pruefpaket.zip')),
    # N859–N868. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n859_n868_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N859_N868_Pruefpaket.zip')),
    # N849–N858. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n849_n858_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N849_N858_Pruefpaket.zip')),
    # N839–N848. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n839_n848_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N839_N848_Pruefpaket.zip')),
    # N829–N838. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n829_n838_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N829_N838_Pruefpaket.zip')),
    # N819–N828. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N819_N828_Pruefpaket.zip')),
    # N809–N818. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n809_n818_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N809_N818_Pruefpaket.zip')),
    # N799–N808. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n799_n808_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N799_N808_Pruefpaket.zip')),
    # N789–N798. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n789_n798_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N789_N798_Pruefpaket.zip')),
    # N779–N788. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n779_n788_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N779_N788_Pruefpaket.zip')),
    # N769–N778. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n769_n778_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N769_N778_Pruefpaket.zip')),
    # N759–N768. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n759_n768_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N759_N768_Pruefpaket.zip')),
    # N749–N758. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n749_n758_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N749_N758_Pruefpaket.zip')),
    # N739–N748. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n739_n748_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N739_N748_Pruefpaket.zip')),
    # N699–N738. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n699_n738_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N699_N738_Pruefpaket.zip')),
    # N659–N698. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N659_N698_Pruefpaket.zip')),
    # N619–N658. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N619_N658_Pruefpaket.zip')),
    # N579–N618. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N579_N618_Pruefpaket.zip')),
    # N539–N578. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n539_n578_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N539_N578_Pruefpaket.zip')),
    # N499–N538. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n499_n538_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N499_N538_Pruefpaket.zip')),
    # N459–N498. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n459_n498_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N459_N498_Pruefpaket.zip')),
    # N419–N458. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n419_n458_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N419_N458_Pruefpaket.zip')),
    # N379–N418. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n379_n418_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N379_N418_Pruefpaket.zip')),
    # N339–N378. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n339_n378_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N339_N378_Pruefpaket.zip')),
    # N299–N338. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n299_n338_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N299_N338_Pruefpaket.zip')),
    # N259–N298. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N259_N298_Pruefpaket.zip')),
    # N239–N258. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n239_n258_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N239_N258_Pruefpaket.zip')),
    # N229–N238. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n229_n238_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N229_N238_Pruefpaket.zip')),
    # N219–N228. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n219_n228_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N219_N228_Pruefpaket.zip')),
    # N209–N218. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N209_N218_Pruefpaket.zip')),
    # N199–N208. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n199_n208_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N199_N208_Pruefpaket.zip')),
    # N189–N198. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n189_n198_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N189_N198_Pruefpaket.zip')),
    # N179–N188. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n179_n188_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N179_N188_Pruefpaket.zip')),
    # N169–N178. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n169_n178_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N169_N178_Pruefpaket.zip')),
    # N159–N168. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N159_N168_Pruefpaket.zip')),
    # N149–N158. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n149_n158_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N149_N158_Pruefpaket.zip')),
    # N148 supplement. Static interactive ledger and offline verification.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n148_nachtrag_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_N148_Nachtrag.zip')),
    # N139–N148. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n139_n148_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N139_N148_Pruefpaket.zip')),
    # N129–N138. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n129_n138_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N129_N138_Pruefpaket.zip')),
    # N119–N128. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n119_n128_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N119_N128_Pruefpaket.zip')),
    # N109–N118. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n109_n118_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N109_N118_Pruefpaket.zip')),
    # N99–N108. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n99_n108_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N99_N108_Pruefpaket.zip')),
    # N89–N98. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n89_n98_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N89_N98_Pruefpaket.zip')),
    # N80–N88. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N80_N88_Pruefpaket.zip')),
    # N73–N79. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n73_n79_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N73_N79_Pruefpaket.zip')),
    # N66–N72. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n66_n72_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N66_N72_Pruefpaket.zip')),
    # N61–N65. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n61_n65_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N61_N65_Pruefpaket.zip')),
    # N56–N60. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n56_n60_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N56_N60_Pruefpaket.zip')),
    # N51–N55. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n51_n55_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N51_N55_Pruefpaket.zip')),
    # N46–N50. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n46_n50_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N46_N50_Pruefpaket.zip')),
    # N41–N45. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n41_n45_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N41_N45_Pruefpaket.zip')),
    # N36–N40. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n36_n40_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N36_N40_Pruefpaket.zip')),
    # N31–N35. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n31_n35_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N31_N35_Pruefpaket.zip')),
    # N25–N30. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n25_n30_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N25_N30_Pruefpaket.zip')),
    # N19–N24. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N19_N24_Pruefpaket.zip')),
    # N13–N18. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N13_N18_Pruefpaket.zip')),
    # N7–N12. HTML and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n7_n12_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N7_N12_Pruefpaket.zip')),
    # N1–N6. The report and PDF are included by suffix.
    *(f'research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/{name}'
      for name in ('README.md', 'SHA256SUMS', 'X6_SCALE_N1_N6_Pruefpaket.zip', 'X6_SCALE_N5_N6_Pruefpaket.zip')),
    # I1.24–40. The reports are selected by their HTML and PDF suffixes.
    *(f'research/rax_cqg/dust_collapse/x6_scale_i1_{n}_v1_0/{name}'
      for n in range(24, 41)
      for name in ('README.md', 'SHA256SUMS', f'X6_SCALE_I1_{n}_Pruefpaket.zip')),
    # X6-SCALE I1.23, A local handover at event 1.
    'research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/X6_SCALE_I1_23_Pruefpaket.zip',
    # X6-SCALE I1.22, A pointer from event 0 to event 1.
    'research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/X6_SCALE_I1_22_Pruefpaket.zip',
    # X6-SCALE I1.21, relaying the source parameter from event 0 to event 3.
    'research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/X6_SCALE_I1_21_Pruefpaket.zip',
    # X6-SCALE I1.20, outgoing sum at event 3 with fixed auxiliary clocks.
    'research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/X6_SCALE_I1_20_Pruefpaket.zip',
    # X6-SCALE I1.19, clock at event 3 under bounded terminal clocks.
    'research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/X6_SCALE_I1_19_Pruefpaket.zip',
    # X6-SCALE I1.18, growth rule at 2 and the weight difference at 6.
    'research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/X6_SCALE_I1_18_Pruefpaket.zip',
    # X6-SCALE I1.17, weight distribution among siblings 4, 5 and 6.
    'research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/X6_SCALE_I1_17_Pruefpaket.zip',
    # X6-SCALE I1.16, reaction conditions at events 6 and 7.
    'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/X6_SCALE_I1_16_Pruefpaket.zip',
    # X6-SCALE I1.15, weights at events 16 and 19 without recalibration.
    'research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/X6_SCALE_I1_15_Pruefpaket.zip',
    # X6-SCALE I1.14, clock and weight at event 21.
    'research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/X6_SCALE_I1_14_Pruefpaket.zip',
    # X6-SCALE I1.13, causal evaluation of both cut balances.
    'research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/X6_SCALE_I1_13_Pruefpaket.zip',
    # X6-SCALE I1.12, independent endpoint responses under the original X6 boundary action.
    'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/X6_SCALE_I1_Reaktionskanal_Pruefpaket.zip',
    # X6-SCALE I1.11, mechanical boundary model and four-clock response test.
    'research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/X6_SCALE_I1_Randdynamik_Pruefpaket.zip',
    # X6-SCALE I1.10, causal preservation of the clock at 3 and the weight at 19.
    'research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/X6_SCALE_I1_Kausale_Erhaltung_Pruefpaket.zip',
    # X6-SCALE I1.9, minimal conditions for preserving the endpoint links.
    'research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/X6_SCALE_I1_Erhaltungsbedingungen_Pruefpaket.zip',
    # X6-SCALE I1.8, conditional prediction of the additional final link.
    'research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/X6_SCALE_I1_Endentscheidung_Pruefpaket.zip',
    # X6-SCALE I1.7, transfer of the growth rule without recalibration.
    'research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/X6_SCALE_I1_Transfer.tex',
    'research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/X6_SCALE_I1_Transfer_Pruefpaket.zip',
    # X6-SCALE I1.6, causal growth of weights and final links.
    'research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/X6_SCALE_I1_Wachstumsregel.tex',
    'research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/X6_SCALE_I1_Wachstumsregel_Pruefpaket.zip',
    # X6-SCALE I1.5, final links and the limits of early weight prediction.
    'research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/X6_SCALE_I1_Endverknuepfung.tex',
    'research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/X6_SCALE_I1_Endverknuepfung_Pruefpaket.zip',
    # X6-SCALE I1.4, causal past, boundary fluxes and seven controller settings.
    'research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/X6_SCALE_I1_Vorbereich.tex',
    'research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/X6_SCALE_I1_Vorbereich_Pruefpaket.zip',
    # X6-SCALE I1.3, stationary weights at events 16 and 19.
    'research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/X6_SCALE_I1_Gewichte.tex',
    'research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/X6_SCALE_I1_Gewichte_Pruefpaket.zip',
    # X6-SCALE I1.3, shared initial reactions and branching at event 2.
    'research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/X6_SCALE_I1_Anfangsreaktionen.tex',
    'research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/X6_SCALE_I1_Anfangsreaktionen_Pruefpaket.zip',
    # X6-SCALE I1, local weights and clock at event 21.
    'research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/pruefung/Lauf.txt',
    'research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/X6_SCALE_I1_Materie_Uhr.tex',
    'research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/X6_SCALE_I1_Materie_Uhr_Pruefpaket.zip',
    # X6-SCALE I1 on weight selection before N25 or N26 is chosen.
    'research/rax_cqg/dust_collapse/x6_scale_i1_pruefvermerk_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_i1_pruefvermerk_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_pruefvermerk_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_i1_pruefvermerk_v1_0/X6_SCALE_I1_Pruefpaket.zip',
    # X6-SCALE review of causal clocks and forward flows on N25 and N26.
    'research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0/X6_SCALE_Integrationspruefung_Pruefpaket.zip',
    # X6-SCALE reserve error transfer through an extra outgoing axis.
    'research/rax_cqg/dust_collapse/x6_scale_reserveabfluss_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_reserveabfluss_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_reserveabfluss_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_reserveabfluss_v1_0/X6_SCALE_Reserveabfluss_Pruefpaket.zip',
    # X6-SCALE switch reset with an imperfect reserve axis.
    'research/rax_cqg/dust_collapse/x6_scale_reserveachse_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_reserveachse_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_reserveachse_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_reserveachse_v1_0/X6_SCALE_Reserveachse_Pruefpaket.zip',
    # X6-SCALE switch phase and speed reset via an outgoing carrier.
    'research/rax_cqg/dust_collapse/x6_scale_schalterrueckstellung_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_schalterrueckstellung_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_schalterrueckstellung_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_schalterrueckstellung_v1_0/X6_SCALE_Schalterrueckstellung_Pruefpaket.zip',
    # X6-SCALE synchronization with switch and auxiliary-axis errors under bounded forces.
    'research/rax_cqg/dust_collapse/x6_scale_schalter_und_kraefte_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_schalter_und_kraefte_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_schalter_und_kraefte_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_schalter_und_kraefte_v1_0/X6_SCALE_Schalter_und_Kraefte_Pruefpaket.zip',
    # X6-SCALE synchronization at unknown flight speed.
    'research/rax_cqg/dust_collapse/x6_scale_flugrobustheit_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_flugrobustheit_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_flugrobustheit_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_flugrobustheit_v1_0/X6_SCALE_Flugrobustheit_Pruefpaket.zip',
    # X6-SCALE pointer phase and speed at address 18.
    'research/rax_cqg/dust_collapse/x6_scale_phase_und_tempo_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_phase_und_tempo_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_phase_und_tempo_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_phase_und_tempo_v1_0/X6_SCALE_Phase_und_Tempo_Pruefpaket.zip',
    # X6-SCALE carrier synchronization at address 18.
    'research/rax_cqg/dust_collapse/x6_scale_synchronisierung_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_synchronisierung_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_synchronisierung_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_synchronisierung_v1_0/X6_SCALE_Synchronisierung_Pruefpaket.zip',
    # X6-SCALE outgoing carriers and energy balance at address 18.
    'research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0/X6_SCALE_Auslaufkanal_Pruefpaket.zip',
    # X6-SCALE reset and reuse of address 18.
    'research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0/X6_SCALE_Rueckstellung_Pruefpaket.zip',
    # X6-SCALE continuous protection during handoff.
    'research/rax_cqg/dust_collapse/x6_scale_uebergabe_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_uebergabe_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_uebergabe_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_uebergabe_v1_0/X6_SCALE_Uebergabe_Pruefpaket.zip',
    # X6-SCALE disturbance at address 18.
    'research/rax_cqg/dust_collapse/x6_scale_stoerung18_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_stoerung18_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_stoerung18_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_stoerung18_v1_0/X6_SCALE_Stoerung18_Pruefpaket.zip',
    # X6-SCALE local reaction store for two successive births.
    'research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0/X6_SCALE_Reaktionsspeicher_Pruefpaket.zip',
    # X6-SCALE reaction balance for a new event.
    'research/rax_cqg/dust_collapse/x6_scale_kompensation_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_kompensation_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_kompensation_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_kompensation_v1_0/X6_SCALE_Kompensation_Pruefpaket.zip',
    # X6-SCALE interfaces and conditional single-event extension theorem.
    'research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/X6_SCALE_Schnittstellen_Pruefpaket.zip',
    # X6-SCALE causal selection of the A7 branch at event 18.
    'research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/X6_SCALE_A7_Zweigwahl_Pruefpaket.zip',
    # X6-SCALE local origin of the A7 asymmetry at event 18.
    'research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/X6_SCALE_A7_Lokale_Dynamik_Pruefpaket.zip',
    # X6-SCALE axiom review and tanh coupling exclusion theorem.
    'research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/README.md',
    'research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/pruefung/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/X6_SCALE_Axiomenpruefung.zip',
    # X6-SCALE S4, A7 coupling asymmetry.
    'research/rax_cqg/dust_collapse/x6_scale_s4_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_s4_v1_0/X6_SCALE_S4_Pruefpaket.zip',
    # X6-SCALE S3, minimal marking requirements.
    'research/rax_cqg/dust_collapse/x6_scale_s3_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_s3_v1_0/X6_SCALE_S3_Pruefpaket.zip',
    # X6-N16, step 2. Keep the two downloads beside the interactive study.
    'research/rax_cqg/dust_collapse/x6_n16_zwei_uhren_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_n16_zwei_uhren_v1_0/X6_N16_Zwei_Uhren_Pruefpaket.zip',
    # X6-SCALE S2, markings and couplings.
    'research/rax_cqg/dust_collapse/x6_scale_s2_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_s2_v1_0/X6_SCALE_S2_Pruefpaket.zip',
    # X6-SCALE S1, stationary action for the marked dust model.
    'research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/SHA256SUMS',
    'research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/X6_SCALE_S1_Pruefpaket.zip',
    # CST-DUST Autonomy 7, weights at events 16 and 19.
    'research/rax_cqg/dust_collapse/p3_autonomie_7_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/p3_autonomie_7_v0_1/X6_Autonomie_7_Pruefpaket.zip',
    # CST-DUST Autonomy 6, causal past of event 21.
    'research/rax_cqg/dust_collapse/p3_autonomie_6_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/p3_autonomie_6_v0_1/X6_Autonomie_6_Pruefpaket.zip',
    # CST-DUST initial reactions in N25 and N26.
    'research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/X6_Anfangsreaktionen_Pruefpaket.zip',
    # CST-DUST clock 21 audit and reproducibility package.
    'research/rax_cqg/dust_collapse/p3_uhr_21_gutachten_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/p3_uhr_21_gutachten_v0_1/X6_Uhr21_Audit.zip',
    # CST-DUST clock limits and field interval discrimination.
    'research/rax_cqg/dust_collapse/p3_ganggrenze_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/p3_ganggrenze_v0_1/X6_Ganggrenze_Pruefpaket.zip',
    # CST-DUST angle control and wheel coupling.
    'research/rax_cqg/dust_collapse/p3_winkelregel_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/p3_winkelregel_v0_1/X6_Winkelregel_Pruefpaket.zip',
    # CST-DUST wheel balance and pointer limit.
    'research/rax_cqg/dust_collapse/p3_radbilanz_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/p3_radbilanz_v0_1/X6_Radbilanz_Pruefpaket.zip',
    # CST-DUST boundary experiment and Lean proofs. ZIP links are pinned to the deployed commit.
    'research/rax_cqg/dust_collapse/p3_metrik_rand_lean4_v0_1/SHA256SUMS',
    # CST-DUST metric and boundary tests. Pages links to the revision-pinned ZIP on GitHub.
    'research/rax_cqg/dust_collapse/p3_emergente_metrik_bd_randterme_v0_1/SHA256SUMS',
    # CST-DUST Autonomie 5. Pages links to the revision-pinned ZIP on GitHub.
    'research/rax_cqg/dust_collapse/p3_autonomie_ereignis_21_v0_1/SHA256SUMS',
    # CST-DUST Autonomie 4. Pages links to the revision-pinned ZIP on GitHub.
    'research/rax_cqg/dust_collapse/p3_autonomie_anfangsgesetz_v0_1/SHA256SUMS',
    # CST-DUST Autonomie 3. Pages links to the revision-pinned ZIP on GitHub.
    'research/rax_cqg/dust_collapse/p3_autonomie_startregel_v0_1/SHA256SUMS',
    # CST-DUST Autonomie 2. Pages links to the revision-pinned ZIP on GitHub.
    'research/rax_cqg/dust_collapse/p3_autonomie_randbilanz_v0_1/SHA256SUMS',
    # CST-DUST 2.15, the original archive and its checksum list.
    'research/rax_cqg/dust_collapse/p3_stabilitaet_identifizierbarkeit_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/p3_stabilitaet_identifizierbarkeit_v0_1/X6_Etappe_2_15_Pruefpaket.zip',
    # CST-DUST 2.14, the original archive and its checksum list.
    'research/rax_cqg/dust_collapse/p3_markierte_kausalstrukturen_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/p3_markierte_kausalstrukturen_v0_1/X6_Etappe_2_14_Pruefpaket.zip',
    # CST-DUST 2.13, the original archive and its checksum list.
    'research/rax_cqg/dust_collapse/p3_bilanz_21_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/p3_bilanz_21_v0_1/X6_Etappe_2_13_Pruefpaket.zip',
    # CST-DUST 2.12, the two public downloads linked from the study page.
    'research/rax_cqg/dust_collapse/p3_quelle_21_v0_1/SHA256SUMS',
    'research/rax_cqg/dust_collapse/p3_quelle_21_v0_1/X6_Etappe_2_12_Pruefpaket.zip',
    # Clock at event 21, archived run and separate review packages.
    'research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/colab/SHA256SUMS',
    'research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/colab/X6_Uhr_21_20261213T164502576770Z.json',
    'research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/colab/X6_Uhr_21_Colab.ipynb',
    'research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/colab/X6_Uhr_21_Colab_Nachweis.zip',
    'research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/colab/X6_Uhr_21_Drittpruefung.zip',
    'research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/colab/X6_Uhr_21_Referenz.zip',
    # Chapter I 1.2 and Chapter II section 5, exact public downloads only.
    'research/rax_cqg/dust_collapse/kapitel_i_v1_2/colab/X6_Colab_v1_2.ipynb',
    'research/rax_cqg/dust_collapse/kapitel_i_v1_2/colab/X6_Lauf_20261213T100351387155Z.json',
    'research/rax_cqg/dust_collapse/kapitel_i_v1_2/colab/X6_Drittpruefung_v1_2.zip',
    'research/sed_filter_prediction/v1/results.json',
    'research/epta_filter_v1/reference.json',
    'research/rax_cqg/dust_collapse/smoothed/full.csv',
    'research/rax_cqg/dust_collapse/smoothed/full_scores.csv',
}
BINARY_DOWNLOADS = {'.zip', '.gz', '.tgz', '.tar', '.7z', '.npz', '.npy', '.bin'}
# Only these downloads are assembled on Pages. Parts stay in the repository.
SPLIT_DOWNLOADS = {
    'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_01_Visualisierungen.zip':
        (3, 'f612e3b93c438cd0598483313518886e7d9af2b538854b86502d412a40e9b3df'),
    'research/rax_cqg/dust_collapse/p3_messimpuls_v0_1/X6_Messimpuls_Pruefpaket.zip':
        (3, 'a484c4a28e1f1b8e296a85b603e6acd10e85fe23ebdde5054129aa966aebd5a3'),
    'research/rax_cqg/dust_collapse/p3_randzustand_v0_1/X6_Randzustand_Pruefpaket.zip':
        (3, '59e97c21a8a96c041b3349675ac37bfd1b07179533b5a2f52fdb97f1a0bbe524'),
    'research/rax_cqg/dust_collapse/p3_eingangsregel_v0_1/X6_Eingangsregel_Pruefpaket.zip':
        (3, '48b66c6a76881923e43d2033c6de0ac0ab69a2d643198226e3c3ce00ce36a80b'),
    'research/rax_cqg/dust_collapse/p3_federausloeser_v0_1/X6_Federausloeser_Pruefpaket.zip':
        (3, '54afdf0e1b8215b9111bcd9f5295f1c88655a072de009bf07bf51106dfefd825'),
    'research/rax_cqg/dust_collapse/p3_winkelmessung_v0_1/X6_Winkelmessung_Pruefpaket.zip':
        (2, '24ec325957a8552a8f85aaf08b47979f52e9b671df6e2aa9e3a60bfde69d8c47'),
    'research/rax_cqg/dust_collapse/p3_zeiteichung_v0_1/X6_Zeiteichung_Pruefpaket.zip':
        (2, 'aaf989791ad731483ecb04a9f80510e3df45d537d03c735ccaa543a35a43d2b3'),
    'research/rax_cqg/dust_collapse/p3_impulsuebergabe_v0_1/X6_Uebergabe_Pruefpaket.zip':
        (2, '312d0ff97081c7d9a3913e6d27eda4ea142ae05bcf35e2c7918ee036fdfd847c'),
    'research/rax_cqg/dust_collapse/p3_schaltung_v0_1/X6_Schaltung_Pruefpaket.zip':
        (2, '0ee88f7abe9f2e8a497ba8901c108072a4965a592c6dfdc96f70754fc51d88b9'),
    'research/rax_cqg/dust_collapse/kapitel_i_v1_2/X6_Kapitel_I_II_Pruefpaket_v1_2.zip':
        (6, 'cc654aa08bd21e09cec0c5bb79dfaa63176b5849ac2ee044ce85f192d6eb25af'),
    'research/rax_cqg/dust_collapse/kapitel_i_v1_1/X6_Kapitel_I_Pruefpaket_v1_1.zip':
        (4, 'ec6735471b8bb914ec4042a73826ea5e8094906b54d96b9ad78f36e8a3fe5786'),
    'research/rax_cqg/dust_collapse/p3_gewichte_v0_1/X6_Gewichte_Pruefpaket.zip':
        (4, 'b68e26e5c8f3ece9e541cfb23a9da14393dcdcae3d1f606088c22953e0bdacff'),
    'research/rax_cqg/dust_collapse/p3_herkunft_v0_1/X6_Herkunft_Pruefpaket.zip':
        (4, '6ec4043cd2c4b242ec74a63caffc6f4767ecc254cc1915956fb4d879b0f9fc53'),
    'research/rax_cqg/dust_collapse/p3_entscheidung_v0_1/X6_Entscheidung_Pruefpaket.zip':
        (3, 'aca70d72cd9b46288a321e9f925aef8c6ac080670a5cb3da49d5afcc4ec9981b'),
    'research/rax_cqg/dust_collapse/p3_vergleich_v0_1/X6_Vergleich_Pruefpaket.zip':
        (2, 'ad24ff51c00b0fbf8611ad83edeae28fbf37b6323eeea06b8b8260891908f367'),
    'research/rax_cqg/dust_collapse/p3_randbindung_v0_1/X6_Randbindung_Pruefpaket.zip':
        (2, 'cdbef31fcc283f9f5bfa4238ed2d2c0bbd6072bb6caed9179d422f6b49c19e55'),
    'research/rax_cqg/dust_collapse/packages/CST_DUST_Fuenf_Zeugenfaktoren_Reproduktion.zip':
        (2, 'eedbf1e1818c48a805ec0b060c713ee71b8d81d20167927c7a43e12702044032'),
}
LITERAL = re.compile(r'''(["'`])([^"'`\r\n]+)\1''')
CSS_URL = re.compile(r'''url\(\s*(["']?)([^)"']+)\1\s*\)''', re.I)
ATTRIBUTE = re.compile(r'''([^\s/=>]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?''', re.S)


class BuildError(ValueError):
    pass


def href_span(start_tag):
    """Tokenize complete attributes, never matching href text inside a value."""
    begin = re.match(r'<\s*[^\s/>]+', start_tag).end()
    matches = [m for m in ATTRIBUTE.finditer(start_tag, begin) if m.group(1).lower() == 'href']
    if len(matches) != 1:
        raise BuildError('Expected exactly one navigational href')
    match = matches[0]
    for group in (2, 3):
        if match.group(group) is not None:
            return match.span(group)
    raise BuildError('Navigational href must be quoted')


def local_path(value, source, base=None):
    """Resolve project URLs only; leave other sites and backend endpoints alone."""
    value = html.unescape(value)
    if base is not None:
        document_url = f'https://{SITE_HOST}{PROJECT_PATH}{source}'
        value = urljoin(urljoin(document_url, html.unescape(base)), value)
    u = urlsplit(value)
    if not u.path:
        return None
    if u.scheme or u.netloc:
        if u.scheme not in {'http', 'https'} or u.netloc != SITE_HOST:
            return None
        if not u.path.startswith(PROJECT_PATH):
            return None
        path = unquote(u.path[len(PROJECT_PATH):])
    elif u.path.startswith('/'):
        if not u.path.startswith(PROJECT_PATH):
            return None
        path = unquote(u.path[len(PROJECT_PATH):])
    else:
        path = posixpath.join(posixpath.dirname(source), unquote(u.path))
    path = posixpath.normpath(path)
    if path == '..' or path.startswith('../') or path.startswith('/') or '\x00' in path:
        raise BuildError(f'Unsafe local URL in {source}: {value}')
    return '' if path == '.' else path


class Page(HTMLParser):
    """Keep original markup and record only navigational href replacement spans."""
    def __init__(self, text):
        super().__init__(convert_charrefs=False)
        self.offsets = [0] + [m.end() for m in re.finditer('\n', text)]
        self.links = []
        self.resources = []
        self.scripts = []
        self.in_script = False
        self.base = None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'base' and self.base is None and attrs.get('href'):
            self.base = attrs['href']
        if tag == 'script':
            self.in_script = True
        if tag in {'a', 'area'} and attrs.get('href'):
            value_start, value_end = href_span(self.get_starttag_text())
            line, col = self.getpos()
            start = self.offsets[line - 1] + col
            self.links.append((start + value_start, start + value_end, attrs['href']))
        if tag in {'script', 'img', 'iframe', 'audio', 'video', 'source', 'embed', 'input'}:
            if attrs.get('src'):
                self.resources.append(attrs['src'])
        if tag == 'video' and attrs.get('poster'):
            self.resources.append(attrs['poster'])
        if tag == 'object' and attrs.get('data'):
            self.resources.append(attrs['data'])
        if tag == 'link' and set(attrs.get('rel', '').split()) & {
                'stylesheet', 'icon', 'preload', 'modulepreload', 'manifest'}:
            if attrs.get('href'):
                self.resources.append(attrs['href'])
        if attrs.get('srcset'):
            if 'data:' in attrs['srcset']:
                raise BuildError('Inline srcset data needs an explicit parser rule')
            self.resources.extend(item.strip().split()[0] for item in attrs['srcset'].split(',') if item.strip())
        if attrs.get('style'):
            self.resources.extend(m.group(2).strip() for m in CSS_URL.finditer(attrs['style']))

    handle_startendtag = handle_starttag

    def handle_endtag(self, tag):
        if tag == 'script':
            self.in_script = False

    def handle_data(self, data):
        if self.in_script:
            self.scripts.append(data)


def tracked_files(root):
    entries = subprocess.check_output(['git', 'ls-files', '--stage', '-z'], cwd=root)
    paths = set()
    for row in entries.split(b'\0'):
        if not row:
            continue
        metadata, raw_path = row.split(b'\t', 1)
        mode, _oid, stage = metadata.decode().split()
        name = raw_path.decode('utf-8')
        if mode not in {'100644', '100755'} or stage != '0':
            raise BuildError(f'Only regular tracked files are supported: {name} ({mode})')
        path = PurePosixPath(name)
        if path.is_absolute() or '..' in path.parts:
            raise BuildError(f'Unsafe tracked path: {name}')
        current = root
        for part in path.parts:
            current = current / part
            if current.is_symlink():
                raise BuildError(f'Symlink in tracked path: {name}')
        if not stat.S_ISREG(current.stat().st_mode):
            raise BuildError(f'Missing regular tracked file: {name}')
        paths.add(name)
    return paths


def repository_url(path, revision, directory=False, query='', fragment=''):
    kind = 'tree' if directory else ('raw' if PurePosixPath(path).suffix.lower() in BINARY_DOWNLOADS else 'blob')
    url = f'https://github.com/{REPOSITORY}/{kind}/{revision}/{quote(path, safe="/")}'
    return urlunsplit((*urlsplit(url)[:3], query, fragment))


def check_size(estimate, max_bytes):
    """Apply both thresholds to the final TAR estimate, including the build record."""
    if estimate > max_bytes:
        raise BuildError(f'Pages size gate: {estimate} estimated bytes > {max_bytes}')
    if estimate < WARNING_BYTES:
        return
    message = (f'Estimated Pages archive {estimate:,} bytes has reached the '
               f'{WARNING_BYTES / 1_000_000:g} MB warning threshold. '
               f'{max_bytes - estimate:,} bytes remain before the {max_bytes:,}-byte limit.')
    if os.environ.get('GITHUB_ACTIONS') != 'true':
        print(f'WARNING: {message}', file=sys.stderr)
        return
    print(f'::warning title=X6 Pages size::{message}')
    summary = os.environ.get('GITHUB_STEP_SUMMARY')
    if summary:
        try:
            with open(summary, 'a', encoding='utf-8') as stream:
                stream.write(f'\n### X6 Pages size warning\n\n{message}\n')
        except OSError as exc:
            print(f'Could not append the Pages warning to the job summary: {exc}', file=sys.stderr)


def build(root, output, revision, max_bytes=MAX_BYTES, runtime_files=RUNTIME_FILES,
          split_downloads=SPLIT_DOWNLOADS):
    if Path(output).is_symlink():
        raise BuildError('Output must be a new directory, not a symlink')
    root, output = Path(root).resolve(), Path(output).resolve()
    if output == root or output.is_relative_to(root) or output.exists():
        raise BuildError('Output must be a new directory outside the repository')
    if not re.fullmatch(r'[0-9a-f]{40}', revision) or max_bytes <= 0:
        raise BuildError('Expected a full commit SHA and a positive byte budget')
    tracked = tracked_files(root)
    missing = set(runtime_files) - tracked
    if missing:
        raise BuildError('Missing declared runtime files: ' + ', '.join(sorted(missing)))
    directories = {str(p) for name in tracked for p in PurePosixPath(name).parents if str(p) != '.'}
    selected = {name for name in tracked if (
        PurePosixPath(name).suffix.lower() in WEB_SUFFIXES
        or PurePosixPath(name).parts[0] in WEB_DIRECTORIES
        or name in ROOT_FILES or name in runtime_files)}
    selected = {p for p in selected if not any(part.startswith('.') for part in PurePosixPath(p).parts) or p == '.nojekyll'}
    source_bytes, pages = {}, {}
    pending = list(sorted(selected))
    while pending:
        name = pending.pop()
        data = (root / name).read_bytes()
        source_bytes[name] = data
        suffix = PurePosixPath(name).suffix.lower()
        required, scripts, base = [], [], None
        if suffix in {'.html', '.htm'}:
            page = Page(data.decode('utf-8'))
            pages[name] = page
            base = page.base
            required.extend(page.resources)
            scripts.extend(page.scripts)
        elif suffix in {'.js', '.mjs'}:
            scripts.append(data.decode('utf-8'))
        elif suffix == '.css':
            required.extend(m.group(2).strip() for m in CSS_URL.finditer(data.decode('utf-8')))
        # Include existing literal module/data dependencies as a supplement to the
        # explicit dynamic-runtime inventory. Export filenames are not resources.
        for script in scripts:
            for match in LITERAL.finditer(script):
                value = match.group(2)
                if '${' in value or '<' in value or len(value) > 1000:
                    continue
                try:
                    target = local_path(value, name, base)
                except ValueError:
                    continue  # A JS string need not be a URL (e.g. an export label).
                if target in tracked:
                    required.append(value)
        for value in required:
            target = local_path(value, name, base)
            if target is None:
                continue
            if target not in tracked:
                raise BuildError(f'Missing runtime resource: {name} -> {value}')
            if target not in selected:
                selected.add(target)
                pending.append(target)
    rendered, rewritten, preexisting_missing = {}, [], []
    verified_downloads = {}
    for name, (count, digest) in split_downloads.items():
        parts = [f'{name}.{i:03d}' for i in range(1, count + 1)]
        if (count < 2 or name in tracked or name in directories or not name.endswith('.zip')
                or not set(parts).issubset(tracked)):
            raise BuildError(f'Missing parts or conflicting download: {name}')
        for part in parts:
            source_bytes[part] = (root / part).read_bytes()
        data = b''.join(source_bytes[part] for part in parts)
        if hashlib.sha256(data).hexdigest() != digest:
            raise BuildError(f'Download SHA-256 mismatch: {name}')
        rendered[name] = data
        verified_downloads[name] = digest
    for name in sorted(selected):
        data = source_bytes[name]
        if name in pages:
            text = data.decode('utf-8')
            for start, end, value in reversed(pages[name].links):
                target = local_path(value, name, pages[name].base)
                if target is None:
                    continue
                if target in selected or target in verified_downloads or posixpath.join(target, 'index.html') in selected:
                    continue
                if target not in tracked and target not in directories:
                    preexisting_missing.append({'source': name, 'href': value})
                    continue
                u = urlsplit(html.unescape(value))
                url = repository_url(target, revision, target in directories, u.query, u.fragment)
                text = text[:start] + html.escape(url, quote=True) + text[end:]
                rewritten.append({'source': name, 'href': value, 'url': url})
            data = text.encode('utf-8')
        rendered[name] = data
    content_bytes = sum(len(data) for data in rendered.values())
    report = {
        'schema': 'x6.pages-build/1', 'source_commit': revision,
        'files': len(rendered) + 1, 'html_pages': len(pages),
        'content_bytes': content_bytes, 'tar_upper_estimate_bytes': 0,
        'warning_bytes': WARNING_BYTES, 'maximum_bytes': max_bytes,
        'rewritten_navigation_links': len(rewritten),
        'preexisting_unresolved_navigation_links': sorted(preexisting_missing, key=lambda x: (x['source'], x['href'])),
        'runtime_files': sorted(runtime_files),
        'download_sha256': verified_downloads,
        'source_files_modified': False,
    }
    output_directories = {str(p) for name in rendered for p in PurePosixPath(name).parents if str(p) != '.'}
    # Bound TAR/PAX headers for every file AND directory. Include the actual
    # serialized build record; its historical-link list has no fixed size.
    for _ in range(8):
        record = (json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + '\n').encode()
        estimate = content_bytes + len(record) + (len(rendered) + len(output_directories) + 2) * 8192 + 10240
        if estimate == report['tar_upper_estimate_bytes']:
            break
        report['tar_upper_estimate_bytes'] = estimate
    else:
        raise BuildError('Unable to stabilize build-record size')
    check_size(estimate, max_bytes)
    rendered['site-build.json'] = record
    output.mkdir(parents=True)
    for name, data in rendered.items():
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    for name, data in source_bytes.items():
        if hashlib.sha256((root / name).read_bytes()).digest() != hashlib.sha256(data).digest():
            raise BuildError(f'Source changed during build: {name}')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--max-bytes', type=int, default=MAX_BYTES)
    args = parser.parse_args()
    revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    report = build(ROOT, args.output, revision, args.max_bytes)
    print(json.dumps({k: v for k, v in report.items() if k != 'preexisting_unresolved_navigation_links'}, sort_keys=True))
    print('Pre-existing unresolved navigation links:', len(report['preexisting_unresolved_navigation_links']))


if __name__ == '__main__':
    main()
