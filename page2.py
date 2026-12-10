#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:35
# Distributed under terms of the MIT license.

"""

"""
import streamlit as st
import plotly.express as px
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os

st.set_page_config(
    layout="wide",
    page_title="Dashboard Data Ekonomi Indonesia"
)

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "bigdata_kelompok.csv")

@simulasi-kelas-BSW/
def load_data(page.py):
    return pd.read_csv(simulasi-kelas-BSW)

df = load_data()

st.write(df)

