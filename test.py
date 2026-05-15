
fp = r'F:\temp\4\zc38_0a65_rx_front-housing_2021_04_20-2.x00.xlsb'
df_raw_0 = pd.read_excel(fp, header=None, engine=engine)

# %%

mask_steps = df_raw_0.astype(str).apply(lambda col: col.str.contains('steps section', case=False, na=False))

step_rows = mask_steps.any(axis=1) 

step_rows

# %%

df = pd.DataFrame(
    [[1, 2], [4, 5], [7, 8]],
    index=["cobra", "viper", "sidewinder"],
    columns=["max_speed", "shield"],
    )

# %%

# ['Housing',
#  'OF',
#  'OP',
#  'OR',
#  'Stoffwechselkäfig',
#  'Surgery',
#  'TI',
#  'Unknown',
#  'OP JoVe']

# %%

set_missing_pigs = {'ZC04',
                    'ZC05',
                    'ZC27',
                    'ZC33',
                    'ZC35',
                    'ZC36',
                    'ZC37',
                    'ZC38',
                    'ZC60',
                    'ZC61',
                    'ZC62',
                    'ZC63',
                    'ZC64',
                    'ZC65',
                    'ZC66',
                    'ZC67',
                    'ZC68',
                    'ZC69'}



# %%

df_zc_12 = df_master[ df_master['sample_ID'] == '' ]

df_zc_12.shape
    # Out[91]: (801, 22)

df_zc_12[:4]
    # Out[92]: 
    #       sample_ID    setup timeline           timestamp   cpu-date  cpu-time  \
    # 42206      ZC12  Housing      N/A 2020-06-29 20:39:33  29-Jun-20  20:39:33   
    # 42207      ZC12  Housing      N/A 2020-06-29 21:39:32  29-Jun-20  21:39:32   
    # 42208      ZC12  Housing      N/A 2020-06-29 22:39:33  29-Jun-20  22:39:33   
    # 42209      ZC12  Housing      N/A 2020-06-29 23:39:33  29-Jun-20  23:39:33   
    
    #       period-time mark-label step-index BB__aver_(ms) HR__aver_(bpm)  \
    # 42206    00:00:00        NaN          1       424.812         143.08   
    # 42207    00:59:59    housing          2       469.984        128.385   
    # 42208    01:59:59    housing          3       496.355        121.778   
    # 42209    02:59:59    housing          4       606.912         99.854   
    
    #       DBP__aver_(mmHg) SBP__aver_(mmHg) MBP__aver_(mmHg) aver__aver_(°C)  \
    # 42206           70.024          114.361           90.424          36.997   
    # 42207           71.254          116.196           90.961          37.531   
    # 42208           74.221          122.757           95.377          37.807   
    # 42209           85.878           138.26          108.437          38.006   
    
    #       aver__aver_(%) HR__aver_(bpm)_1  \
    # 42206            NaN          143.869   
    # 42207            NaN          128.397   
    # 42208            NaN          121.488   
    # 42209            NaN           99.094   
    
    #                                          Source_File  \
    # 42206  zc12_0a65_rx_back-housing_2020_06_29.x00.xlsb   
    # 42207  zc12_0a65_rx_back-housing_2020_06_29.x00.xlsb   
    # 42208  zc12_0a65_rx_back-housing_2020_06_29.x00.xlsb   
    # 42209  zc12_0a65_rx_back-housing_2020_06_29.x00.xlsb   
    
    #                                                                         directory  \
    # 42206  F:\OneDrive - Uniklinik RWTH Aachen\EMKA\data\copy_excel\ZC12\EMKA\Housing   
    # 42207  F:\OneDrive - Uniklinik RWTH Aachen\EMKA\data\copy_excel\ZC12\EMKA\Housing   
    # 42208  F:\OneDrive - Uniklinik RWTH Aachen\EMKA\data\copy_excel\ZC12\EMKA\Housing   
    # 42209  F:\OneDrive - Uniklinik RWTH Aachen\EMKA\data\copy_excel\ZC12\EMKA\Housing   
    
    #       aver__aver_(g)   _2 Abweichung in% HR vs HR  
    # 42206          0.007  NaN                     NaN  
    # 42207          0.007  NaN                     NaN  
    # 42208          0.008  NaN                     NaN  
    # 42209          0.007  NaN                     NaN  

# %%

{'ZC04',
 'ZC05',
 'ZC27',
 'ZC33',
 'ZC35',
 'ZC36',
 'ZC37',
 'ZC38',
 'ZC60',
 'ZC61',
 'ZC62',
 'ZC63',
 'ZC64',
 'ZC65',
 'ZC66',
 'ZC67',
 'ZC68',
 'ZC69'}

# %%


F:\OneDrive - Uniklinik RWTH Aachen\EMKA\data\copy_excel\ZC17\EMKA
F:\OneDrive - Uniklinik RWTH Aachen\EMKA\data\copy_excel\ZC11\EMKA
F:\OneDrive - Uniklinik RWTH Aachen\EMKA\data\copy_excel\ZC08\EMKA
F:\OneDrive - Uniklinik RWTH Aachen\EMKA\data\copy_excel\ZC06\EMKA

# %%

df.loc["viper"]

# df.loc["shield"]


df.loc[["viper", "sidewinder"] , "shield" ]
    # Out[53]: 
    # viper         5
    # sidewinder    8
    # Name: shield, dtype: int64



# %%

time_mismatch = timedelta(hours=0 , minutes=56, seconds=45)
start_time = 11:45:18 - time_mismatch # This is now your Windows time Reference

# %%

import pandas as pd

# If your function output was 10:48:33 on Dec 5th, 2025:
start_time = pd.Timestamp("2025-12-05 10:48:33")

