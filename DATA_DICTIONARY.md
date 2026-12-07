# MindCare AI — data dictionary

All records are fictional and intended solely for educational demonstration. The numeric indicators are illustrative 1–5 values, not validated psychological scale scores. No anchors beyond the numeric range have been established.

| Field | Type | Allowed values / meaning |
| --- | --- | --- |
| Record_ID | Text | Unique fictional identifier MC001–MC120 in cleaned data |
| Study_Year | Category | UG Year 1, UG Year 2, UG Year 3, PG |
| Study_Stream | Category | Arts, Science, Commerce |
| Workload | Integer | 1–5, higher values indicate greater perceived workload in the simulation |
| Time_Pressure | Integer | 1–5, higher values indicate greater time pressure |
| Sleep_Interference | Integer | 1–5, higher values indicate greater sleep interference |
| Support | Integer | 1–5, higher values indicate greater perceived support |
| Coping_Preference | Category | Study planning, Breathing exercise, Walking, Peer support, Other |

## Data cleaning

125 raw rows → normalize whitespace and stream capitalization → reject 2 invalid rows (missing workload or workload outside 1–5) → remove 3 duplicate IDs → 120 retained records. Run `python clean_data.py` from this repository to produce a separate reproduced CSV and compare it to the supplied cleaned data. Original files are not overwritten.

## Dashboard calculations

Means use all matching records. Time pressure and sleep interference percentages count values 4 or 5 divided by the number of matching records; these thresholds are descriptive only, not clinical cutoffs. Coping counts are mutually exclusive. The workload chart displays group means.

The website embeds the 120 cleaned records for immediate client-side operation; if the source CSV is revised, regenerate the embedded records as well. The original standalone dashboard is retained.

## Exploratory machine learning

K-means uses four numeric indicators, equal weights, Euclidean distance and up to three groups; deterministic initial centers are taken from sorted low, median and high indicator sums. The algorithm stops on convergence or after 50 iterations. Empty clusters are omitted. Cluster assignments and centroids are exploratory, not diagnostic, and can change when filters change. There is no trained clinical model, validation, individual prediction or treatment recommendation.

No external AI API is integrated. The optional copyable prompt contains aggregate synthetic statistics only, for separate AI-assisted interpretation with human verification.
