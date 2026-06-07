def to_rna(dna_strand):
    nucleotide_map = {
        "G" : "C",
        "C" : "G",
        "T" : "A",
        "A" : "U",
    }
    result = ""
    for nucleotide in dna_strand:
        result+=nucleotide_map[nucleotide]
    return result
    
