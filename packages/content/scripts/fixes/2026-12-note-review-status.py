"""Set `review_status` on every study note (audit item C1, 9 Dec 2026).

Rule (conservative):
  * source_checked — the note was written by a builder script that asserts every quoted shloka line
    verbatim (spacing/dandas aside) against a saved source witness before writing, the current file is
    byte-identical to that script's output (checked 9 Dec 2026 by re-running each builder: no diff), and
    the note quotes at least one shloka. Builders: 2026-12-at-notes.py, 2026-12-at-notes-2.py,
    2026-12-sa2-notes.py, 2026-12-sa2-sharira-indriya-notes.py, 2026-12-sa2-nidana-vimana-notes.py,
    2026-12-sw-notes.py, 2026-12-ks-paper2-units-17-24.py (ks2_notes_lib), 2026-12-ks-sanskrit-y1-notes.py
    (ks_sn_notes_lib), 2026-12-rb-notes-13-37.py (rb_notes_lib), 2026-12-rs-paper1-notes.py (rs_notes_lib),
    2026-12-rs-paper2-notes.py (rs2_notes_lib).
  * ai_drafted — everything else: legacy/hand-written notes, notes whose builder copies shlokas from repo
    data without a separate assertion (dg-notes, rb-notes 1-12, samhita intros, Bhavaprakasha overview),
    and asserted-builder notes that quote no shloka (forensic/legal/modern-only topics).
  * expert_reviewed — never set here; only by a named reviewer (reviewed_by).

The builders above do not write `review_status`, so re-running one drops the field and validation fails
("missing review_status"): re-run this script afterwards. Idempotent.
"""
import json
import os

DATA = os.path.join(os.path.dirname(__file__), "..", "..", "data", "notes")

