# Itchy Pixels

**Beyond Skin Images: Improving Dermatological Classification and Equity in Telehealth Through Patient-Reported Symptoms**

Skin conditions can look different across skin tones, which is a problem for image models
and for telehealth, where providers rely on patient photos and symptom descriptions. We use
Google's SCIN dataset to compare models trained on images alone, symptoms alone, and both,
and check whether adding symptoms helps overall and across skin-tone groups.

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
- The questionnaire alone is better than chance, but most of its information seems to be in
  the photo already.
- We don't see a gap between skin tone groups for the image model. The FST 5-6 group is small
  (254 cases) so this is uncertain.

Keep in mind: the labels are dermatologists' opinions and not confirmed diagnoses, we only
look at 10 conditions, and the people in SCIN chose to upload their photos.

![method](results/figures/architecture.png)

## How to run

1. Accept the terms on the [Derm Foundation page](https://huggingface.co/google/derm-foundation),
   then download the embeddings (490 MB) into `data/`:

   ```
   pip install -U huggingface_hub
   hf auth login
   hf download google/derm-foundation scin_dataset_precomputed_embeddings.npz --local-dir data
   ```

2. Run `notebooks/01_explore.ipynb` (data overview) and `notebooks/02_compare.ipynb`
   (the three models, about 2 minutes).

Needs numpy, pandas, scikit-learn, matplotlib and jupyter.

## Data

- `data/*.csv` are unmodified copies of the four tables from
  [SCIN](https://github.com/google-research-datasets/scin) (5,033 cases), released under the
  [SCIN Data Use License](https://github.com/google-research-datasets/scin/blob/main/LICENSE).
- Image features are the embeddings Google precomputed for SCIN with Derm Foundation. The
  model is never run or trained here.
- The notebooks don't need the photos. `python scripts/download_images.py` fetches them
  (10,380 files, about 12.6 GB) into `data/images/`.
