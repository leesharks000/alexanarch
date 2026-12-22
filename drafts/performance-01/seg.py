import json,re
d=json.load(open('reversed.json'));U=list(reversed(d['edition']))
CAPN=set("Θεός Θεοῦ Θεῷ Θεόν Θεὸς Θεὸν Κύριος Κυρίου Κυρίῳ Κύριε Ἀρνίον Ἀρνίου Ἀρνίῳ Πνεῦμα Πνεύματος Ἰησοῦ Ἰησοῦς Χριστοῦ Χριστῷ Ἰωάνης Ἰωάνῃ Σατανᾶ Σατανᾶς Εὐφράτῃ Εὐφράτην Βαβυλὼν Βαβυλῶνος Σιών Πατρὶ Πατρός Πατρὸς Δαυείδ Ἰούδα Μωυσέως Παντοκράτωρ Παντοκράτορος Λέων Ῥίζα Ἀμήν Ἀμὴν Υἱὸς Υἱὸν Λόγος Ἰεζάβελ Βαλαάμ Βαλὰκ Νικολαϊτῶν Ἀντιπᾶς Ἰσραήλ Ἀβαδδών Ἀπολλύων Ἑβραϊστὶ Ἑλληνικῇ Μιχαὴλ Διάβολος Ἅιδης Θάνατος".split())
def gk_speech_start(words):
    for i,w in enumerate(words):
        if i==0: continue
        c=re.sub(r'^[^\w]+','',w)
        if c and c[0].isupper() and re.sub(r'[^\w]','',c) not in CAPN: return i
    return None
if __name__=='__main__':
  for i,u in enumerate(U):
    e=u['en']
    if '“' not in e: continue
    w=u['text'].split(); s=gk_speech_start(w)
    pre=e[:e.index('“')]
    print(f"{i:3d} {u['source_label']:12s} G:[{' '.join(w[:s][-5:]) if s else '—'}] ‖ [{' '.join(w[s:s+4]) if s is not None else ''}]   E:[{pre[-35:]}]")
