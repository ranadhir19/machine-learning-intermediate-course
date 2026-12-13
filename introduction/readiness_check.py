"""Introduction readiness self-check for Machine Learning -- The Intermediate Course.

Original to this course. Run before MLI 1.01. It does not grade you; it
shows you, on a tiny fictional dataset, the three skills the course assumes:
splitting data, reading a confusion matrix, and spotting why a random split
can flatter a model when the same entity appears more than once.

Requires: Python 3.10+, scikit-learn, numpy. No data files, no network.
"""

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import GroupShuffleSplit, train_test_split

rng = np.random.default_rng(7)

# Fictional composite data: 40 customers, 5 visits each. Each customer has a
# stable personal tendency, so a model that has seen a customer before has an
# unfair advantage on that customer's later visits.
customers = np.repeat(np.arange(40), 5)
tendency = rng.normal(0.0, 1.0, size=40)[customers]
signal = rng.normal(0.0, 1.0, size=len(customers))
features = np.column_stack([signal, tendency + rng.normal(0.0, 0.3, size=len(customers))])
labels = (signal + tendency > 0).astype(int)


def score(split_train, split_test):
    model = LogisticRegression(max_iter=1000)
    model.fit(features[split_train], labels[split_train])
    pred = model.predict(features[split_test])
    acc = float((pred == labels[split_test]).mean())
    return acc, confusion_matrix(labels[split_test], pred)


random_train, random_test = train_test_split(
    np.arange(len(labels)), test_size=0.3, random_state=1
)
grouped = GroupShuffleSplit(n_splits=1, test_size=0.3, random_state=1)
grouped_train, grouped_test = next(grouped.split(features, labels, groups=customers))

random_acc, random_cm = score(random_train, random_test)
grouped_acc, grouped_cm = score(grouped_train, grouped_test)

print("Readiness self-check -- same model, same data, two split designs")
print(f"Random split  accuracy: {random_acc:.2f}")
print(f"Grouped split accuracy: {grouped_acc:.2f}  (no customer on both sides)")
print("Random split confusion matrix (rows = actual, cols = predicted):")
print(random_cm)
print("Grouped split confusion matrix:")
print(grouped_cm)
print()
print("If you can explain, in your own words, why the two accuracies differ")
print("and which one answers the deployment question for a NEW customer,")
print("you hold the habit this whole course is built on. If not, MLI 1.02")
print("is written for you -- and it arrives in Module 1, before the ensembles.")
