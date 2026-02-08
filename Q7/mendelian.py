with open("input7.txt") as f:
    k, m, n = map(int, f.read().split())
def prob_dominant_offspring(k, m, n):
    T = k + m + n

    p_aa_aa = n * (n - 1) / (T * (T - 1))
    p_Aa_Aa = m * (m - 1) / (T * (T - 1))
    p_Aa_aa = 2 * m * n / (T * (T - 1))

    p_recessive = p_aa_aa + 0.25 * p_Aa_Aa + 0.5 * p_Aa_aa

    return 1 - p_recessive

print(prob_dominant_offspring(k, m, n))