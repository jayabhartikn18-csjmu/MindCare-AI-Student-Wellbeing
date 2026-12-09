# MindCare AI

### An AI-assisted Academic Stress and Mental Well-being Insights Dashboard for University Students

**AICW Fellowship 2.0 | 2026 | Batch FB6**

**Developer:** Dr. Jaya Bharti, Department of Psychology, Acharya Narendra Dev Nagar Nigam Mahila Mahavidyalaya, Kanpur, India.

## Live project

- [Complete project website](https://jayabhartikn18-csjmu.github.io/MindCare-AI-Student-Wellbeing/)
- [Original standalone dashboard](https://jayabhartikn18-csjmu.github.io/MindCare-AI-Student-Wellbeing/MindCare_AI_Dashboard.html)

MindCare AI is an educational proof of concept integrating psychology-informed indicators, descriptive analytics, experimental unsupervised machine learning and human-verified AI-assisted interpretation. All records are synthetic. It is non-diagnostic.

## Project execution

1. Identify academic workload, time pressure, sleep interference, perceived support and coping preferences as demonstration indicators.
2. Prepare 125 fictional raw records.
3. Normalize categories, reject 2 invalid records and remove 3 duplicates, retaining 120 records.
4. Visualize aggregate statistics with interactive study year and stream filters.
5. Explore synthetic patterns with browser-based K-means and a rule-based summary.
6. Optionally copy an aggregate-only prompt into a separate AI assistant and verify its interpretation.
7. Publish the project resources and recorded demonstration through GitHub Pages.

## Fellowship submission documents and implementation

| Resource | File |
| --- | --- |
| Project synopsis | [PDF](1%20MindCare_AI_Synopsis.pdf) |
| Project report | [PDF](2%20MindCare_AI_Project_Report.pdf) |
| Project presentation | [PowerPoint](MindCare_AI_Presentation_jayabharti.pptx) |
| Raw dataset | [CSV](MindCare_AI_Raw_Synthetic_Data.csv) |
| Cleaned dataset | [CSV](MindCare_AI_Cleaned_Synthetic_Data.csv) |
| Data dictionary | [Markdown](DATA_DICTIONARY.md) |
| Reproducible cleaning | [Python script](clean_data.py) |
| Website | [HTML source](index.html) |
| Original dashboard | [HTML source](MindCare_AI_Dashboard.html) |
| Recorded demonstration | [MP4](video1201550074.mp4) |

## Run locally

Clone or download this repository. Open `index.html` in a browser; no libraries, installation or AI API key are required. The website embeds the current cleaned synthetic records.

To reproduce data cleaning, run `python clean_data.py` using Python 3. The script writes a separate reproduced CSV and compares record values and ordering with the supplied cleaned data.

## Responsible AI and limitations

The new website includes a deterministic rule-based summary and exploratory K-means clustering. Generative AI interpretation is optional and external; no API is connected and no student data are sent automatically. The fictional records and illustrative indicators are not validated clinical measures, and results cannot support diagnosis, personal risk assessment, population prevalence or claims of effectiveness. Real-participant studies require appropriate ethics review, consent, privacy safeguards and validation. Original fellowship documents and video are preserved and may predate the website enhancements.

## Sustainable Development Goals

SDG 3 – Good Health and Well-being; SDG 4 – Quality Education.

## Research edition — December 2026

The [Interactive Research Analytics Lab](https://jayabhartikn18-csjmu.github.io/MindCare-AI-Student-Wellbeing/#research-lab) adds:

- Filter-responsive descriptive statistics (N, mean, sample SD, median, minimum and maximum) for the four synthetic indicators.
- Spearman rank-correlation matrix using average ranks for ties; undefined correlations are shown as a dash. No significance tests or population inference.
- Study-year or study-stream group comparisons within the selected filters.
- Aggregate-only CSV export and print/save-as-PDF report. No record IDs or row-level observations are included in these exports.
- Data provenance and a future validation pathway.

The December 2026 source audit independently reproduced the cleaned records using the documented cleaning rules: 125 raw records, 2 invalid exclusions, 3 duplicate exclusions and 120 retained records, in identical order to the cleaned CSV and the embedded dashboard records. Numerical checks covered sample SD, median, tied ranks, inverse rank correlation, constant-variable correlation and all 40 filter/grouping combinations. These are implementation checks, not evidence of clinical validity. Browser rendering and device-specific download/print behavior require end-user testing.

No new AI API, login, personal-data collection, clinical prediction, or real-participant data were introduced. All calculations are local. The original fellowship documents, data files, videos, and standalone dashboard are unchanged. The new research edition extends the existing website rather than altering the original fellowship submission.
