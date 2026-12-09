# protocols/

`modality_codebook_v0.1.json` (dated 21 October 2026) defines the physical measurement families, such
as `seismic_elastic` and `geodetic_position_displacement`, and the rules for counting them: families
come from the inputs a paper actually analyzes, not from introductory mentions, platforms or alternative
transforms of the same signal. The DAS semantic screen labels measurement families with these definitions. The screen's codebook,
`tools/ai_readiness/semantic_screen_codebook_v0.1.md`, names this file by its path, and that text is part
of the prompt behind hash `fea5a7ace5f4`, which the report cites. Moving or renaming the file would
change the prompt, so it stays here.

The file's `status` field still reads `draft_not_executed`: it was written for a full-text study that was
never run. That study's protocol and allocation config were removed on 8 December 2026 and are in release
0.5.0 on Zenodo (https://doi.org/10.5281/zenodo.24990507).
