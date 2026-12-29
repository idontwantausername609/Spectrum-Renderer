import imageio.v3 as iio
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.ticker as ticker
from scipy.signal import find_peaks, peak_widths
import skimage as ski
from scipy.stats import norm
import statistics
from skimage import util
from skimage.color import rgb2gray

major_locator = ticker.MultipleLocator(50)
minor_locator = ticker.MultipleLocator(200)

he_pic = iio.imread(uri="he.JPEG")
moon_pic = iio.imread(uri="moon.jpg")

def moon():
    moon = moon_pic
    return moon

def he():
    helium = he_pic
    return helium


# ------------- converts spec image to greyscale -------------
def convert_to_grey(og_pic):
    grey_pic = rgb2gray(og_pic)             # forces 0.0-1.0 int range
    grey = util.img_as_ubyte(grey_pic)      # converts int back to 0-256 range
    return grey

og = he()
grey = convert_to_grey(og)

og_moon = moon()
grey_moon = convert_to_grey(og_moon)

# ------------- finds brightest row -------------
def bright_row(img):
    row_profile = img.mean(axis=1)
    brightest_row = np.argmax(row_profile)
    return brightest_row

# ------------- finds brightest column -------------
def bright_col(img):
    column_profile = img.mean(axis=0)
    brightest_column = np.argmax(column_profile)
    return brightest_column

# ----------- plots the greyscale row x column graphs w/ gridlines ----------------
def plot_graph(grey, spectra):
    fig, ax = plt.subplots(1, figsize=(12, 20))

    plt.title(f"{spectra} (plot_graph)")
    plt.xlabel("Column #")
    plt.ylabel("Row #")

    ax.imshow(grey, cmap=plt.cm.gray)
    #ax.yaxis.set_major_locator(major_locator)
    ax.xaxis.set_major_locator(minor_locator)

    fig.tight_layout()
    plt.grid(True, color='darkgrey', linestyle=':', linewidth=0.5)
    plt.show()


# ------------------ plots an overlay of ALL intensity vs. column pixel graphs iterated at EACH row ----------------
def plot_overlay_loop_graphs(img, row, spectra):

    number_of_columns = img.shape[1]        # shape reads [row, col]. have to set it to 1 so it reads thru the columns

    cols = []
    ints = []

    for col in range(number_of_columns):
        int = img[row, col]
        cols.append(col)
        ints.append(int)

    fig, ax = plt.subplots(1, figsize=(15, 8))
    ax = plt.gca()
    plt.gcf().set_facecolor('black')

    plt.plot(cols, ints)
    plt.title(f"{spectra}: Row = {row} (plot_overlay_loop_graphs)", color='white')

    ax.set_facecolor('black')
    plt.xlabel("Column #", color='white')
    plt.ylabel("Int", color='white')
    plt.xticks(color='white')
    plt.yticks(color='white')
    plt.grid(True, color='darkgrey', linestyle=':', linewidth=0.5)



def loop_graphs_by_col(col_start, col_end, img, spectra):
    plt.clf()       #clears current figure
    number_of_rows = img.shape[0]        # shape reads [row, col]. have to set it to 1 so it reads thru the rows
    for col in range(col_start, col_end+1):
        rows = []
        ints = []
    
        for row in range(number_of_rows):
            int = img[row, col]
            rows.append(row)
            ints.append(int)

        fig, ax = plt.subplots(1, figsize=(15, 8))
        plt.gcf().set_facecolor('black')

        plt.plot(rows, ints)
        plt.title(f"{spectra}: Column = {col_start} - {col_end} (loop_graphs_by_col)", color='white')

        ax.set_facecolor('black')
        plt.xlabel("Row #", color='white')
        plt.ylabel("Int", color='white')
        plt.xticks(color='white')
        plt.yticks(color='white')
        plt.grid(True, color='darkgrey', linestyle=':', linewidth=0.5)




