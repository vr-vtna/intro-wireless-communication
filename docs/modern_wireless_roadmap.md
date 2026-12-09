# Modern wireless curriculum expansion

Preserve the twelve foundational notebooks. Target 24 additional notebooks, for 36 total. This is an expansion roadmap, not implemented coverage.

## Curriculum

| Module | Notebooks | Standards status |
|---|---|---|
| 07 NR numerology | Subcarrier spacing and slots; resource grids; CP-OFDM vs DFT-s-OFDM | NR-inspired |
| 08 Coding | LDPC principles; polar coding principles; CQI/MCS and link adaptation | NR-inspired |
| 09 Massive MIMO | Array patterns; MRT/ZF/MMSE; pilot estimation and contamination | Established theory / NR applications |
| 10 mmWave | Frequency-dependent link budget; clustered channel and blockage | Established theory / 38.901-inspired |
| 11 Cellular | SINR and frequency reuse; scheduling and fairness | Established theory |
| 12 Advanced and NTN | Positioning and latency; satellite Doppler and link budget | 5G/5G-Advanced applications |
| 13 Distributed arrays | Cell-free massive MIMO; RIS phase optimization | Research |
| 14 Higher frequencies | Sub-THz link budget; spherical-wave focusing | Research |
| 15 ISAC | Range-Doppler processing; sensing/communication tradeoff | Research and standards studies |
| 16 AI and sustainability | Data-driven channel estimation; beam selection; energy efficiency | Research and emerging applications |

## Standards baseline

Use 3GPP TS 38.211, 38.212, 38.213, 38.214 and TR 38.901 as reference documents; pin exact versions when implementing each notebook. Simplified simulations must not claim conformance. Release 20 includes ongoing 5G-Advanced and 6G work: https://www.3gpp.org/news-events/3gpp-news/ran113-reports

ITU-R IMT-2030 framework: https://www.itu.int/en/itu-r/study-groups/rsg5/rwp5d/imt-2030/pages/default.aspx

IMT-2030 submission and evaluation: https://www.itu.int/en/itu-r/study-groups/rsg5/rwp5d/imt-2030/Pages/submission-eval.aspx

Map research notebooks to immersive communication, hyper-reliable low-latency communication, massive communication, ubiquitous connectivity, AI and communication, and integrated sensing and communication. Candidate techniques are not guaranteed final 6G features.

## Reference textbooks

- Goldsmith, Wireless Communications.
- Tse and Viswanath, Fundamentals of Wireless Communication.
- Molisch, Wireless Communications.
- Dahlman, Parkvall and Skold, 5G NR: The Next Generation Wireless Access Technology.
- Marzetta et al., Fundamentals of Massive MIMO.
- Bjornson, Hoydis and Sanguinetti, Massive MIMO Networks.
- Proakis and Salehi, Digital Communications.

These are recommended references, not a claim that every edition or chapter has been inspected. Add precise edition and section citations during implementation.

## Engineering acceptance

Update the fixed twelve-notebook validation count before adding notebooks. Keep the CPU-first NumPy/SciPy stack, original figures, deterministic seeds, analytical tests, Colab links and explicit model limitations. Distinguish standardized parameters, illustrative abstractions and research hypotheses.
