def calculate_gc_content(dna):
    dna = dna.upper()

    valid_bases = set("ATGC")

    if not dna:
        return None

    if not set(dna).issubset(valid_bases):
        return None

    gc_count = dna.count("G") + dna.count("C")

    gc_content = (gc_count / len(dna)) * 100

    return gc_content


dna = input("Enter DNA sequence: ")

gc_content = calculate_gc_content(dna)

if gc_content is None:
    print("Invalid DNA sequence!")
else:
    print("DNA sequence:", dna.upper())
    print(f"GC content: {gc_content:.2f}%")
