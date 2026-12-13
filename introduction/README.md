# Machine Learning — The Intermediate Course — Introduction

Course: Machine Learning — The Intermediate Course (Level 2 of the channel's three-level ML pathway)
Companion repository: https://github.com/ranadhir19/machine-learning-intermediate-course
Video: Machine Learning — The Intermediate Course | Introduction: What Would Make This Number a Lie? (first in the course playlist)

## Overview

You can already train a model. This free intermediate course is about whether its score deserves your trust. The problem this course solves is not how to train a model. It is how to know whether the result you got means anything: a feature that quietly contained the answer, a test set you looked at so many times that your choices bent towards it, or a split that let the same customer, the same patient, or the same device appear on both sides. None of these mistakes raise an error. All of them produce a confident number that deployment then corrects, usually in public.

So the centre of gravity here is discipline. Validation design and leakage honesty run through every topic, as the first question we ask: What would make this number a lie? A method only earns its complexity when it beats an honest baseline on an honest split.

What we assume you bring: fluency with the core model families (regression, logistic classification, trees and forests, clustering, and nearest neighbours), train and test discipline as a habit, metric literacy, one neural network built and probed, and the mathematics from Phases One and Two of Mathematics for Data Scientists (linear algebra, and calculus for optimisation).

## Roadmap — 3 modules, 12 topics, 48 lessons, 3 capstones

Every topic is taught in four parts: a learning session, a whiteboard session, a coding session, and a tutorial with an exercise, with starter material and a reference solution in this repository.

- Module One is data craft and honest validation: feature engineering, validation discipline, ensembles, and support vector machines with kernels.
- Module Two is structure in data: dimensionality reduction and feature selection, recommender systems, time series and forecasting, and the twin problems of imbalance and anomaly detection.
- Module Three is deep learning, properly: neural networks in depth, convolutional networks, sequences and why attention won, and finally transformers together with the basics of ML systems.

Three capstones close the modules, graded on honesty as much as on score. First, a leakage-proof competition entry, with a written audit naming what you excluded and why. Second, your choice: a forecast or a recommender, judged by a real backtest. Third, fine-tune a pretrained model and serve it behind a small API, with an evaluation report that includes its failure cases.

## How to take this course

Take the course in order. It is self-paced, and lessons are published as they are certified. Do not skip the validation topic to reach the ensembles. Keep a notebook of your own design decisions.

## This folder

- `readiness_check.py` — the Introduction's orientation self-check: one logistic regression under a random split and under a grouped split that keeps every customer on one side, on a small fictional composite dataset.
- `exercise.md` — the pre-course trust audit exercise.
- `validate.py` — run `python3 validate.py` in this folder to check this material.

Next: MLI 1.01, Feature Engineering — making columns that carry signal.
