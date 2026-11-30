# Proposal of a Pricing Model for UTM Service Providers

## Overview

This repository contains the reproducible computational implementation accompanying the manuscript *Proposal of a Pricing Model for UTM Service Providers*.

The study proposes a provider-level pricing framework for Unmanned Aircraft System Traffic Management (UTM) services, combining cost-based pricing, Activity-Based Costing (ABC), and peak-load pricing principles.

The Brazilian BR-UTM ecosystem is used as the institutional application context.

## Current Version — V5.1

The updated computational implementation is available in the [UTM_Pricing_V51_Reproducibility](./UTM_Pricing_V51_Reproducibility) directory.

This version includes:

- Provider-level cost structure and synthetic demand scenarios.
- Activity-based cost allocation and tariff parameter calibration.
- Heterogeneous tariff revenue aggregation.
- Cost recovery and economic feasibility assessment.
- Break-even analysis.
- Economic and markup sensitivity analyses.
- Monte Carlo simulations of demand uncertainty.
- Analytical verification of simulation results.
- Reproducible datasets, tables, and figures.

## Reproducing the Results

Navigate to the V5.1 directory, install the required Python dependencies, and execute the reproduction script.

```bash
cd UTM_Pricing_V51_Reproducibility
pip install -r requirements.txt
python reproduce_v51.py
```

## Previous Implementation

The notebook `BR_UTM_Pricing_Simulations_Colab.ipynb` is retained for historical reference and corresponds to the earlier deterministic implementation of the pricing framework.

## Data and Limitations

All numerical experiments are based on illustrative synthetic cost and demand assumptions.

The results demonstrate mathematical consistency and conditional economic feasibility but do not constitute empirical validation of actual UTM service providers or their cost drivers.

## Citation

This repository accompanies the manuscript:

*Proposal of a Pricing Model for UTM Service Providers.*

## Reproducibility

The computational implementation is provided to support scientific transparency, reproducibility, and future empirical calibration of the proposed pricing framework.
