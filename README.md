# Remaining Useful Life Prediction and Anomaly Detection — NASA IMS Bearing Dataset

Companion code for the paper:

> *Remaining Useful Life Prediction and Anomaly Detection for Predictive Maintenance Using Machine Learning on the NASA IMS Bearing Dataset.* International Journal of Advanced Research, 3(3), July 2026.
> 📄 [Read the paper](https://ijournalar.com/site/index.php/ijar/article/view/1988)

## Overview

Rolling-element bearings are among the most failure-prone components in rotating machinery. This project builds a predictive-maintenance pipeline on the **NASA IMS Bearing Dataset** (run-to-failure vibration recordings):

1. **Feature extraction** — time-domain vibration features per recording: RMS, kurtosis, skewness, crest factor, peak-to-peak.
2. **Health indicator** — a smoothed degradation trend built from the extracted features.
3. **Anomaly detection** — an Isolation Forest flags recordings that deviate from healthy operation.
4. **Remaining Useful Life (RUL)** — a regression model estimates the time remaining before failure from the health trend.

## Dataset

NASA IMS Bearing Dataset (NASA Prognostics Data Repository):
https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/

The dataset contains three run-to-failure tests. Each test folder holds timestamped files, each with vibration readings per channel. Point the script at one test folder:

## Usage

```bash
pip install -r requirements.txt
python bearing_rul.py --data-dir /path/to/1st_test --channel 0
```

The script extracts features for every file in time order, detects anomalies, fits the RUL model against the known end-of-life, and prints a summary of the degradation trend and the earliest detected anomalies.

## Author

**Muzzamil Pathan** — PhD Candidate in Software Development, University of Fairfax
🌐 [muzzamilpathan.com](https://muzzamilpathan.com) · [Google Scholar](https://scholar.google.com/citations?hl=en&user=ctSanOMAAAAJ) · [ORCID](https://orcid.org/0009-0002-2578-6188)


## How to Cite

If you use this repository, please cite the companion paper:

> Pathan, Muzzamil. “Remaining Useful Life Prediction and Anomaly Detection for Predictive Maintenance Using Machine Learning on the NASA IMS Bearing Dataset.” *International Journal of Advanced Research*, July 31, 2026.

Repository: https://github.com/muzzamil-pathan/predictive-maintenance-nasa-bearings

### Methods / Dataset note

This repository accompanies research that uses the NASA IMS Bearing Dataset to study two related predictive-maintenance tasks: estimating remaining useful life (RUL) and detecting anomalies in bearing vibration data. The paper’s focus, as stated in its title, is the application of machine learning to these tasks on the NASA IMS bearing data. Open datasets such as this make predictive-maintenance research reproducible and accessible to researchers who do not have access to proprietary industrial data.


## Scope and Limitations

### Two tasks in this paper

The companion paper, "Remaining Useful Life Prediction and Anomaly Detection for Predictive Maintenance Using Machine Learning on the NASA IMS Bearing Dataset" (*International Journal of Advanced Research*, July 31, 2026), covers two related predictive-maintenance tasks on the NASA IMS Bearing Dataset:

1. **Remaining useful life prediction** — estimating how much useful life remains for a bearing.
2. **Anomaly detection** — detecting anomalous behaviour in the bearing data.

This repository is a documentation companion to that published paper. It claims no new experiments, code, datasets, or results beyond the published paper; readers should rely on the paper itself for the study's methods and findings, and treat this README as a guide to what the paper covers rather than as an additional source of results.