SOURCE_CHECKED = {
    "note.at.01-agada-tantra-visha-paribhasha-utpatti",
    "note.at.02-visha-dasha-guna",
    "note.at.03-visha-bheda-sthavara-jangama-kritrima",
    "note.at.04-sthavara-visha-dasha-adhishthana",
    "note.at.05-visha-vega",
    "note.at.06-jangama-visha-adhishthana-lakshana",
    "note.at.07-sarpa-visha-darvikara-mandali-rajimanta",
    "note.at.08-dushi-visha",
    "note.at.09-gara-visha-kritrima",
    "note.at.10-viruddha-ahara",
    "note.at.11-chaturvimshati-upakrama",
    "note.at.12-visha-chikitsa-siddhanta",
    "note.at.13-visha-upadrava-drug-occupational-toxicity",
    "note.at.15-visha-dermatological-manifestations",
    "note.at.16-agada-yoga-therapeutic-utility",
    "note.at.17-madya-madatyaya-substance-abuse-ndps",
    "note.at.18-agada-tantra-cancer-perspectives",
    "note.at.20-vaidya-sadvritta-ethics-negligence-cpa",
    "note.at.25-environmental-toxicology-vishakta-vayu-jala-bhumi",
    "note.at.29-sthavara-visha-plant-poisons-cardiac-neuro-irritant",
    "note.kriya-sharir.10-ayurveda-mool-siddhanta",
    "note.kriya-sharir.11-ashraya-ashrayi-bhava",
    "note.kriya-sharir.12-upadhatu-stanya-artava-tvak",
    "note.kriya-sharir.13-indriya-vigyan",
    "note.kriya-sharir.14-manas",
    "note.kriya-sharir.15-atma",
    "note.kriya-sharir.16-nidra-swapna",
    "note.kriya-sharir.17-haemopoietic-system-rakta-dhatu",
    "note.kriya-sharir.18-immunity-vyadhikshamatva-bala-ojas",
    "note.kriya-sharir.19-cardiovascular-physiology-hridaya-rasa-samvahana",
    "note.kriya-sharir.20-muscle-physiology-mamsa-dhatu",
    "note.kriya-sharir.21-adipose-tissue-meda-dhatu",
    "note.kriya-sharir.22-reproductive-physiology-shukra-artava",
    "note.kriya-sharir.23-physiology-of-excretion-mutra-sveda-purisha",
    "note.kriya-sharir.24-special-senses-sleep-dreams-indriya-nidra-svapna",
    "note.rb.13-itihasa-rasashala",
    "note.rb.14-adharbhuta-siddhanta",
    "note.rb.15-yantra-upakarana",
    "note.rb.16-puta-musha-koshthi",
    "note.rb.17-rasa-varga-paribhasha",
    "note.rb.18-maharasa-abhraka-makshika-shilajatu",
    "note.rb.19-uparasa-sadharana-rasa",
    "note.rb.20-dhatu-swarna-rajata-tamra-loha-naga-vanga-yashada",
    "note.rb.21-sudha-varga-ratna-pishti",
    "note.rb.22-rasa-dravya-desirable-sasyaka-kasisa-gauripashana",
    "note.rb.23-rasa-dravya-nice-to-know-ratna-uparatna",
    "note.rb.24-kalpana-sharkara-gudapaka-lavana-kshara-ayaskriti-lepa",
    "note.rb.25-chaturvidha-rasayana-kharaliya-parpati-kupipakva-pottali",
    "note.rb.28-aushadhi-prayoga-vigyana-prashasta-bheshaja",
    "note.rb.29-single-drug-guduchi-amalaki-bhallataka-gandhaka-gairika",
    "note.rb.30-bhasma-shuddha-pishti-prayoga",
    "note.rb.31-aushadhi-kalpa-rasa-yoga",
    "note.rb.32-aushadhi-kalpa-herbal-compound-formulations",
    "note.rb.34-anupana-prayoga",
    "note.rb.36-rational-prescription-dispensing-pharmacovigilance",
    "note.rs.01-shariropakramaniya",
    "note.rs.02-paribhasha-sharira",
    "note.rs.03-garbha-sharira",
    "note.rs.04-asthi-sharira",
    "note.rs.05-sandhi-sharira",
    "note.rs.06-snayu-sharira",
    "note.rs.07-peshi-sharira",
    "note.rs.08-kesha-danta-nakha-sharira",
    "note.rs.10-pramana-sharira-anguli-anjali",
    "note.rs.11-koshtha-ashaya-sharira-koshthanga",
    "note.rs.12-sira-sharira-sapta-shata-avedhya",
    "note.rs.13-dhamani-sharira-chaturvimshati",
    "note.rs.14-srotas-sharira-mula-viddha-lakshana",
    "note.rs.15-kala-sharira-sapta-kala",
    "note.rs.16-indriya-sharira-pancha-panchaka",
    "note.rs.17-twacha-sharira-sapta-twak",
    "note.rs.18-marma-sharira-saptottara-shata",
    "note.sa2.in01-varnasvariya-prakriti-vikriti-varna-svara",
    "note.sa2.in02-pushpitaka-arishta-gandha-rasa",
    "note.sa2.in03-parimarshaniya-sparsha-arishta",
    "note.sa2.in04-indriyanika-indriya-arishta",
    "note.sa2.in05-purvarupiya-asadhya-purvarupa-svapna",
    "note.sa2.in06-katamanishaririya-asadhya-rogi-lakshana",
    "note.sa2.in07-pannarupiya-chaya-prabha-arishta",
    "note.sa2.in08-avakshirasiya-pratichhaya-mukha-chesta-arishta",
    "note.sa2.in09-yasyashyavanimittiya-roga-arishta",
    "note.sa2.in10-sadyomaraniya-sadyo-marana-lakshana",
    "note.sa2.in11-anujyotiya-kala-maryada-arishta-paribhasha",
    "note.sa2.in12-gomayachurniya-duta-shakuna-arogya-lakshana",
    "note.sa2.ni01-jvara-nidana",
    "note.sa2.ni02-raktapitta-nidana",
    "note.sa2.ni03-gulma-nidana",
    "note.sa2.ni04-prameha-nidana",
    "note.sa2.ni05-kushtha-nidana",
    "note.sa2.ni06-shosha-nidana",
    "note.sa2.ni07-unmada-nidana",
    "note.sa2.ni08-apasmara-nidana",
    "note.sa2.sha01-katidhapurushiya-purusha-chaturvimshati-tattva",
    "note.sa2.sha02-atulyagotriya-shukra-garbha-vikriti",
    "note.sa2.sha03-khuddika-garbhavakranti-shad-garbhakara-bhava",
    "note.sa2.sha04-mahati-garbhavakranti-masanumasika-vriddhi-sattva",
    "note.sa2.sha05-purushavichaya-loka-purusha-samya-moksha",
    "note.sa2.sha06-shariravichaya-sharira-dhatu-samya-garbha-poshana",
    "note.sa2.sha07-sharirasankhya-tvak-asthi-pranayatana-anjali-pramana",
    "note.sa2.sha08-jatisutriya-garbhadhana-garbhini-paricharya-jatakarma",
    "note.sa2.su13-sneha-adhyaya",
    "note.sa2.su14-sveda-adhyaya",
    "note.sa2.su15-upakalpaniya-adhyaya",
    "note.sa2.su16-chikitsaprabhritiya-adhyaya",
    "note.sa2.su17-kiyantahshirasiya-adhyaya",
    "note.sa2.su18-trishothiya-adhyaya",
    "note.sa2.su19-ashtodariya-adhyaya",
    "note.sa2.su20-maharoga-adhyaya",
    "note.sa2.su21-ashtauninditiya-adhyaya",
    "note.sa2.su22-langhanabrimhaniya-adhyaya",
    "note.sa2.su23-santarpaniya-adhyaya",
    "note.sa2.su24-vidhishonitiya-adhyaya",
    "note.sa2.su25-yajjahpurushiya-adhyaya",
    "note.sa2.su26-atreyabhadrakapyiya-adhyaya",
    "note.sa2.su27-annapanavidhi-adhyaya",
    "note.sa2.su28-vividhashitapitiya-adhyaya",
    "note.sa2.su29-dashapranayataniya-adhyaya",
    "note.sa2.su30-arthedashamahamuliya-adhyaya",
    "note.sa2.vi01-rasa-vimana",
    "note.sa2.vi02-trividha-kukshiya",
    "note.sa2.vi03-janapadodhvamsaniya",
    "note.sa2.vi04-trividha-roga-vishesha-vijnaniya",
    "note.sa2.vi05-sroto-vimana",
    "note.sa2.vi06-roganika-vimana",
    "note.sa2.vi07-vyadhita-rupiya",
    "note.sa2.vi08-rogabhishagjitiya",
    "note.sanskrit.13-visheshana-visheshya",
    "note.sanskrit.paper-2.part-b.01-ayurveda-itihas",
    "note.sw.01-swastha-swasthya",
    "note.sw.02-dinacharya",
    "note.sw.03-ratricharya-nidra-brahmacharya",
    "note.sw.04-ritucharya",
    "note.sw.05-roganutpadaniya-vega",
    "note.sw.06-sadvritta",
    "note.sw.07-ahara-poshana",
    "note.sw.08-rasayana-for-swastha",
    "note.sw.09-yoga-ashtanga-asana-pranayama-shatkarma",
    "note.sw.11-janapadodhvamsa-epidemiology",
    "note.sw.12-environmental-health",
    "note.sw.13-disaster-management",
    "note.sw.14-occupational-health",
    "note.sw.15-school-health-services",
    "note.sw.16-disinfection",
    "note.sw.17-primary-health-care",
    "note.sw.18-mch-immunisation",
    "note.sw.19-family-welfare-programme",
    "note.sw.20-preventive-geriatrics",
    "note.sw.21-who-international-health-agencies",
    "note.sw.22-vital-statistics",
    "note.sw.23-health-administration",
    "note.sw.24-national-health-programmes",
    "note.sw.25-national-health-policy",
}


def main() -> None:
    counts: dict[str, int] = {}
    for name in sorted(os.listdir(DATA)):
        if not name.endswith(".json"):
            continue
        path = os.path.join(DATA, name)
        with open(path, encoding="utf8") as f:
            doc = json.load(f)
        if doc.get("review_status") == "expert_reviewed":
            status = "expert_reviewed"  # set by a reviewer; never downgrade
        else:
            status = "source_checked" if doc["content_id"] in SOURCE_CHECKED else "ai_drafted"
        out = {}
        for k, v in doc.items():
            if k == "review_status":
                continue
            out[k] = v
            if k == "title":
                out["review_status"] = status
        with open(path, "w", encoding="utf8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
            f.write("\n")
        counts[status] = counts.get(status, 0) + 1
    missing = SOURCE_CHECKED - {n[:-5] for n in os.listdir(DATA)}
    assert not missing, missing
    print(counts)


if __name__ == "__main__":
    main()
