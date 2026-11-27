<!-- ODL_QUALITY_V2 -->

# Origin Data Lab · Technical Field Note #32

**ODL Usable Time QC Reproducibility**

[![GitHub](https://img.shields.io/badge/GitHub-Open-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/origin-data-lab/usable-time-reproducibility-two-weeks-apart-egocentric) [![Hugging Face](https://img.shields.io/badge/Hugging_Face-Open-FFD21E?style=for-the-badge&logo=huggingface&logoColor=white)](https://huggingface.co/datasets/origin-data-lab/usable-time-reproducibility-two-weeks-apart-egocentric) [![Kaggle](https://img.shields.io/badge/Kaggle-Open-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/origindatalab/odl-usable-time-qc-reproducibility) [![Technical Note](https://img.shields.io/badge/Technical_Note-Open-0B1220?style=for-the-badge&logo=read-the-docs&logoColor=white)](https://origindatalab.io/technical-field-notes/usable-time-reproducibility-two-weeks-apart-egocentric.html)

[English technical note](https://origindatalab.io/technical-field-notes/usable-time-reproducibility-two-weeks-apart-egocentric.html) | [Korean technical note](https://origindatalab.io/ko/technical-field-notes/usable-time-reproducibility-two-weeks-apart-egocentric.html)

---

# ODL Field Note #32 — Usable-time QC reproducibility, two weeks apart
```bash
pip install pandas numpy matplotlib
# put qc_per_second_15days.csv (Field Note #30) and qc_per_second_days22-25.csv in ./data
python3 analysis/fn32_analyze.py
```
Included: per-second QC for 11-22..25 (29,306 s), week and day summaries, the resampled difference and the trend fit. Images and raw recordings are not distributed.
Licence: Creative Commons Attribution 4.0 International (CC BY 4.0) for derived data and figures; MIT for code.

<!-- ODL_ENTITY_V1 -->
## About Origin Data Lab

**Origin Data Lab** (origindatalab.io, OriginDataLab Co., Ltd.) is a real-world data collection company based in **Yangyang, Gangwon State, South Korea**. We plan and run egocentric, stereo+IMU and field video capture for physical AI and robotics teams, with documented QA such as the measurements in this dataset. Not affiliated with "Origin Lab" (game data) or "OriginLab" (Origin/OriginPro software).

- **[Request sample data](https://origindatalab.io/contact.html?topic=sample&note=fn32&utm_source=github&utm_medium=referral&utm_campaign=field-notes)**: stereo+IMU or phone+IMU egocentric capture
- **[Custom data collection](https://origindatalab.io/data-services.html?utm_source=github&utm_medium=referral)**: field capture in South Korea and Bangladesh
- **[All technical field notes](https://origindatalab.io/technical-field-notes/?utm_source=github&utm_medium=referral)**

## Visual evidence

Figures are taken from the released technical-note package. Interpret with the original methods and limitations.

### Figure 1

![Bar chart of usable percent for each of 19 days: cotton gloves 18 to 28, bare week 1 48 to 56, black nitrile 4 to 15, bare week 2 46 to 55, with dashed period averages](figures/fn32_usable_by_day_19days.png)

*Usable time for every working day, coloured by hand covering.*

### Figure 2

![Grouped bars for bare-hand week 1 and week 2: exposure 99.9 and 99.8, blur 81.8 and 81.1, looking down 99.3 and 98.2, image checks 81.1 and 80.3, hand found 62.2 and 60.3, usable 51.9 and 50.4 percent](figures/fn32_week1_vs_week2.png)

*Every check, bare-hand week 1 vs week 2.*

### Figure 3

![Dot and range chart of week 2 minus week 1: usable −1.5 points (−4.6 to +1.7), image checks −0.8 (−3.2 to +1.8), hand found −1.9 (−5.9 to +1.8)](figures/fn32_week_difference.png)

*Week 2 minus week 1, with the 90% range from resampling days.*


---

## Explore Origin Data Lab

[![GitHub](https://img.shields.io/badge/GitHub-Open-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/origin-data-lab/usable-time-reproducibility-two-weeks-apart-egocentric) [![Hugging Face](https://img.shields.io/badge/Hugging_Face-Open-FFD21E?style=for-the-badge&logo=huggingface&logoColor=white)](https://huggingface.co/datasets/origin-data-lab/usable-time-reproducibility-two-weeks-apart-egocentric) [![Kaggle](https://img.shields.io/badge/Kaggle-Open-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/origindatalab/odl-usable-time-qc-reproducibility) [![Technical Note](https://img.shields.io/badge/Technical_Note-Open-0B1220?style=for-the-badge&logo=read-the-docs&logoColor=white)](https://origindatalab.io/technical-field-notes/usable-time-reproducibility-two-weeks-apart-egocentric.html)

[Official Website](https://origindatalab.io/) | [Technical Field Notes](https://origindatalab.io/technical-field-notes/) | [English Note](https://origindatalab.io/technical-field-notes/usable-time-reproducibility-two-weeks-apart-egocentric.html) | [Korean Note](https://origindatalab.io/ko/technical-field-notes/usable-time-reproducibility-two-weeks-apart-egocentric.html)

[GitHub](https://github.com/origin-data-lab/usable-time-reproducibility-two-weeks-apart-egocentric) | [Hugging Face](https://huggingface.co/datasets/origin-data-lab/usable-time-reproducibility-two-weeks-apart-egocentric) | [Kaggle Dataset](https://www.kaggle.com/datasets/origindatalab/odl-usable-time-qc-reproducibility) | [Kaggle Notebook](https://www.kaggle.com/code/origindatalab/odl-usable-time-qc-reproducibility-notebook)