def plot_overlay_loop_graphs_cols(img, col, spectra):
    number_of_rows = img.shape[0]        # shape reads [row, col]. have to set it to 1 so it reads thru the columns

    rows = []
    ints = []

    for row in range(number_of_rows):
        int = img[row, col]
        rows.append(row)
        ints.append(int)

    peaks, _ = find_peaks(ints, prominence = 100)       # need to figure out what prominence should be. use dynamic_prominence from webapp code?

    for p in peaks:
        x = rows[p]
        y = ints[p]
        plt.plot(x, y)

        plt.annotate(
            f"{x}, {y}",
            xy=(x,y),
            textcoords="offset points", # Offset the text
            xytext=(0,10), # Distance from point to label
            ha='center', # Horizontal alignment
            bbox=dict(boxstyle="round,pad=0.3", fc="red", ec="b", lw=0.5, alpha=0.7),
        )
    fig, ax = plt.subplots(1, figsize=(15, 8))
    plt.gcf().set_facecolor('black')

    plt.plot(rows, ints)
    plt.title(f"{spectra}: Column = {col} (plot_overlay_loop_graphs_cols)", color='white')

    ax.set_facecolor('black')
    plt.xlabel("Row #", color='white')
    plt.ylabel("Int", color='white')
    plt.xticks(color='white')
    plt.yticks(color='white')
    plt.grid(True, color='darkgrey', linestyle=':', linewidth=0.5)


# ---------------- plots the "ImageJ" intesnity vs. column number spec by specified row number ----------------
def loop_graphs(img, row):
    plt.figure(figsize=(15,8))
    number_of_columns = img.shape[1]        # shape reads [row, col]. have to set it to 1 so it reads thru the columns

    cols = []
    ints = []

    for col in range(number_of_columns):
        int = img[row, col]
        cols.append(col)
        ints.append(int)

    peaks, _ = find_peaks(ints, prominence = 50)       # need to figure out what prominence should be. use dynamic_prominence from webapp code?
                                                       # need to figure out how to NOT have it repeat duplicate values

    for p in peaks:
        x = cols[p]
        y = ints[p]
        plt.plot(x, y)
        plt.annotate(
                    f"{x}, {y}",
                    xy=(x,y),
                    textcoords="offset points", # Offset the text
                    xytext=(0,10), # Distance from point to label
                    ha='center', # Horizontal alignment
                    color='white',
                    rotation = 60,
                    rotation_mode = 'anchor',
                    #bbox=dict(boxstyle="round,pad=0.3", fc="red", ec="b", lw=0.5, alpha=0.7),
                )
    plt.plot(cols, ints)
    plt.title(f"Row = {row} (loop_graphs)", color='white')
    plt.xlabel("Column #")
    plt.ylabel("Int")

    plt.gcf().set_facecolor('0')
    plt.gca().set_facecolor('0')
    plt.xlabel("Column #", color='white')
    plt.ylabel("Int", color='white')
    plt.xticks(color='white')
    plt.yticks(color='white')
    plt.grid(True, color='darkgrey', linestyle=':', linewidth=0.5)

    plt.show()      # to make them print individually, keep this in the "for" loop
'''
        plt.annotate(
            f"{x}, {y}",
            xy=(x,y),
            textcoords="offset points", # Offset the text
            xytext=(0,10), # Distance from point to label
            ha='center', # Horizontal alignment
            bbox=dict(boxstyle="round,pad=0.3", fc="red", ec="b", lw=0.5, alpha=0.7),
        )
'''


# ---------- Plots Intensity vs. Columns for a specific row --------------------
def plot_loop_graphs(img, row, spectra):
    plt.figure(figsize=(15,8))
    number_of_columns = img.shape[1]        # shape reads [row, col]. have to set it to 1 so it reads thru the columns

    cols = []           # column
    ints = []           # intensity

    for col in range(number_of_columns):
        int = img[row, col]
        cols.append(col)
        ints.append(int)

    peaks, _ = find_peaks(ints, prominence = 50)       # need to figure out what prominence should be. use dynamic_prominence from webapp code?
                                                       # need to figure out how to NOT have it repeat duplicate values

    for p in peaks:
        x = cols[p]
        y = ints[p]
        plt.plot(x, y)
        plt.annotate(
                    f"{x}, {y}",
                    xy=(x,y),
                    textcoords="offset points", # Offset the text
                    xytext=(0,10), # Distance from point to label
                    ha='center', # Horizontal alignment
                    color='white',
                    rotation = 60,
                    rotation_mode = 'anchor',
                    #bbox=dict(boxstyle="round,pad=0.3", fc="red", ec="b", lw=0.5, alpha=0.7),
        )

    ax = plt.gca()
    plt.gcf().set_facecolor('black')

    plt.plot(cols, ints)
    plt.title(f"{spectra}: Row = {row} (plot_loop_graphs)", color='white')

    ax.set_facecolor('black')
    plt.xlabel("Column #", color='white')
    plt.ylabel("Int", color='white')
    plt.xticks(color='white')
    plt.yticks(color='white')
    plt.grid(True, color='darkgrey', linestyle=':', linewidth=0.5)
    plt.show()      # makes them print individually
