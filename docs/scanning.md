# Scanning notes

Notes on capture methods (intraoral scanners, phone photogrammetry) and their typical
accuracy, with sources. Facts only, no medical advice. Units are millimeters and
micrometers; values below are the ones the cited studies report, not measurements from
this project.

## Intraoral scanners

- A 2023 meta-analysis of 9 in vitro studies on full-arch implant-supported prostheses
  found mean linear accuracy of 137.86 μm for intraoral scanners versus 182.51 μm for
  conventional impressions (p < 0.001). Most of the scanners in those studies stayed
  under the 200 μm linear accuracy threshold that the review calls clinically
  acceptable. [Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC10756734/)
- A 2021 study that measured five commercial scanners against hard x-ray computed
  tomography data of a PEEK full-arch model reported precision of 35 μm (TRIOS 3,
  3Shape), 43 μm (CS 3600, Carestream), 46 μm (True Definition, 3M), 93 μm (Medit i500)
  and 97 μm (Emerald, Planmeca). It concluded triangulation-based scanners are hardly
  appropriate for full-arch work. [Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC8142031/)
- A 2021 in vivo study of five scanners on nine adult arches, using bonded reference
  spheres, found mean trueness of 76.6 ± 79.3 μm and mean precision of 56.6 ± 52.4 μm
  across all systems. The 2015-vintage TRIOS 3 had the lowest trueness at 51.0 μm;
  the Cerec Omnicam had the highest at 108.0 μm. Error grew with the length of the
  measured distance. [Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC7940805/)
- A 2018 systematic review of 32 studies found intraoral scanning reliable for
  diagnostics and short-span scans, with more deviation on whole-arch scans.
  [Source](https://pubmed.ncbi.nlm.nih.gov/29989757/)
- A 2021 comparison of ten scanners found the same direction in every one: the longer
  the measured distance, the lower the accuracy, and diagonal scans across the arch
  carried the most error. [Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC8452395/)
- Review of the factors that move accuracy (operator, wet surfaces, scan path,
  software registration): [source](https://pmc.ncbi.nlm.nih.gov/articles/PMC10650453/)

Consistent picture: tens of micrometers on short distances and well-anchored areas,
degrading to roughly a hundred micrometers or more across a full arch.

## Phone photogrammetry

- A 2025 protocol study digitized a dental cast with a Moto G5S Plus on a tripod
  (50 photos, two ring passes plus two end shots, 3DF Zephyr Free, a known-size
  reference object). Against a 3Shape E1 laboratory scanner the RMS deviation was
  0.16 mm to 0.37 mm across three runs; repeated phone-only runs disagreed with each
  other by 0.16 mm to 0.35 mm. The largest deviations sat on posterior tooth surfaces
  where shadows fell. [Source](https://doi.org/10.59681/2175-4411.v17.2025.1135)
- A 2021 study built models of the same plaster model by photogrammetry, an extraoral
  laboratory scanner, and an intraoral scanner. Mean mesh differences between the
  photogrammetry model and the extraoral model were −0.02 ± 0.077 mm, between the
  photogrammetry model and the intraoral model 0.009 ± 0.087 mm, and between the two
  scanners 0.031 ± 0.058 mm. Coefficients of variation were under 3% and the
  differences between methods were not significant. [Source](https://www.mdpi.com/2304-6767/10/2/24)
- A 2022 validity study of 30 orthodontic casts, comparing phone-photogrammetry models
  (Agisoft, 3DF Zephyr) against cone-beam CT of the same casts, found errors under the
  0.5 mm level it calls clinically detectable, with deviations concentrated in
  interproximal areas and sharp occlusal detail. [Source](https://pubmed.ncbi.nlm.nih.gov/36528481/)
- A 2024 in vitro study pitted the KIRI Engine phone scanner app against a TRIOS on a
  stone cast. Median tooth-width discrepancies for the phone app were 0.12 mm to
  0.21 mm, smaller than the scanner's on canine and molar widths; repeatability
  (coefficient of variance) was under 4% for all three methods.
  [Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC11286105/)
- A 2025 CMM-referenced study of implant-position capture with dedicated
  photogrammetry hardware and its phone app found 18.21 ± 12.21 μm and 30.92 ± 20.88 μm
  trueness respectively, well inside intraoral-scanner territory for that specific
  task. [Source](https://doi.org/10.1016/j.jdent.2025.105969)

Consistent picture: on the order of 0.1 to 0.4 mm (100 to 400 μm) for plain phone
photogrammetry of dental models, roughly an order of magnitude below intraoral
scanners, with the weakest spots at interproximal areas, sharp occlusal detail, and
any region in shadow. Controlled setups (tripod, reference object, good light, a
dedicated app with scale handling) move the numbers toward the good end of that band.

## What this means for this project

The retainer-style models here are single-arch and serve visualization and study
purposes, so both capture routes are well within their measured accuracy. A phone
capture at 0.1 to 0.4 mm is enough to see and document arch shape, tooth position and
clearances at the scale this project works at; it is not a substitute for a
measurement where 100 μm matters. Wherever this document's numbers meet a design
parameter (offsets, thicknesses), treat the capture error as part of the tolerance.

## Source list

1. https://pmc.ncbi.nlm.nih.gov/articles/PMC10756734/
2. https://pmc.ncbi.nlm.nih.gov/articles/PMC8142031/
3. https://pmc.ncbi.nlm.nih.gov/articles/PMC7940805/
4. https://pubmed.ncbi.nlm.nih.gov/29989757/
5. https://pmc.ncbi.nlm.nih.gov/articles/PMC8452395/
6. https://pmc.ncbi.nlm.nih.gov/articles/PMC10650453/
7. https://doi.org/10.59681/2175-4411.v17.2025.1135
8. https://www.mdpi.com/2304-6767/10/2/24
9. https://pubmed.ncbi.nlm.nih.gov/36528481/
10. https://pmc.ncbi.nlm.nih.gov/articles/PMC11286105/
11. https://doi.org/10.1016/j.jdent.2025.105969
