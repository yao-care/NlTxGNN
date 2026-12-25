#!/usr/bin/env python3
"""藥物頁的「在地仿單（SmPC）」區塊 —— NlTxGNN 薄殼（2026-12-25 建；30 站的第一個試點站）。

共用程式在母 repo `.claude/local_smpc_lib.py`，由 .claude/sync_site_tools.py 同步到
`tools/txgnn/.claude/local_smpc_lib.py`；本檔只給一份設定（adapter 名、語言、段落的在地字樣、
從許可證快照取哪個欄位當鍵、頁面文字），不重複實作抓取、切段、節錄、gate。

為什麼選鋪 4.1（Therapeutische indicaties），不是 5.1（Farmacodynamische eigenschappen）：
  (1) 本站藥物頁已經有一個作用機轉區塊，取自**美國 FDA 仿單**（2026-11-19 起）。荷蘭 SmPC 的 5.1
      講的也是作用機轉與藥效學，兩段會講同一件事，差別只在語言——加上去是重複，不是差異化。
  (2) 4.1 是「這個藥在荷蘭核准治什麼」，頁面上目前沒有任何地方講：快速總覽的「原適應症」格寫的是
      「Niet vermeld in de lokale gegevens」（許可證快照只有登記號與狀態，沒有適應症文字）。
      補 4.1 等於把頁面自己承認缺的那塊事實補上。
  (3) 核准適應症是各國真的會不一樣的東西（同一個成分在荷蘭與美國核准的適應症不同很常見），
      所以它是 30 站之間最不會重複的一段文字。
  不翻譯：原文本來就是荷蘭文（本站語言），所以 2026-11-19 的「當地語言摘要＋英文原文」與
  auto_translate、譯文 gate 一律不跑，也不相依 claude CLI。

鍵：`snapshots/nl_licenses.json.gz` 的 own（CBG 登記號「RVG 100915」、EU 集中許可「EU/1/04/298」）
  → CBG metadata.csv 完全比對。對不到就列進待查清單，不做名稱比對（母 CLAUDE.md「讀不到資料就停」）。

用法：
  python3 scripts/build_local_smpc_reviews.py --cache <目錄> [--dry-run] [--out x.json] [藥 ...]
  python3 scripts/build_local_smpc_reviews.py --list     # 只列公開頁有沒有區塊（不連網）
  python3 scripts/build_local_smpc_reviews.py --check    # gate 用（不連網）
  python3 scripts/build_local_smpc_reviews.py --cache <目錄> --verify   # 對原始 PDF 重新切段複查
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "txgnn" / ".claude"))
import local_smpc_lib as L  # noqa: E402

DOCS = ROOT / "docs"

CFG = {
    "site": "NlTxGNN",
    "label": "在地仿單（SmPC）區塊",
    "adapter": "cbg",
    "lang": "nl",
    "prefix": "nl-lsmpc",
    "key_name": "CBG-registratienummer",
    "heading": "## Goedgekeurde indicaties in Nederland",
    # 插入位置：細胞毒性／安全性段之前（跟 scripts/sync_license_tables.py 的 ADD_BEFORE 同一順序）
    "before": [r"^## Cytotoxiciteit\b", r"^## Veiligheidsoverwegingen\b", r"^## Veiligheidsaspecten\b",
               r"^## Conclusie en vervolgstappen\b", r"^## Controlelogboek\b", r"^## Disclaimer\b"],
    "section": "4.1 Therapeutische indicaties",
    # 荷蘭 SmPC 的段落標題（pdftotext 常把編號與標題拆成兩行；有的檔在標題前有換頁字元 \x0c；
    # 少數舊格式只寫「Indicaties」，例 GlucaGen RVG 02011）
    "head_re": re.compile(r"^[ \t\x0c]*4[.,]?1[.)]?[ \t]*\n?\s*(?:Therapeutische\s+)?[Ii]ndicaties?[ \t]*:?[ \t]*$", re.M),
    "next_re": re.compile(r"^[ \t\x0c]*4[.,]?2[.)]?(?:[ \t]|\n)", re.M),
    "excerpt_opts": {"min_len": 60, "max_sent": 4, "max_len": 700, "hard_max": 1100,
                     "max_lines": 8, "min_total": 8},
    # 頁首頁尾（CBG 的 module 檔常把這些印在 4.1 中間）：不是段落內容，節錄要跳過
    "junk_re": re.compile(r"^(?:rvg\s*\d|MODULE\s+[IVX]|1\.3\.1\b|Datum\s*:|Bladzijde\s*:|:\s*\d+$|Pagina\s*\d|Page\s*\d|Versie\s*\d|SPC\s+\d)", re.I),
    # 節錄要真的是適應症內容（程式判定，不靠人讀）
    "indication_words": re.compile(
        r"geïndiceerd|geindiceerd|indicatie|behandeling|behandelen|preventie|profylaxe|voorkom|verlicht|"
        r"symptomatisch|bestemd voor|aangewezen|anticonceptie|diagnost|anesthesie|verdoving|pijnstill|"
        r"substitutie|supplet|vaccinatie|immunisatie|therapie|toegepast|gebruikt (?:bij|voor|als)|"
        r"bij (?:patiënten|volwassenen|kinderen)|wordt gebruikt|ter (?:behandeling|preventie|vervanging)", re.I),
    # 2026-12-25：原條件（上面）不動，另加一組——4.1 常常只是一串病名（amlodipine「Hypertensie.」、
    # propranolol「angina pectoris」），沒有任何「geïndiceerd／behandeling」字樣。那種也算合法的適應症文字，
    # 只要不是別的段落的內容（劑量、禁忌、警告）就收。
    "not_indication": re.compile(r"^\s*(?:Dosering|Contra-?indicaties|Overgevoeligheid voor|Niet (?:gebruiken|toedienen)|"
                                 r"Bijzondere waarschuwingen|Wijze van toediening|De aanbevolen dosis)", re.I),
    "snapshot": ROOT / "snapshots" / "nl_licenses.json.gz",
    "snapshot_key": "own",
    "drugs_dir": DOCS / "_drugs",
    "reviews_file": DOCS / "_data" / "drug_reviews.json",
    "uncertain_file": DOCS / "_data" / "drug_reviews_uncertain.json",
    # 切段結果（整段 4.1 原文＋來源 PDF 的 sha256）：gate 用它把區塊重算一次；--verify 會對原始 PDF 複查
    "sections_file": ROOT / "config" / "local_smpc_sections.json",
    "uncertain_source": "local smpc",
    "uncertain_issue": "Geen Nederlandse SmPC-rubriek 4.1 te vinden voor deze pagina",
    # 文件是不是荷蘭文（EMA 的 `_nl.pdf` 有時其實送出英文版）：取不到段落時用來寫清楚原因
    # 文件是不是荷蘭文（EMA 的 `_nl.pdf` 有時其實送出英文版）：取不到段落時用來寫清楚原因
    "doc_lang_re": re.compile(r"SAMENVATTING VAN DE PRODUCTKENMERKEN|Therapeutische indicaties|"
                              r"Dosering en wijze van toediening", re.I),
    "max_candidates": 6,
    "via": "CBG-MEB Geneesmiddeleninformatiebank, metadata.csv + SmPC-PDF",
    # 頁面文字（荷蘭文；全部由程式填）
    "lead": ("De onderstaande tekst is letterlijk overgenomen uit rubriek {section} van de Nederlandse "
             "samenvatting van de productkenmerken (SmPC) van {product} (registratienummer {licence_id}), "
             "zoals gepubliceerd door het {regulator}. Het gaat om de in Nederland goedgekeurde indicatie van "
             "dit geneesmiddel zelf — niet om een voorspelling op deze pagina. Andere producten met dezelfde "
             "werkzame stof kunnen een andere goedgekeurde indicatie hebben."),
    "tail": ("Bron: [{title}]({url}), rubriek {section}; registratienummer {licence_id}; "
             "SmPC bijgewerkt op {doc_date}; geraadpleegd op {accessed}."),
    "source_title": "{product} — SmPC ({regulator})",
    "summary": "Rubriek {section} van de Nederlandse SmPC van {product} als citaat toegevoegd",
    "finding": ("頁面原本沒有荷蘭核准適應症的原文（快速總覽的原適應症格寫「Niet vermeld in de lokale gegevens」）。"
                "核准適應症是藥品本身的事實、不是模型預測，依 CBG-MEB 的荷蘭文 SmPC 4.1 原文節錄補上一個區塊，"
                "附可點的出處、登記號、SmPC 更新日與取用日期。模型預測、證據等級與其他正文不動。"),
    "note": ("De goedgekeurde indicatie stond niet in de gegevens die voor dit rapport zijn samengesteld; "
             "deze rubriek citeert rubriek {section} van de Nederlandse SmPC bij {regulator}."),
    "method": "scripts/build_local_smpc_reviews.py（2026-12-25 建；共用程式 tools/txgnn/.claude/local_smpc_lib.py）",
    "reason_no_candidate": ("geen Nederlandstalige SmPC met één werkzame stof bij de {n} CBG-registratienummers "
                            "van dit geneesmiddel (combinatiepreparaten en Engelstalige SmPC's worden niet gebruikt)"),
    "reason_no_section": "in de gevonden Nederlandse SmPC's staat geen bruikbare rubriek {section}",
}


def gate_errors():
    """gate（scripts/check_seo_docs.py）用。"""
    return L.gate_errors(CFG)


if __name__ == "__main__":
    sys.exit(L.main(CFG))
