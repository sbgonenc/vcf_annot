import os

# Project paths configuration
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

# Data paths
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
TEMP_DIR = os.path.join(PROJECT_ROOT, "temp")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "output")

# Reference files paths
REFERENCE_GENOME = os.path.join(DATA_DIR, "genome.fa.gz",)
GFF_ANNOTATION = os.path.join(DATA_DIR, "genes.gff3.gz")
CLINVAR_VARIANTS = os.path.join(DATA_DIR, "clinvar.vcf.gz")

