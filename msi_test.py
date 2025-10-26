#!/usr/bin/env python3

import sys
import pandas as pd
from scipy.spatial.distance import jensenshannon
from scipy.stats import ttest_ind
from itertools import combinations
import statistics

def usage():
	"""
	Usage:
python3 test.py [MSS TSV file] [vector file]
	"""
	print(usage.__doc__)
	return

if len(sys.argv) < 2:
	usage()
	sys.exit(1)

mss_in = sys.argv[1]
sample_in = sys.argv[2]

mss_df = pd.read_csv(mss_in, sep='\t', header=None)
sample_df = pd.read_csv(sample_in, sep='\t', header=None)

jsd_within = []
jsd_between = []

col_pairs = list(combinations(mss_df.columns, 2))

# Calculate reference Jensen-Shannon distances for all pair-wise combinations of reference samples

for col1, col2 in col_pairs:
	jsd_within.append(jensenshannon(mss_df[col1], mss_df[col2]))

# Calculate Jensen-Shannon distances between the sample of interest and each sample of reference dataset

for col in range(len(mss_df.columns)):
	jsd_between.append(jensenshannon(mss_df[col], sample_df[0]))

# Comparison between two Jensen-Shannon distance distributions

jsd_stat = ttest_ind(jsd_within, jsd_between)

delta_jsd = statistics.mean(jsd_between) - statistics.mean(jsd_within)

# MSI is called if mean distance difference is more or equal to a threashold of 0.1 and p-value is less or equal to 0.01

if delta_jsd >= 0.1 and jsd_stat.pvalue <= 0.01:
	print("Нестабильный")
else:
	print("Стабильный")
