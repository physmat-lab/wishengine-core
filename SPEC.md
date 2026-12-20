# WishEngine Open Primitive Specification (v2.0 Community Base · `.wish`)

## 1. Design Principle
- **White-Box Contract, Black-Box Kernel**: Creators publish only the mathematical I/O signature, physical/business dimensional units (`unit`), domain/range invariants (`where` / `ensure`), and error/gas tolerance (`contract { tol, max_ops }`). Private implementations stay local.
- **Orthogonal Cross-Domain Gene Composition (`gene` + `pipe`)**: Independent typed `gene` (or `intent`) primitives across domains compose into strictly acyclic DAG `pipe`s whose outputs flow directly stage-to-stage and are verified jointly by open-source white-box referees.
- **Deterministic Verifiability**: Every primitive declares bounded iteration (`for i in 0..N` or `while ... max_iter K`), dimensional unit algebra soundness, and finite contract bounds checked statically and at runtime.

## 2. Minimal Grammar (v2.0)
```text
unit Flux
unit Rate = GB / Sec

gene energy_conserving_shade(
    in  albedo   : [Flux; N] where [0.0..1.0, finite],
    in  specular : [Flux; N] where [0.0..1.0, finite],
    mut out_flux : [Flux; N] ensure [0.0..1.0, finite]
) domain 3d-optics contract { tol: 0.00392, max_ops: 50000 } {
    for i in 0..N {
        out_flux[i] = min(1.0, albedo[i] + specular[i])
    }
}

pipe wish_pipeline(
    in  raw_a : [Flux; N] where [0.0..1.0, finite],
    in  raw_s : [Flux; N] where [0.0..1.0, finite],
    mut out   : [Flux; N] ensure [0.0..1.0, finite]
) contract { tol: 0.00392, max_ops: 100000 } {
    energy_conserving_shade(raw_a, raw_s, out)
}
```

## 3. Included Cross-Domain `.wish` Showcases (`examples/`)
- `rust_ci_sec_etl.wish`: `dev-ops x sec-audit x data-doc`
- `jade_optics_pareto_wave.wish`: `3d-optics x vision-media x sci-sim`
- `gpu_roofline_rag_sec.wish`: `compute-opt x llm-eval x sec-audit`

