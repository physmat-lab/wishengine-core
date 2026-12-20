# WishEngine Open Primitive Specification (v1.0 Community Base)

## 1. Design Principle
- **White-Box Contract, Black-Box Kernel**: Creators publish only the mathematical I/O signature, physical/business dimensional units, domain/range invariants, and error tolerance (`contract { tol }`). Private implementations stay local.
- **Orthogonal Composition (`pipe`)**: Independent primitives compose cleanly into acyclic DAG pipelines whose outputs are verified by open-source white-box referees.
- **Deterministic Verifiability**: Every primitive declares bounded iteration (`for i in 0..N` or `while ... max_iter K`) and finite bounds (`where [lo..hi, finite]` / `ensure [lo..hi, finite]`).

## 2. Minimal Grammar
```text
unit USD
unit Rate = 1 / yr

intent energy_conserving_shade(
    in  albedo   : [1; N] where [0.0..1.0, finite],
    in  specular : [1; N] where [0.0..1.0, finite],
    mut out_flux : [1; N] ensure [0.0..1.0, finite]
) contract { tol: 0.00392 } {
    for i in 0..N {
        out_flux[i] = min(1.0, albedo[i] + specular[i])
    }
}

pipe wish_pipeline(
    in  raw : [1; N] where [0.0..1.0, finite],
    mut out : [1; N] ensure [0.0..1.0, finite]
) contract { tol: 0.00392 } {
    energy_conserving_shade(raw, raw, out)
}
```
