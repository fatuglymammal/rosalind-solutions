def parse_fasta(filename):
    sequences = {}
    with open(filename, "r") as f:
        label = None
        seq = []

        for line in f:
            line = line.strip()
            if line.startswith(">"):
                if label is not None:
                    sequences[label] = "".join(seq)
                label = line[1:]
                seq = []
            else:
                seq.append(line)

        if label is not None:
            sequences[label] = "".join(seq)

    return sequences


def overlap_graph(filename, k=3):
    seqs = parse_fasta(filename)

    for s_label, s_seq in seqs.items():
        s_suffix = s_seq[-k:]
        for t_label, t_seq in seqs.items():
            if s_label != t_label and s_suffix == t_seq[:k]:
                print(f"{s_label} {t_label}")


if __name__ == "__main__":
    overlap_graph("rosalind_grph.txt", k=3)