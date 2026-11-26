from contextlib import nullcontext

import numpy as np
import pandas as pd
import csv
import codecs
from IPython.display import display
import random
import matplotlib.pyplot as plt
import os

def pandas_read_csv(FILE_PATH):
    try :
        df = pd.read_csv(FILE_PATH)
    except FileNotFoundError:
        print("FILE NOT FOUND")
    except pd.errors.EmptyDataError:
        print("NO DATa")
    except pd.errors.ParserError:
        print("Parse Error")
    except Exception:
        print("Some other exception")
        return None
    else:
        print("SUCCESSFULLY LOADED FILE CSV")
        return df
        #df.info()


def main(FILE_PATH):
    dataframe = pandas_read_csv(FILE_PATH)
    get_unique_values(dataframe)


def get_unique_values(dataframe):
    """
    uniqueIds = set()
    for row in dataframe:
        uniqueIds.add(row)

    print(len(uniqueIds))
    """

    res = dataframe.nunique()

    display(res)


if __name__ == '__main__':

    FILE_PATH  = 'P2-resources/p2/avocado.csv'
    main(FILE_PATH)
