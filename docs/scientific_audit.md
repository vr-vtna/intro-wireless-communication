# Scientific regression audit

This internal audit supplements the existing unit tests with cross-module analytical limits: Ricean-to-Rayleigh convergence, Clarke PSD integral, two-ray far-field slope, Jensen capacity bound, water-filling KKT conditions, QPSK BER equivalence, Alamouti orthogonality, rank-one MIMO capacity and OFDM Parseval conservation.

These tests are regression evidence, not independent scientific peer review. Models assume idealized propagation, normalized fading, perfect receiver CSI where specified, and ideal synchronization. Diversity simulations at high SNR remain sensitive to rare-event sampling. The OFDM BER comparison excludes prefix energy overhead.

The GitHub-hosted performance acceptance workflow passed at commit d88e3ff. This does not verify Colab or all laptop runtimes. Textbook chapter numbering and institution-specific syllabus alignment still require independent source verification.