start_time
# Out[53]: Timestamp('2025-12-05 10:48:33')

# %%

d = {"col1": [1, 2], "col2": [3, 4]}
df = pd.DataFrame(data=d)
df

df_attrs = {"A": [10, 20, 30] ,
            "B": [1, 2, 3] ,
            'C':{'x' : 4,
                 'y' : 5
                }
            }


df.attrs = df_attrs 

df.attrs

# %%


output_dir = Path(r'F:\OneDrive - Uniklinik RWTH Aachen\home_cage\Stellar_notocord_tse\analysis__telemetry\dataframe\batch_4\terminal\2512058__SN_921536130')


test_csv = pd.read_csv(r'F:\OneDrive - Uniklinik RWTH Aachen\home_cage\Stellar_notocord_tse\analysis__telemetry\dataframe\batch_4\terminal\2512058__SN_921536130\Dropout_Map.csv')

type(test_csv['start_time'].iloc[1])

# %%

raw_start_time = f.getStartdatetime() # The 'Notocord' time

#===========================================================
#---- shift
# Apply Windows-Time Correction 

# get time_mismatch from : shift.py | difference
# example : file : 2512054__SN_920336131__.edf
    # Since Edf-time - Windows-time = 56:47,
    # Windows-time = Edf-time - 56:47
time_mismatch = timedelta(minutes=56, seconds=43)
start_time = raw_start_time - time_mismatch # This is now your Windows time Reference

# start_time
    # Out[60]: datetime.datetime(2025, 12, 5, 10, 48, 35)
# %%



ecg_digital = f.readSignal(1, digital=True)
# Find the index of the first sample that is NOT zero
first_data_point = np.where(ecg_digital != 0)[0][0]
start_time_sec = first_data_point / 500.0

print(f"The signal actually starts at sample index: {first_data_point}")
print(f"This is {start_time_sec:.2f} seconds into the recording.")

# %%

# read -1, less than 247000 requested!!!
# ---------------------------------------------------------------------------
# IndexError                                Traceback (most recent call last)
# File c:\code\miscellaneous\test.py:103
#     101 ecg_digital = f.readSignal(1, digital=True)
#     102 # Find the index of the first sample that is NOT zero
# --> 103 first_data_point = np.where(ecg_digital != 0)[0][0]
#     104 start_time_sec = first_data_point / 500.0
#     105 

# IndexError: index 0 is out of bounds for axis 0 with size 0

# %%


# --- 2. Create the Enhanced Dropout Map (Dataframe-3) ---
# Identify raw dropout indices where voltage is strictly < -3.5V 
is_dropout_global = ecg_raw <= -3.5
diff = np.diff(is_dropout_global.astype(int))
starts = np.where(diff == 1)[0]
ends = np.where(diff == -1)[0]

# Handle edge cases for recording start/end
if is_dropout_global[0]: starts = np.insert(starts, 0, 0)
if is_dropout_global[-1]: ends = np.append(ends, len(ecg_raw)-1)

# Apply 100ms safety buffer to the map for Program-2's future use
    # this is to avoid finding pick over a potential ringing artefact.
safety_buffer_sec = 0.1 
buffer_samples = int(safety_buffer_sec * sfreq) # e.g., 50 samples at 500Hz
total_samples = len(ecg_raw)

dropout_zones = []

for s, e in zip(starts, ends):
    # Calculate buffered Sample Stamps (clamped to signal boundaries)
    # Using max/min ensures we don't get negative indices or go past the end
    s_buffered = max(0, s - buffer_samples)
    e_buffered = min(total_samples - 1, e + buffer_samples)
    
    # Calculate buffered Timestamps based on these exact indices
    t_start = start_time + timedelta(seconds=s_buffered / sfreq)
    t_end = start_time + timedelta(seconds=e_buffered / sfreq)
    
    dropout_zones.append({
        'start_sample': int(s_buffered), # Original integer index
        'end_sample': int(e_buffered),   # Original integer index
        'start_time': t_start,
        'end_time': t_end
    })

# Save the map with both precision formats 
df_dropouts = pd.DataFrame(dropout_zones)
df_dropouts.to_csv("Dropout_Map.csv", index=False)

# %%

from datetime import datetime, timedelta

def add_time(t1, t2):
    base = datetime.strptime(t1, "%H:%M:%S")
    h, m, s = map(int, t2.split(":"))
    return (base + timedelta(hours=h, minutes=m, seconds=s)).time()

print(add_time("10:37:41", "00:05:57"))
print(add_time("11:10:06", "00:08:02"))
print(add_time("11:45:18", "00:08:00"))

# %%

from datetime import datetime

def time_diff(t1, t2):
    t1_dt = datetime.strptime(t1, "%H:%M:%S")
    t2_dt = datetime.strptime(t2, "%H:%M:%S")
    return t1_dt - t2_dt

# Given times
A  = "10:43:38"
Aw = "09:46:51"

B  = "11:18:08"
Bw = "10:21:25"

C  = "11:53:18"
Cw = "10:56:33"

print(time_diff(A, Aw))
print(time_diff(B, Bw))
print(time_diff(C, Cw))

# %% conditional


a = [0,1,2,3,4]
b = np.array(a)

# %%%'

if a[3] :
    print('1st')
else :
    print('2nd')

# %%%'

# for a[0] : the corresponding value : 0 : result : 2nd :  
# for other values : result : 1st.

# so this means : if

# %%%'

# more direct way to do this.
# if you put 0 : nothing will be printed.
# if you put any other number : 'test' : will be printed.

if 2 :
    print('test')

# %%
import numpy as np

# %%
import pandas as pd

 #%%


type( np.where( b<4 ) )

2+2
a = 2

3+3


# %%

np.append(b, 8 )

6+5

4+5

# %%

'f' + 's'

