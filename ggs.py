# Import libraries
import pandas as pd
import numpy as np
import lasio # module to open las file # pip install lasio

# 1. DATA LOADING AND QUICK CHECK
# a. load data file using lasio
log_las = lasio.read("D:/ElggSKANJI - ERERUFUN Farms Log up.LAS")

# b. convert lasio file to dataframe
log_df = log_las.df().reset_index()

# c. view log data
log_df

# d. check data info
log_df.info()

# e. check summary
log_df.describe()

# 2. DATA CLEANING
# a. replace -999.25 with Not a Number (NaN).
log_df.replace(-999.25, np.nan, inplace=True)

# b. replace nan with next values (forwardfill)
log_cleaned = log_df.fillna(method = 'ffill') # use backfill ('bfill') if you want to replace 

# c. display log data of cleaned data
log_cleaned

# d. check data info of cleaned data
log_cleaned.info()

# e. check summary of cleaned data
log_cleaned.describe()


# 3. BUILD LAS FILE (SETTING UP THE METADATA)
# a. create an empty las file
las_file = lasio.LASFile()

# check header of empty las file
las_file.header

# check the curves
las_file.curves

# b. add information to the LAS header
 # i. create a number of variables to edit
start_depth = 9.50
stop_depth = 213.50
step = 0.1
well_name = 'SWIPHA BH 2'
field_name = 'SWISS PHARMACEUTICAL LIMITED'
location = 'DOPEMU'
state = 'LAGOS'
country = "NIGERIA"
logging_coy = 'GGS Limited'
date = '11-Jun-2024'
uwi = " "
api = " "

#. ii. assign the values to the header using las_file.well
las_file.well['STRT'] = lasio.HeaderItem('STRT', "m", value=start_depth, descr="START DEPTH")
las_file.well['STOP'] = lasio.HeaderItem('STOP', "m", value=stop_depth, descr='STOP DEPTH')
las_file.well['STEP'] = lasio.HeaderItem('STEP', "m", value=step, descr= "STEP VALUE")
las_file.well['WELL'] = lasio.HeaderItem('WELL', value=well_name, descr = "WELL")
las_file.well['FLD'] = lasio.HeaderItem('FLD', value=field_name, descr="FIELD")
las_file.well['LOC'] = lasio.HeaderItem('LOC', value=location, descr="LOCATION")
las_file.well['CNTY'] = lasio.HeaderItem('CNTY', value=country, descr="COUNTRY")
las_file.well['STAT'] = lasio.HeaderItem('STAT', value=state, descr="STATE")
las_file.well['SRVC'] = lasio.HeaderItem('SRVC', value=logging_coy, descr="SERVICE COMPANY")
las_file.well['DATE'] = lasio.HeaderItem('DATE', value=date, descr="DATE LOGGED")
las_file.well['UWI'] = lasio.HeaderItem('UWI', value=uwi, descr="UNIQUE WELL ID")
las_file.well['API'] = lasio.HeaderItem('API', value=uwi, descr="API NUMBER")

# iii. add other information
las_file.params['SYSM'] = lasio.HeaderItem('SYSM', "", value = "EPCI1601", descr = "SYSTEM MODEL NUMBER")
las_file.params['SYSS'] = lasio.HeaderItem('SYSS', "", value = "135", descr="SYSTEM SERIAL NUMBER")
las_file.params['UCCV'] = lasio.HeaderItem('UCCV', "", value = "1", descr = "SYSTEM VERSION NUMBER")
las_file.params['PRBM'] = lasio.HeaderItem('PRBM', "", value = "GN9506", descr="PROBE MODEL NUMBER")
las_file.params['PRBS'] = lasio.HeaderItem('PRBS', "", value = "143", descr="PROBE SERIAL NUMBER")
las_file.params['PRBV'] = lasio.HeaderItem('PRBV', "", value = "2.2", descr="PROBE VERSION NUMBER")
las_file.params['DELV'] = lasio.HeaderItem('DELV', "", value = "1.10.5", descr="DELOGGER VERSION")

# iv. Add curves
las_file.append_curve('DEPT', log_cleaned['DEPT'], unit='m', descr="DEPTH")
las_file.append_curve('NGAM', log_cleaned['NGAM'], unit='API', descr="Gamma : Natural Gamma")
las_file.append_curve('SN', log_cleaned['SN'], unit='ohm-m', descr='"16" Norm : 16 Inch Normal')
las_file.append_curve('SP', log_cleaned['SP'], unit='mV', descr="S. P. : Spontaneous Potential")
las_file.append_curve('SPR', log_cleaned['SPR'], unit='Ohm', descr="S.P.R. : Single Point Resistance")
las_file.append_curve('LN', log_cleaned['LN'], unit='ohm-m', descr='"64" Norm : 64 Inch Normal')


las_file.header # view header

# 4. WRITE FILE TO SYSTEM / export to a file/directory
# this saves the las file in the same folder as the ggs.py file
las_file.write('Laslog_final.las', mnemonics_header=True, data_section_header="~ASCII") 


# ***********************END OF MAIN CODES******************************************************

# *********************APPENDIX (shorter codes)*************************************************
# To simplify all the cleaning codes as a function:
def log_cleaning(df):
    df_nan = df.replace(-999.25, np.nan)
    df_clean = log_df.fillna(method = 'ffill')
    return df_clean

# d. add curves using a for loop
# create lists of the paramemter measurement units
#units = ['m', 'API', 'ohm.m','mV', 'Ohm', 'Ohm.m']

# las_file.add_curve('DEPT', log_df["DEPT"], unit='m')

# list of parameters
#columns = list(log_cleaned.columns)

#for col, unit in zip(columns, units):
    #las_file.append_curve(col, log_cleaned[col], unit=unit)