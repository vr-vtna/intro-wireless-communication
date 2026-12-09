# Goldsmith Wireless Visuals

An open-source, visual-first Python companion for learning foundational wireless communications concepts through reproducible simulations, Jupyter notebooks, and high-resolution figures.

The project is intended for undergraduate and postgraduate Electronics and Communication Engineering (ECE) students, educators, and learners preparing for university examinations and competitive examinations such as GATE and IES.

## Project goals

- Connect analytical wireless-communications models to observable physical behavior.
- Provide reusable, tested Python simulation functions.
- Make visual results browsable directly on GitHub.
- Support interactive experimentation in Google Colab.
- Keep the core computational stack lightweight and CPU-friendly.
- Map key topics to common Indian ECE curricula.

## Curriculum roadmap

| Module | Textbook alignment | Topics |
|---|---|---|
| 1 | Chapter 2 | Path loss, two-ray propagation, shadowing, outage |
| 2 | Chapter 3 | Multipath, Rayleigh/Ricean fading, Doppler, coherence |
| 3 | Chapter 4 | AWGN/fading capacity, outage capacity, water-filling |
| 4 | Chapters 5–6 | Digital modulation, constellations, BER |
| 5 | Chapters 7 and 10 | Diversity combining, STBC, MIMO capacity |
| 6 | Chapter 12 | OFDM orthogonality, cyclic prefix, multipath |

The expanded curriculum targets 12 focused notebooks. The exact notebook inventory will be tracked in the project roadmap.

## Repository status

**Current phase:** Foundation

The initial repository scaffold and engineering conventions are being established. Simulation modules and notebooks will be added incrementally, with tests and documentation accompanying each implementation.

## Planned structure

```text
.
├── .github/workflows/ci.yml
├── docs/
│   ├── indian_ece_syllabus_map.md
│   ├── notation_and_conventions.md
│   ├── PRD.md
│   └── ROADMAP.md
├── scripts/
│   └── generate_visuals.py
├── src/wireless_sim/
├── tests/
├── 01_path_loss_shadowing/
├── 02_multipath_fading/
├── 03_channel_capacity/
├── 04_modulation_ber/
├── 05_diversity_mimo/
└── 06_ofdm/
```

## Quick start

The installable package and runnable notebooks are being developed. Setup instructions will be added with the first executable simulation module.

## Reproducibility

Simulation APIs will use explicit NumPy random generators. Notebook examples will define a fixed seed (`SEED = 42`) and document normalization assumptions so results can be reproduced and compared.

## Technical scope

The planned core stack is NumPy, SciPy, Matplotlib, and Jupyter. The project targets standard CPU environments and free Google Colab runtimes; GPU-specific dependencies are out of scope for the MVP.

## Legal and academic attribution

This is an independent educational project inspired by concepts discussed in Andrea Goldsmith's *Wireless Communications*. It is not affiliated with or endorsed by the author or Cambridge University Press.

This repository will not reproduce copyrighted textbook text, problem sets, official solutions, or textbook figures. All explanations, code, and visualizations are original educational material. Textbook references identify conceptual alignment only.

## License

This project is intended to be released under the MIT License. See `LICENSE` once the license file is added.

<!-- BEGIN GENERATED GALLERY -->
## Visual gallery
### [01 path loss shadowing](01_path_loss_shadowing/README.md)
![01_two_ray_and_breakpoint_01](01_path_loss_shadowing/visuals/01_two_ray_and_breakpoint_01.png)

### [02 multipath fading](02_multipath_fading/README.md)
![01_rayleigh_vs_ricean_01](02_multipath_fading/visuals/01_rayleigh_vs_ricean_01.png)

### [03 channel capacity](03_channel_capacity/README.md)
![01_ergodic_and_outage_capacity_01](03_channel_capacity/visuals/01_ergodic_and_outage_capacity_01.png)

### [04 modulation ber](04_modulation_ber/README.md)
![01_constellations_and_ber_01](04_modulation_ber/visuals/01_constellations_and_ber_01.png)

### [05 diversity mimo](05_diversity_mimo/README.md)
![01_selection_and_mrc_01](05_diversity_mimo/visuals/01_selection_and_mrc_01.png)

### [06 ofdm](06_ofdm/README.md)
![01_subcarrier_orthogonality_01](06_ofdm/visuals/01_subcarrier_orthogonality_01.png)

<!-- END GENERATED GALLERY -->
