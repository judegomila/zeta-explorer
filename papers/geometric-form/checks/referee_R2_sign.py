# Referee check R2: sign of the identity for m*rem, from the figures printed by scripts/degree_of_divisor.py (D4 lines).
rows = [(36579.69215, 2718.233375, 34303.12665, 441.6678729),
        (46920.52165, 3667.266967, 43633.98043, 380.7257511),
        (51323.52145, 3302.541389, 48215.77634, 194.7962756)]
for Arch, twoDeg, hmain, mrem in rows:
    good = twoDeg - (Arch - hmain); bad = Arch - hmain - twoDeg
    print("m rem = %.4f ; 2 deg Dv - (Arch - h_main) = %.4f ; Arch - h_main - 2 deg Dv = %.4f" % (mrem, good, bad))
