# SeqPattern module
import re
def cpgSearch(seq):
    cpgs = []
    for m in re.finditer(r'CG', seq, re.I):
        cpgs.append((m.group(), m.start(), m.end()))
    return cpgs

def enzTargetsScan(seq, enz): # got bugs
    resEnzyme = dict(EcoRI='GAATTC', BamHI='GGATCC', 
                 HindIII='AAGCTT',AccB2I='[AG]GCGC[CT]',
                 AasI='GAC[ATCG][ATCG][ATCG][ATCG][ATCG][ATCG]GTC',
                 AceI='GC[AT]GC')
    
    if enz in resEnzyme:
        for m in re.finditer(resEnzyme['EcoRI'],seq):
            return [(m.group(), m.start(), m.end())]
        else:
            return []

if __name__ == "__main__":
    # Test
    seq = "ATCGCGTAGCGGAATTCCGATCGCGTACG"
    print("Sequence:", seq)
    print("CpG sites:", cpgSearch(seq))
    enz = 'EcoRI'
    print(f"Restriction sites for {enz}:", enzTargetsScan(seq, enz))
    