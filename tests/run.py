#!/usr/bin/env python3
import subprocess
import sys

MORPH_TESTS = [
    # Particles
    ("ur", "^ur/ur<prt><neg>$"),
    ("ad", "^ad/ad<prt><irr>$"),
    ("rad", "^rad/rad<prt><fut>$"),
    ("ar", "^ar/ar<pr>/ar<prt><impf>$"),
    # Prepositions (short forms)
    ("d", "^d/d<pr>$"),
    ("dar", "^dar/dar<pr>$"),
    ("ddu", "^ddu/ddu<pr>$"),
    ("f", "^f/f<pr>$"),
    ("gr", "^gr/gr<pr>$"),
    ("ɣ", "^ɣ/ɣ<pr>$"),
    ("i", "^i/i<pr>$"),
    ("n", "^n/n<pr>$"),
    ("nnig", "^nnig/nnig<pr>$"),
    ("s", "^s/s<pr>$"),
    ("zɣ", "^zɣ/zɣ<pr>$"),
    # Independent pronouns
    ("nkki", "^nkki/nkki<prn><pers><p1><sg>$"),
    ("kyyi", "^kyyi/kyyi<prn><pers><p2><sg><m>$"),
    ("kmmi", "^kmmi/kmmi<prn><pers><p2><sg><f>$"),
    ("ntta", "^ntta/ntta<prn><pers><p3><sg><m>$"),
    ("nttat", "^nttat/nttat<prn><pers><p3><sg><f>$"),
    ("nkni", "^nkni/nkni<prn><pers><p1><pl>$"),
    ("knni", "^knni/knni<prn><pers><p2><pl><m>$"),
    ("knninti", "^knninti/knninti<prn><pers><p2><pl><f>$"),
    ("ntni", "^ntni/ntni<prn><pers><p3><pl><m>$"),
    ("nttnti", "^nttnti/nttnti<prn><pers><p3><pl><f>$"),
    # Core nouns (EL=<free>, EA=<ann>)
    ("argaz", "^argaz/argaz<n><m><sg><free>$"),
    ("urgaz", "^urgaz/argaz<n><m><sg><ann>$"),
    ("irgazn", "^irgazn/argaz<n><m><pl><free>$"),
    ("tamɣart", "^tamɣart/tamɣart<n><f><sg><free>$"),
    ("tmɣart", "^tmɣart/tamɣart<n><f><sg><ann>$"),
    ("timɣarin", "^timɣarin/tamɣart<n><f><pl><free>$"),
    ("afus", "^afus/afus<n><m><sg><free>$"),
    ("ufus", "^ufus/afus<n><m><sg><ann>$"),
    ("ifassn", "^ifassn/afus<n><m><pl><free>$"),
    ("tigmmi", "^tigmmi/tigmmi<n><f><sg><free>$"),
    ("tgmmi", "^tgmmi/tigmmi<n><f><sg><ann>$"),
    # Core verbs (verified)
    ("yili", "^yili/ili<vblex><prs><p3><sg><m>$"),
    ("illa", "^illa/ili<vblex><past><p3><sg><m>$"),
    ("tlla", "^tlla/ili<vblex><past><p3><sg><f>$"),
    ("lliɣ", "^lliɣ/ili<vblex><past><p1><sg>$"),
    ("illi", "^illi/ili<vblex><pret_neg><p3><sg><m>$"),
    ("ittddu", "^ittddu/ddu<vblex><impf><p3><sg><m>$"),
    ("ittini", "^ittini/ini<vblex><impf><p3><sg><m>$"),
    # Batch 1: top closed-class + core verbs
    ("is", "^is/is<cnjsub>$"),
    ("iɣ", "^iɣ/iɣ<cnjsub>$"),
    ("yan", "^yan/yan<num><m><sg>$"),
    ("yat", "^yat/yat<num><f><sg>$"),
    ("kra", "^kra/kra<det><ind>$"),
    ("inu", "^inu/inu<prn><px><p1><sg>$"),
    ("nnk", "^nnk/nnk<prn><px><p2><sg><m>$"),
    ("nns", "^nns/nns<prn><px><p3><sg>$"),
    ("bahra", "^bahra/bahra<adv>$"),
    ("iga", "^iga/g<vblex><past><p3><sg><m>$"),
    ("tga", "^tga/g<vblex><past><p3><sg><f>$"),
    ("giɣ", "^giɣ/g<vblex><past><p1><sg>$"),
    ("riɣ", "^riɣ/iri<vblex><past><p1><sg>$"),
    ("nniɣ", "^nniɣ/ini<vblex><past><p1><sg>$"),
    ("inna", "^inna/ini<vblex><past><p3><sg><m>$"),
    ("ssnɣ", "^ssnɣ/ssn<vblex><past><p1><sg>$"),
    ("iskr", "^iskr/skr<vblex><past><p3><sg><m>$"),
    ("ikka", "^ikka/kk<vblex><past><p3><sg><m>$"),
    # Batch 2: clitics + directionals
    ("t", "^t/t<prn><obj><p3><sg><m>$"),
    ("tt", "^tt/tt<prn><obj><p3><sg><f>$"),
    ("k", "^k/k<prn><obj><p2><sg><m>$"),
    ("iyi", "^iyi/iyi<prn><iobj><p1><sg>$"),
    ("ak", "^ak/ak<prn><iobj><p2><sg><m>$"),
    ("as", "^as/as<prn><iobj><p3><sg>$"),
    ("aɣ", "^aɣ/aɣ<prn><iobj><p1><pl>$"),
    ("inn", "^inn/inn<prt><dir><dist>$"),
    ("nn", "^nn/nn<prt><dir><dist>$"),
    # Batch 3: top 20 closed-class, verbs, and proper nouns
    ("trit", "^trit/iri<vblex><past><p2><sg>$"),
    ("ira", "^ira/iri<vblex><past><p3><sg><m>$"),
    ("tgit", "^tgit/g<vblex><past><p2><sg>$"),
    ("skrɣ", "^skrɣ/skr<vblex><past><p1><sg>$"),
    ("nnm", "^nnm/nnm<prn><px><p2><sg><f>$"),
    ("km", "^km/km<prn><obj><p2><sg><f>$"),
    ("lli", "^lli/lli<prn><rel>$"),
    ("ann", "^ann/ann<det><dem><dist>$"),
    ("a", "^a/a<prt><voc>$"),
    ("id", "^id/id<prt><pl>$"),
    ("Tom", "^Tom/Tom<np><ant><m><sg>$"),
    ("Mari", "^Mari/Mari<np><ant><f><sg>$"),
    # Batch 4: participles, attested nouns, adverbs, mas
    ("gan", "^gan/g<vblex><past><p3><pl><m>$"),
    ("igan", "^igan/g<vblex><past><ptcp>$"),
    ("illan", "^illan/ili<vblex><past><ptcp>$"),
    ("tizi", "^tizi/tizi<n><f><sg><free>$"),
    ("ass", "^ass/ass<n><m><sg><free>$"),
    ("daɣ", "^daɣ/daɣ<adv>$"),
    ("yad", "^yad/yad<adv>$"),
    ("mas", "^mas/mas<prn><itg>$"),
    # Batch 5: crossing 50% coverage
    ("iqqan", "^iqqan/iqqan<vblex><past><p3><sg><m>$"),
    ("tskrt", "^tskrt/skr<vblex><past><p2><sg>$"),
    ("aylliɣ", "^aylliɣ/aylliɣ<cnjsub>$"),
    ("zun", "^zun/zun<pr>$"),
    ("ka", "^ka/ka<adv>$"),
    # Batch 6: crossing 100 regression tests
    ("tn", "^tn/tn<prn><obj><p3><pl><m>$"),
    ("ini", "^ini/ini<vblex><imp><p2><sg>$"),
    ("ufiɣ", "^ufiɣ/af<vblex><past><p1><sg>$"),
    ("uggar", "^uggar/uggar<adv>$"),
    ("manwa", "^manwa/manwa<prn><itg><m><sg>$"),
]

DISAM_TESTS = [
    ("ar tigmmi", "ar<pr>", "ar<prt><impf>"),
    ("ar ittddu", "ar<prt><impf>", "ar<pr>"),
    ("ar ittini", "ar<prt><impf>", "ar<pr>"),
]

def run_pipe(mode, text):
    r = subprocess.run(
        ["apertium", "-d", ".", mode],
        input=text + "\n",
        text=True,
        capture_output=True,
        check=True,
    )
    return r.stdout.strip()

def main():
    failed = 0
    for form, expected in MORPH_TESTS:
        out = run_pipe("shi-morph", form)
        clean = out.replace("^./.<sent>$", "").strip()
        if clean != expected:
            print(f"FAIL morph [{form}]: got {clean!r}, expected {expected!r}")
            failed += 1

    for phrase, must_have, must_not_have in DISAM_TESTS:
        out = run_pipe("shi-disam", phrase)
        if must_have not in out or must_not_have in out:
            print(f"FAIL disam [{phrase}]: got {out!r}")
            failed += 1

    total = len(MORPH_TESTS) + len(DISAM_TESTS)
    print(f"tests/run.py: {total - failed}/{total} passed")
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
