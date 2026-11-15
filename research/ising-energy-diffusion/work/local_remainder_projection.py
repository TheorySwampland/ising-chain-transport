# /// script
# dependencies = []
# ///
"""Exact arbitrary finite-block extension of the infinite relative-current channel.

The older four-contact helper is preserved. This wrapper accepts any finite
Gram block, including dependent local directions, and reuses the exact
Q(sqrt(chi)) half-line inverse and range solver. The projection is unique;
free coefficient coordinates are set to zero when a representation is not.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import json

from current_moment import G
from relative_current_radical import (
    CHI, QChi, channel_inner, pack_field, project_channel, solve_linear, unpack_field,
)


def project_extended_channel(d_contact, d_tail, gram_contact, contact_tail, *,
                             digits: int = 40, finite_labels=None) -> dict:
    """Project onto the supplied finite block plus every D_r for r>=4.

    d_contact and gram_contact refer to the same ordered finite vector list.
    contact_tail[i][j]=<V_i,D_(j+4)> must contain the complete finite support of
    that coupling row. No finite tail inverse or floating rank cutoff is used.
    """
    dc = [QChi.coerce(value) for value in d_contact]
    dt = [QChi.coerce(value) for value in d_tail]
    gcc = [[QChi.coerce(value) for value in row] for row in gram_contact]
    coupling = [[QChi.coerce(value) for value in row] for row in contact_tail]
    size = len(dc)
    if len(gcc) != size or any(len(row) != size for row in gcc) or len(coupling) != size:
        raise ValueError("Finite-block dimensions do not agree")
    labels = list(finite_labels) if finite_labels is not None else [f"finite_{i}" for i in range(size)]
    if len(labels) != size:
        raise ValueError("Require one label per finite direction")
    assert all(gcc[i][j] == gcc[j][i] for i in range(size) for j in range(size))

    schur = [[gcc[i][j] - channel_inner(coupling[i], coupling[j]) for j in range(size)]
             for i in range(size)]
    effective = [dc[i] - channel_inner(coupling[i], dt) for i in range(size)]
    coefficient, info = solve_linear(schur, effective)
    tail_size = max([len(dt)] + [len(row) for row in coupling])
    forcing = [(dt[j] if j < len(dt) else QChi())
               - sum((row[j] * coefficient[i] for i, row in enumerate(coupling) if j < len(row)), QChi())
               for j in range(tail_size)]
    tail = project_channel(forcing, digits=digits)
    separate_norm = channel_inner(dt, dt)
    increase = sum((a*b for a, b in zip(effective, coefficient)), QChi())
    norm = separate_norm + increase
    assert increase >= 0 and norm >= 0
    for i in range(size):
        assert (sum((gcc[i][j] * coefficient[j] for j in range(size)), QChi())
                + channel_inner(coupling[i], forcing) == dc[i])
    assert norm == (sum((a*b for a, b in zip(dc, coefficient)), QChi())
                    + channel_inner(dt, forcing))

    return {
        "chi_exact": str(CHI), "finite_block_size": size, "finite_labels": labels,
        "projection_norm_squared": pack_field(norm, digits, nonnegative=True),
        "separated_projection_norm_squared": pack_field(separate_norm, digits, nonnegative=True),
        "contact_projection_increase": pack_field(increase, digits, nonnegative=True),
        # Kept compatible with the prior source-oracle recipe; these now label
        # all finite coefficients, not only the four D0..D3 contact vectors.
        "contact_coefficient": [pack_field(value, digits) for value in coefficient],
        "schur_matrix": [[pack_field(value, digits) for value in row] for row in schur],
        "schur_rhs": [pack_field(value, digits) for value in effective],
        "schur_rank": info["rank"], "schur_nullity": info["nullity"],
        "schur_pivot_column": info["pivot_column"], "schur_free_column": info["free_column"],
        "schur_nullspace": [[pack_field(value, digits) for value in row] for row in info["nullspace"]],
        "tail": tail,
        "scope": "Projection onto the supplied finite block plus the infinite r>=4 relative-current channel; finite directions are not assumed orthogonal.",
    }


def check() -> dict:
    """New nine-direction coupled/rank-deficient fixture with known projection."""
    diagonal, off_diagonal = 2 * G*G * (CHI+1), G*G * (CHI-1)
    size = 9
    # V0 is D4 itself, V1=V2 is one independent unit direction, and V3..V8
    # are mutually orthogonal external directions. Thus rank(S)=7, not 9.
    gram = [[F(0) for _ in range(size)] for _ in range(size)]
    gram[0][0] = diagonal
    for i in (1, 2):
        for j in (1, 2):
            gram[i][j] = F(1)
    for i in range(3, size):
        gram[i][i] = F(2 if i == 3 else 1)
    coupling = [[diagonal, off_diagonal]] + [[] for _ in range(size-1)]
    # z=2D4+3V1+V3 is already in the enlarged space, with norm²=4A+11.
    dc = [2*diagonal, F(3), F(3), F(2)] + [F(0)]*(size-4)
    dt = [2*diagonal, 2*off_diagonal]
    row = project_extended_channel(dc, dt, gram, coupling)
    assert row["schur_rank"] == 7 and row["schur_nullity"] == 2
    assert unpack_field(row["projection_norm_squared"]) == 4*diagonal + 11
    assert unpack_field(row["tail"]["coefficient_prefix"][0]) == 2
    # Perturbing <V0,z> independently of <D4,z> is outside the exact range.
    dc_bad = dc.copy()
    dc_bad[0] += 1
    rejected = False
    try:
        project_extended_channel(dc_bad, dt, gram, coupling)
    except ValueError:
        rejected = True
    assert rejected
    return {"finite_block_size": size, "nonzero_tail_coupling": True,
            "exact_schur_rank": 7, "exact_range_rejection": True,
            "known_full_projection_norm": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.check:
        parser.error("Use --check or import project_extended_channel")
    print(json.dumps(check(), indent=2))


if __name__ == "__main__":
    main()
