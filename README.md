# Itchy Pixels

**Beyond Skin Images: Improving Dermatological Classification and Equity in Telehealth Through Patient-Reported Symptoms**

## Project description

Skin conditions can appear differently across skin tones, creating challenges for
image-based machine learning models and potentially contributing to disparities in
dermatological care. These challenges are particularly relevant to telehealth, where
healthcare providers often rely on patient-submitted photographs and symptom
descriptions for remote assessments. Our project investigates whether combining skin
images with patient-reported symptoms can improve dermatological condition
classification and reduce performance differences across skin tones. Using Google's
Skin Condition Image Network (SCIN) dataset, we will compare machine learning models
trained on images alone, symptoms alone, and a combination of both. We will evaluate
classification performance and examine whether incorporating symptoms improves
predictions across different skin-tone groups. Key stakeholders include patients,
particularly those with limited access to dermatologists, healthcare providers, and
telehealth platforms. Machine learning is well suited to this problem because it can
identify patterns across visual and symptom data that may be difficult to capture
using traditional approaches. Our findings could help inform the development of more
accessible and equitable AI-assisted telehealth tools, while identifying limitations
that must be addressed before clinical implementation.

## Layout

```
data/
  raw/          original downloads, never edited
  processed/    cleaned tables, splits, resized images
notebooks/      exploration and one-off analysis
src/            reusable code: data loading, models, training, evaluation
models/         saved checkpoints
results/
  figures/      plots for the slides and report
  tables/       metrics, per-skin-tone breakdowns, ablation results
docs/           proposal, assignment requirements, meeting notes
references/     papers and dataset documentation
slides/         final presentation
```

Files under `data/` and `models/` stay local and are not tracked by git.
