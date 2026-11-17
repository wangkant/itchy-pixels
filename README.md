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

## What we found so far

Macro AUROC over 10 common conditions, 5-fold cross-validation, 3,048 cases:

| | image only | questionnaire only | image + questionnaire |
|---|---|---|---|
| all cases | 0.842 | 0.660 | 0.843 |
| FST 1-2 | 0.836 | 0.661 | 0.837 |
| FST 3-4 | 0.844 | 0.662 | 0.846 |
| FST 5-6 | 0.846 | 0.622 | 0.851 |

- The image model is already good and the questionnaire adds almost nothing on top of it
  (+0.002, 95% bootstrap interval 0.000 to 0.004).
- The questionnaire alone is better than chance, so it has information, but most of it seems
  to be in the photo already.
- We don't see a gap between skin tone groups for the image model. The FST 5-6 group is small
  (254 cases) so this is uncertain.

Things to keep in mind: the labels are dermatologists' opinions and not confirmed diagnoses,
we only look at 10 conditions, and the people in SCIN chose to upload their photos.

![method](results/figures/architecture.png)

## How to run

1. Accept the terms on the [Derm Foundation page](https://huggingface.co/google/derm-foundation),
   download `scin_dataset_precomputed_embeddings.npz` and put it in `data/raw/`.
2. Run `notebooks/explore.ipynb` for the data overview plots.
3. Run `notebooks/compare.ipynb` for the three models (takes about 2 minutes).

Needs numpy, pandas, scikit-learn, matplotlib and jupyter.

## Data

We use the [SCIN (Skin Condition Image Network) dataset](https://github.com/google-research-datasets/scin)
from Google Research, released under the
[SCIN Data Use License](https://github.com/google-research-datasets/scin/blob/main/LICENSE).
The license forbids any attempt to re-identify the people in the data.

- `data/raw/*.csv` are unmodified copies of the four SCIN tables (5,033 cases): patient-reported
  answers in `scin_cases.csv`, dermatologist labels in `scin_labels.csv`, and the question text
  for both.
- Image features come from Google's [Derm Foundation](https://huggingface.co/google/derm-foundation)
  model. We use the embeddings Google already computed for SCIN, so the model itself is never
  run or trained here. The embedding file is not in this repository.
- The notebooks don't need the photos. If you want to look at them (10,380 files, about 12.6 GB):

  ```
  python src/download_images.py
  ```

  They land in `data/raw/images/`. One image listed in `scin_cases.csv` is missing from the
  source and is reported as HTTP 404.

## Layout

```
data/raw/         SCIN tables (tracked), embeddings and images (local only)
data/processed/   empty for now
notebooks/
  explore.ipynb   data overview
  compare.ipynb   image vs questionnaire vs both
src/              download script for the photos
models/           empty for now
results/
  figures/        plots and the method figure
  tables/         AUROC tables, fusion gain, top-k accuracy, questionnaire ablation
docs/             proposal, assignment requirements, meeting notes
references/       papers and dataset documentation
slides/           final presentation
```
