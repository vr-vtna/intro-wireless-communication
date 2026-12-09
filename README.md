# Goldsmith Wireless Visuals

Visual-first Python companion to foundational wireless communications for ECE students and educators.

[![CI](https://github.com/vr-vtna/intro-wireless-communication/actions/workflows/ci.yml/badge.svg)](https://github.com/vr-vtna/intro-wireless-communication/actions/workflows/ci.yml)

## Explore the curriculum

| Module | Topics | Notebooks |
|---|---|---:|
| [Path loss and shadowing](01_path_loss_shadowing/) | Two-ray propagation, outage | 2 |
| [Multipath and fading](02_multipath_fading/) | Rayleigh/Ricean, Doppler, delay spread | 3 |
| [Channel capacity](03_channel_capacity/) | Ergodic/outage capacity, water-filling | 2 |
| [Modulation and BER](04_modulation_ber/) | BPSK, QPSK, 16-QAM, 64-QAM | 1 |
| [Diversity and MIMO](05_diversity_mimo/) | SC, MRC, Alamouti, spatial multiplexing | 2 |
| [OFDM](06_ofdm/) | Orthogonality, cyclic prefix | 2 |

Browse each module for notebooks, PNG previews and SVG figures. Colab links are provided in notebooks.

## Quick start

    git clone https://github.com/vr-vtna/intro-wireless-communication.git
    cd intro-wireless-communication
    python -m pip install -e ".[dev]"
    jupyter lab

Run tests with pytest and regenerate figures with python scripts/generate_visuals.py.

## Documentation

- [Mathematical conventions](docs/notation_and_conventions.md)
- [Indian ECE topic map](docs/indian_ece_syllabus_map.md)
- [Validation](docs/validation.md)
- [Release checklist](docs/release_checklist.md)
- [Contributing](CONTRIBUTING.md)

## Status

Release candidate: 12 notebooks and 13 figure pairs published. Automated notebook execution and unit tests have passed. Independent Colab smoke testing, runtime acceptance and educator review remain open.

## Attribution and license

Independent educational companion inspired by Andrea Goldsmith's *Wireless Communications* (Cambridge University Press). Not affiliated with or endorsed by the author or publisher. Original simulations and explanations; no reproduced textbook figures or official solutions. [MIT License](LICENSE).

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

### [07 nr physical layer](07_nr_physical_layer/README.md)
![01_numerology_01](07_nr_physical_layer/visuals/01_numerology_01.png)

### [08 coding link adaptation](08_coding_link_adaptation/README.md)
![01_ldpc_principles_01](08_coding_link_adaptation/visuals/01_ldpc_principles_01.png)

<!-- END GENERATED GALLERY -->
