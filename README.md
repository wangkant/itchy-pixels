# DermAsk

**Beyond the Image: Do Patient-Reported Symptoms Improve Skin-Condition Classification?**

## Research question

Do patient-reported symptoms improve the accuracy and fairness of machine learning
models for dermatological condition classification compared with using skin images alone?

- **Application:** teledermatology and preliminary skin-condition assessment
- **Stakeholders:** patients, dermatologists, healthcare providers delivering remote care
- **Methods:** image classification, tabular classification, multimodal learning, feature ablation
- **Outcome:** whether asking patients about symptoms improves predictions, overall and across skin tones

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
