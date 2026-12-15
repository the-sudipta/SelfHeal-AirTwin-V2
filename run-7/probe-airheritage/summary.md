# Zenodo record 23504137: AirHeritage Datalake: Multi-site, Multi-season, Multi Unit dataset including Fixed and Mobile Citizen science data from networked Air Quality Low-Cost Multi-Sensors devices and reference stations

- DOI: 10.5281/zenodo.23504137; licence: {'id': 'cc-by-4.0'}
- published: 2026-10-20

## Description

<p>This datalake comprises several datasets from&nbsp;<strong>37 networked low cost air quality multisensors</strong> (<strong>30</strong> <strong>mobile</strong> ENEA MONICA(tm) +&nbsp;<strong>7</strong> <strong>fixed</strong>) along with <strong>3</strong> (fixed) + <strong>1</strong> (mobile) <strong>reference stations</strong> operated by Campania Regional Envronmental Protection Agency. The datalake is organized in 3 main directories respectively related to fixed nodes, mobile nodes and nearby reference stations including a mobile laboratory used for colocation campaigns; each subdirectory include its own metadata description file.</p>
<p>Data, curated by Energy and Data Science Laboratory of ENEA, include multi-weeks colocation periods when low cost devices have been colocated with reference stations as well as operational periods during which sensors are deployed for fixed or mobile monitoring campaigns. Data have been recorded during 2021 and 2022 in a<strong> pervasive, multi-site, multi-seasonal deployment</strong> in Portici, a densely populated small area city (4km2, 55k + inhabitants) located 7km south of Naples, Italy.</p>
<p>The datalake consists in actual sensors and reference intrumentations timeseries along with metadata description files with&nbsp; &nbsp;deployment dates and location data. The dataset files include high sampling frequency raw sensor data of quality-controlled sensor network along with co-located reference stations data sets. Sensor data include electrochemical sensors data (intended target pollutants: NO2, O3, CO), Optical sensor data (PM2.5, PM10, PM1) readings along with meteorological parameters. c</p>
<p>Further description of sensors and reference instruments are reported in the accompanying paper (see citation request).</p>
<p>The dataset can be used for&nbsp;</p>
<ul>
<li>&nbsp;<strong>advanced (remote/universal/in field) data driven calibration strategies</strong> test or development including <strong>machine learning </strong>models</li>
<li><strong>mobile opportunistic data fusion</strong> methods development</li>
<li><strong>geomatics and data assimilation</strong> models studies</li>
</ul>
<p>as well as low cost sensor characterization performance studies.&nbsp;</p>
<p>Changelog:</p>
<p>-Version 2: Improves description of fixed nodes dataset including known HW/TLC issues. Fixes a file concatenation issue affecting fixed nodes recordings (commercial stations) in version 1: from the July 2021 relocation events onward, the data files of stations 102&ndash;107 contained records originating from the preceding numbered station (101-106). Affected files have been regenerated from the original database records. Mobile nodes and regulatory data files were unaffected. Fixed nodes data now include all multisensors' transducers data for completeness. Duplicated records in the mobile node no. 362 colocation file have been removed. Dataset v2 now include co2 (co2mA) sensors which is malfunctioning in all stations, the column is only retained for completeness and should not be used.</p>

## Files

- `NewFixedNodes.zip`: 138,145,281 bytes
### Archive `NewFixedNodes.zip`: 10 members

- `NewFixedNodes/`: 1 members
- `NewFixedNodes/COLOCATION&OPERATION_NEW`: 8 members
- `NewFixedNodes/Description_new.txt`: 1 members

#### `NewFixedNodes.zip!NewFixedNodes/COLOCATION&OPERATION_NEW/AQ101_merged.csv` (60,000,000 bytes)

```
AE_WE_mV,CO2mA,CO_WE_mV,NO2_AE_mV,NO2_WE_mV,OX_AE_mV,OX_WE_mV,P0,P1,P10,P11,P12,P13,P14,P15,P16,P17,P18,P19,P2,P20,P21,P22,P23,P3,P4,P5,P6,P7,P8,P9,batt_V,humRelPercent,pm10_mg_m3,pm1_mg_m3,pm2_5_mg_m3,press_mBar,source_V,station,temp_celsius,utc
398.67,4.0,849.792,238.115,247.714,143.946,156.823,49.0,9.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.9,0.0,0.0,0.0,0.0,1.4,1.39,1.17,0.33,0.195,0.121,0.0,13.0,57.0,7.9,1.4,4.2,1009.67,14.9,AQ101,22.76,2020-10-01T09:38:00.000Z
390.284,4.0,797.578,237.757,246.677,148.701,158.136,49.0,9.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.9,0.0,0.0,0.0,0.0,1.3,1.54,1.28,0.37,0.212,0.17,0.0,13.0,57.0,9.1,1.4,4.4,1009.66,15.0,AQ101,22.78,2020-10-01T09:40:00.000Z
355.458,4.0,560.946,231.237,237.845,171.617,190.914,63.0,11.0,0.024,0.0,0.0718,0.0,0.0,0.0,0.0,0.0,0.0,0.0,4.6,0.0,0.0,0.0,0.0,1.2,1.85,1.39,0.48,0.217,0.217,0.0,13.4,56.0,16.8,1.7,5.2,1009.66,15.1,AQ101,23.05,2020-10-01T10:10:00.000Z
352.235,4.0,550.989,231.011,238.153,168.878,185.763,56.0,10.0,0.024,0.023,0.0231,0.0,0.0,0.0,0.0,0.0,0.0,0.0,4.5,0.0,0.0,0.0,0.0,1.4,1.77,1.39,0.53,0.163,0.092,0.046,13.4,57.0,13.8,1.6,4.9,1009.68,17.4,AQ101,22.98,2020-10-01T10:12:00.000Z
338.849,4.0,562.328,230.049,238.944,176.648,200.896,82.0,12.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,4.3,0.0,0.0,0.0,0.0,1.3,1.56,1.56,0.77,0.205,0.18,0.044,13.3,58.0,12.4,1.9,5.8,1009.73,15.4,AQ101,23.04,2020-10-01T10:24:00.000Z
```
- rows read: 262,870; columns (41): 
  AE_WE_mV, CO2mA, CO_WE_mV, NO2_AE_mV, NO2_WE_mV, OX_AE_mV, OX_WE_mV, P0, P1, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P2, P20, P21, P22, P23, P3, P4, P5, P6, P7, P8, P9, batt_V, humRelPercent, pm10_mg_m3, pm1_mg_m3, pm2_5_mg_m3, press_mBar, source_V, station, temp_celsius, utc
- non-missing share of numeric columns: {"AE_WE_mV": 1.0, "CO2mA": 1.0, "CO_WE_mV": 1.0, "NO2_AE_mV": 1.0, "NO2_WE_mV": 1.0, "OX_AE_mV": 1.0, "OX_WE_mV": 1.0, "P0": 1.0, "P1": 1.0, "P10": 1.0, "P11": 1.0, "P12": 1.0, "P13": 1.0, "P14": 1.0, "P15": 1.0, "P16": 1.0, "P17": 1.0, "P18": 1.0, "P19": 1.0, "P2": 1.0, "P20": 1.0, "P21": 1.0, "P22": 1.0, "P23": 1.0, "P3": 1.0, "P4": 1.0, "P5": 1.0, "P6": 1.0, "P7": 1.0, "P8": 1.0, "P9": 1.0, "batt_V": 1.0, "humRelPercent": 1.0, "pm10_mg_m3": 1.0, "pm1_mg_m3": 1.0, "pm2_5_mg_m3": 1.0, "press_mBar": 1.0, "source_V": 1.0, "temp_celsius": 1.0}

#### `NewFixedNodes.zip!NewFixedNodes/COLOCATION&OPERATION_NEW/AQ102_merged.csv` (60,000,000 bytes)

```
AE_WE_mV,CO2mA,CO_WE_mV,NO2_AE_mV,NO2_WE_mV,OX_AE_mV,OX_WE_mV,P0,P1,P10,P11,P12,P13,P14,P15,P16,P17,P18,P19,P2,P20,P21,P22,P23,P3,P4,P5,P6,P7,P8,P9,batt_V,humRelPercent,pm10_mg_m3,pm1_mg_m3,pm2_5_mg_m3,press_mBar,source_V,station,temp_celsius,utc
318.904,4.0,390.127,226.098,212.548,218.328,226.576,230.0,17.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.2,0.0,0.0,0.0,0.0,0.5,0.76,0.49,0.45,0.158,0.119,0.039,13.0,39.0,9.8,3.4,5.3,1017.16,14.5,AQ102,34.08,2020-09-13T15:18:00.000Z
322.586,4.0,451.33,225.709,213.114,217.75,227.311,257.0,18.0,0.0,0.021,0.0,0.0207,0.0,0.0,0.0,0.0,0.0,0.0,3.8,0.0,0.0,0.0,0.0,0.9,0.74,0.37,0.37,0.186,0.061,0.063,13.0,40.0,12.6,3.8,5.6,1017.18,16.9,AQ102,34.08,2020-09-13T15:20:00.000Z
323.132,4.0,538.589,225.841,219.76,217.637,227.581,259.0,19.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.5,0.0,0.0,0.0,0.0,0.7,0.83,0.59,0.55,0.123,0.019,0.041,13.0,41.0,9.1,3.8,5.9,1017.19,14.5,AQ102,34.07,2020-09-13T15:22:00.000Z
323.528,4.0,639.097,226.18,218.818,217.48,226.645,275.0,20.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,4.4,0.0,0.0,0.0,0.0,0.7,0.86,0.55,0.4,0.147,0.063,0.041,13.0,40.0,9.7,4.1,6.1,1017.23,14.5,AQ102,34.03,2020-09-13T15:24:00.000Z
319.928,4.0,483.216,226.255,216.223,217.272,226.167,259.0,21.0,0.043,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.8,0.0,0.0,0.0,0.0,0.8,1.12,0.73,0.33,0.266,0.083,0.02,13.0,40.0,12.1,4.0,6.3,1017.23,14.5,AQ102,33.98,2020-09-13T15:26:00.000Z
```
- rows read: 263,510; columns (41): 
  AE_WE_mV, CO2mA, CO_WE_mV, NO2_AE_mV, NO2_WE_mV, OX_AE_mV, OX_WE_mV, P0, P1, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P2, P20, P21, P22, P23, P3, P4, P5, P6, P7, P8, P9, batt_V, humRelPercent, pm10_mg_m3, pm1_mg_m3, pm2_5_mg_m3, press_mBar, source_V, station, temp_celsius, utc
- non-missing share of numeric columns: {"AE_WE_mV": 1.0, "CO2mA": 1.0, "CO_WE_mV": 1.0, "NO2_AE_mV": 1.0, "NO2_WE_mV": 1.0, "OX_AE_mV": 1.0, "OX_WE_mV": 1.0, "P0": 1.0, "P1": 1.0, "P10": 1.0, "P11": 1.0, "P12": 1.0, "P13": 1.0, "P14": 1.0, "P15": 1.0, "P16": 1.0, "P17": 1.0, "P18": 1.0, "P19": 1.0, "P2": 1.0, "P20": 1.0, "P21": 1.0, "P22": 1.0, "P23": 1.0, "P3": 1.0, "P4": 1.0, "P5": 1.0, "P6": 1.0, "P7": 1.0, "P8": 1.0, "P9": 1.0, "batt_V": 1.0, "humRelPercent": 1.0, "pm10_mg_m3": 1.0, "pm1_mg_m3": 1.0, "pm2_5_mg_m3": 1.0, "press_mBar": 1.0, "source_V": 1.0, "temp_celsius": 1.0}

#### `NewFixedNodes.zip!NewFixedNodes/COLOCATION&OPERATION_NEW/AQ103_merged.csv` (60,000,000 bytes)

```
AE_WE_mV,CO2mA,CO_WE_mV,NO2_AE_mV,NO2_WE_mV,OX_AE_mV,OX_WE_mV,P0,P1,P10,P11,P12,P13,P14,P15,P16,P17,P18,P19,P2,P20,P21,P22,P23,P3,P4,P5,P6,P7,P8,P9,batt_V,humRelPercent,pm10_mg_m3,pm1_mg_m3,pm2_5_mg_m3,press_mBar,source_V,station,temp_celsius,utc
339.044,4.0,442.033,227.411,238.781,216.506,208.352,57.0,4.0,0.026,0.024,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.3,0.0,0.0,0.0,0.0,0.4,0.39,0.23,0.15,0.024,0.023,0.028,13.8,44.0,5.8,0.9,1.7,999.04,20.5,AQ103,28.13,2020-08-03T15:48:00.000Z
337.184,4.0,440.104,227.273,238.398,215.746,207.247,41.0,4.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0238,0.0,0.0,0.0,1.3,0.0,0.0,0.0,0.0,0.6,0.5,0.27,0.12,0.074,0.072,0.024,13.7,44.0,5.1,0.8,1.7,999.02,0.0,AQ103,28.21,2020-08-03T15:50:00.000Z
4758.15,4.0,4705.875,300.38,312.485,39.097,0.553,25.0,4.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,2.1,0.0,0.0,0.0,0.0,0.8,1.09,0.52,0.29,0.13,0.064,0.064,12.9,53.0,6.5,0.7,2.5,1007.43,17.3,AQ103,22.94,2020-09-30T12:34:00.000Z
2460.1,4.0,4700.209,260.453,268.644,37.728,0.377,25.0,3.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.9,0.0,0.0,0.0,0.0,0.8,0.71,0.57,0.5,0.05,0.133,0.053,13.5,51.0,7.1,0.7,2.5,1007.39,17.2,AQ103,23.4,2020-09-30T12:36:00.000Z
1114.008,4.0,4654.251,250.339,258.945,37.025,0.377,27.0,4.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,2.4,0.0,0.0,0.0,0.0,0.3,0.75,0.72,0.52,0.127,0.055,0.053,13.5,49.0,6.7,0.7,2.7,1007.39,15.6,AQ103,23.9,2020-09-30T12:38:00.000Z
```
- rows read: 267,233; columns (41): 
  AE_WE_mV, CO2mA, CO_WE_mV, NO2_AE_mV, NO2_WE_mV, OX_AE_mV, OX_WE_mV, P0, P1, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P2, P20, P21, P22, P23, P3, P4, P5, P6, P7, P8, P9, batt_V, humRelPercent, pm10_mg_m3, pm1_mg_m3, pm2_5_mg_m3, press_mBar, source_V, station, temp_celsius, utc
- non-missing share of numeric columns: {"AE_WE_mV": 1.0, "CO2mA": 1.0, "CO_WE_mV": 1.0, "NO2_AE_mV": 1.0, "NO2_WE_mV": 1.0, "OX_AE_mV": 1.0, "OX_WE_mV": 1.0, "P0": 1.0, "P1": 1.0, "P10": 1.0, "P11": 1.0, "P12": 1.0, "P13": 1.0, "P14": 1.0, "P15": 1.0, "P16": 1.0, "P17": 1.0, "P18": 1.0, "P19": 1.0, "P2": 1.0, "P20": 1.0, "P21": 1.0, "P22": 1.0, "P23": 1.0, "P3": 1.0, "P4": 1.0, "P5": 1.0, "P6": 1.0, "P7": 1.0, "P8": 1.0, "P9": 1.0, "batt_V": 1.0, "humRelPercent": 0.68, "pm10_mg_m3": 1.0, "pm1_mg_m3": 1.0, "pm2_5_mg_m3": 1.0, "press_mBar": 0.68, "source_V": 1.0, "temp_celsius": 0.68}

#### `NewFixedNodes.zip!NewFixedNodes/COLOCATION&OPERATION_NEW/AQ104_merged.csv` (60,000,000 bytes)

```
AE_WE_mV,CO2mA,CO_WE_mV,NO2_AE_mV,NO2_WE_mV,OX_AE_mV,OX_WE_mV,P0,P1,P10,P11,P12,P13,P14,P15,P16,P17,P18,P19,P2,P20,P21,P22,P23,P3,P4,P5,P6,P7,P8,P9,batt_V,humRelPercent,pm10_mg_m3,pm1_mg_m3,pm2_5_mg_m3,press_mBar,source_V,station,temp_celsius,utc
337.04,4.0,412.0,240.942,218.893,218.824,243.404,301.0,28.0,0.02,0.061,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,5.3,0.0,0.0,0.0,0.0,0.9,1.2,0.74,0.42,0.182,0.1,0.02,13.5,37.0,15.6,4.7,7.2,1014.22,18.1,AQ104,34.55,2020-09-13T15:18:00.000Z
335.451,4.0,421.108,240.069,218.435,218.855,245.603,310.0,27.0,0.039,0.02,0.0196,0.0,0.0,0.0,0.0,0.0,0.0,0.0,4.7,0.0196,0.0,0.0,0.0,1.0,1.08,0.71,0.51,0.178,0.119,0.039,13.5,38.0,16.5,4.8,7.3,1014.23,18.3,AQ104,34.57,2020-09-13T15:20:00.000Z
331.901,4.0,421.158,240.0,216.77,218.334,242.406,312.0,27.0,0.02,0.0,0.0196,0.0,0.0,0.0,0.0,0.0,0.02,0.0,4.5,0.0196,0.0,0.0,0.0,1.2,1.27,0.88,0.64,0.078,0.117,0.059,13.5,38.0,15.5,4.8,7.6,1014.24,18.2,AQ104,34.56,2020-09-13T15:22:00.000Z
326.876,4.0,414.098,240.257,216.362,217.775,241.357,307.0,28.0,0.06,0.041,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,5.3,0.0,0.0,0.0,0.0,1.0,1.04,0.75,0.43,0.242,0.12,0.103,13.5,38.0,19.1,4.8,7.4,1014.24,17.7,AQ104,34.52,2020-09-13T15:24:00.000Z
331.342,4.0,410.473,240.251,217.053,218.19,243.241,311.0,28.0,0.039,0.02,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,5.7,0.0,0.0,0.0,0.0,0.9,1.11,0.79,0.69,0.203,0.221,0.121,13.5,38.0,19.5,4.9,7.9,1014.23,18.2,AQ104,34.45,2020-09-13T15:26:00.000Z
```
- rows read: 267,430; columns (41): 
  AE_WE_mV, CO2mA, CO_WE_mV, NO2_AE_mV, NO2_WE_mV, OX_AE_mV, OX_WE_mV, P0, P1, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P2, P20, P21, P22, P23, P3, P4, P5, P6, P7, P8, P9, batt_V, humRelPercent, pm10_mg_m3, pm1_mg_m3, pm2_5_mg_m3, press_mBar, source_V, station, temp_celsius, utc
- non-missing share of numeric columns: {"AE_WE_mV": 1.0, "CO2mA": 1.0, "CO_WE_mV": 1.0, "NO2_AE_mV": 1.0, "NO2_WE_mV": 1.0, "OX_AE_mV": 1.0, "OX_WE_mV": 1.0, "P0": 0.65, "P1": 0.65, "P10": 1.0, "P11": 1.0, "P12": 1.0, "P13": 1.0, "P14": 1.0, "P15": 1.0, "P16": 1.0, "P17": 1.0, "P18": 1.0, "P19": 1.0, "P2": 1.0, "P20": 1.0, "P21": 1.0, "P22": 1.0, "P23": 1.0, "P3": 1.0, "P4": 1.0, "P5": 1.0, "P6": 1.0, "P7": 1.0, "P8": 1.0, "P9": 1.0, "batt_V": 1.0, "humRelPercent": 1.0, "pm10_mg_m3": 1.0, "pm1_mg_m3": 1.0, "pm2_5_mg_m3": 1.0, "press_mBar": 1.0, "source_V": 1.0, "temp_celsius": 1.0}

#### `NewFixedNodes.zip!NewFixedNodes/COLOCATION&OPERATION_NEW/AQ105_merged.csv` (60,000,000 bytes)

```
AE_WE_mV,CO2mA,CO_WE_mV,NO2_AE_mV,NO2_WE_mV,OX_AE_mV,OX_WE_mV,P0,P1,P10,P11,P12,P13,P14,P15,P16,P17,P18,P19,P2,P20,P21,P22,P23,P3,P4,P5,P6,P7,P8,P9,batt_V,humRelPercent,pm10_mg_m3,pm1_mg_m3,pm2_5_mg_m3,press_mBar,source_V,station,temp_celsius,utc
319.69,4.0,364.554,226.123,218.014,215.344,219.289,286.0,19.0,0.022,0.0,0.0232,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.7,0.0,0.0,0.0,0.0,0.6,0.86,0.67,0.44,0.204,0.048,0.092,13.0,40.0,14.2,4.2,6.4,1016.96,14.6,AQ105,34.45,2020-09-13T15:18:00.000Z
324.947,4.0,368.455,217.744,202.824,215.796,220.212,280.0,19.0,0.0,0.0,0.0232,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.1,0.0,0.0,0.0,0.0,0.5,0.88,0.41,0.44,0.095,0.113,0.023,13.0,39.0,11.1,4.0,5.8,1016.96,16.7,AQ105,34.46,2020-09-13T15:20:00.000Z
326.003,4.0,370.804,226.664,220.539,215.689,225.483,303.0,20.0,0.023,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.6,0.0,0.0,0.0,0.0,0.8,0.92,0.68,0.44,0.184,0.206,0.07,13.0,41.0,14.4,4.4,6.8,1016.93,14.6,AQ105,34.53,2020-09-13T15:22:00.000Z
322.51,4.0,371.118,227.116,220.803,215.828,224.955,304.0,22.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.8,0.0,0.0,0.0,0.0,0.9,0.96,0.65,0.78,0.07,0.185,0.047,13.0,42.0,12.9,4.5,7.2,1016.99,16.7,AQ105,34.46,2020-09-13T15:24:00.000Z
319.57,4.0,371.457,227.003,220.62,215.62,225.093,303.0,21.0,0.024,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.8,0.0,0.0,0.0,0.0,1.0,0.96,0.74,0.56,0.045,0.113,0.045,13.0,42.0,12.0,4.5,6.8,1017.01,14.6,AQ105,34.36,2020-09-13T15:26:00.000Z
```
- rows read: 261,108; columns (41): 
  AE_WE_mV, CO2mA, CO_WE_mV, NO2_AE_mV, NO2_WE_mV, OX_AE_mV, OX_WE_mV, P0, P1, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P2, P20, P21, P22, P23, P3, P4, P5, P6, P7, P8, P9, batt_V, humRelPercent, pm10_mg_m3, pm1_mg_m3, pm2_5_mg_m3, press_mBar, source_V, station, temp_celsius, utc
- non-missing share of numeric columns: {"AE_WE_mV": 1.0, "CO2mA": 1.0, "CO_WE_mV": 1.0, "NO2_AE_mV": 1.0, "NO2_WE_mV": 1.0, "OX_AE_mV": 1.0, "OX_WE_mV": 1.0, "P0": 1.0, "P1": 1.0, "P10": 1.0, "P11": 1.0, "P12": 1.0, "P13": 1.0, "P14": 1.0, "P15": 1.0, "P16": 1.0, "P17": 1.0, "P18": 1.0, "P19": 1.0, "P2": 1.0, "P20": 1.0, "P21": 1.0, "P22": 1.0, "P23": 1.0, "P3": 1.0, "P4": 1.0, "P5": 1.0, "P6": 1.0, "P7": 1.0, "P8": 1.0, "P9": 1.0, "batt_V": 1.0, "humRelPercent": 1.0, "pm10_mg_m3": 1.0, "pm1_mg_m3": 1.0, "pm2_5_mg_m3": 1.0, "press_mBar": 1.0, "source_V": 1.0, "temp_celsius": 1.0}

#### `NewFixedNodes.zip!NewFixedNodes/COLOCATION&OPERATION_NEW/AQ106_merged.csv` (60,000,000 bytes)

```
AE_WE_mV,CO2mA,CO_WE_mV,NO2_AE_mV,NO2_WE_mV,OX_AE_mV,OX_WE_mV,P0,P1,P10,P11,P12,P13,P14,P15,P16,P17,P18,P19,P2,P20,P21,P22,P23,P3,P4,P5,P6,P7,P8,P9,batt_V,humRelPercent,pm10_mg_m3,pm1_mg_m3,pm2_5_mg_m3,press_mBar,source_V,station,temp_celsius,utc
344.584,4.0,409.298,226.098,218.843,215.696,248.869,234.0,16.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.9,0.0,0.0,0.0,0.0,0.8,0.87,0.66,0.38,0.04,0.06,0.021,13.1,36.0,7.9,3.5,5.4,1014.43,14.8,AQ106,35.5,2020-09-13T15:18:00.000Z
344.358,4.0,431.881,226.167,220.156,215.388,248.807,257.0,18.0,0.041,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.7,0.0,0.0,0.0,0.0,0.8,0.87,0.55,0.34,0.139,0.098,0.06,13.1,37.0,11.9,3.8,5.7,1014.42,14.8,AQ106,35.48,2020-09-13T15:20:00.000Z
345.834,4.0,416.78,226.299,219.465,215.382,248.901,257.0,19.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.5,0.0,0.0,0.0,0.0,0.9,0.85,0.66,0.37,0.192,0.096,0.076,13.1,37.0,11.2,3.8,6.0,1014.48,14.8,AQ106,35.48,2020-09-13T15:22:00.000Z
340.407,4.0,409.983,226.211,219.213,215.168,249.228,264.0,18.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.7,0.0,0.0,0.0,0.0,0.5,0.95,0.78,0.34,0.083,0.102,0.062,13.1,37.0,10.3,3.9,5.9,1014.49,14.8,AQ106,35.44,2020-09-13T15:24:00.000Z
343.409,4.0,461.317,225.991,220.784,215.375,250.484,261.0,19.0,0.019,0.0,0.0197,0.0,0.0,0.0,0.0,0.0,0.0,0.0,3.9,0.0,0.0,0.0,0.0,0.5,1.15,0.67,0.43,0.176,0.019,0.059,13.1,37.0,12.2,3.9,6.1,1014.49,14.8,AQ106,35.39,2020-09-13T15:26:00.000Z
```
- rows read: 263,399; columns (41): 
  AE_WE_mV, CO2mA, CO_WE_mV, NO2_AE_mV, NO2_WE_mV, OX_AE_mV, OX_WE_mV, P0, P1, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P2, P20, P21, P22, P23, P3, P4, P5, P6, P7, P8, P9, batt_V, humRelPercent, pm10_mg_m3, pm1_mg_m3, pm2_5_mg_m3, press_mBar, source_V, station, temp_celsius, utc
- non-missing share of numeric columns: {"AE_WE_mV": 1.0, "CO2mA": 1.0, "CO_WE_mV": 1.0, "NO2_AE_mV": 1.0, "NO2_WE_mV": 1.0, "OX_AE_mV": 1.0, "OX_WE_mV": 1.0, "P0": 0.92, "P1": 0.92, "P10": 1.0, "P11": 1.0, "P12": 1.0, "P13": 1.0, "P14": 1.0, "P15": 1.0, "P16": 1.0, "P17": 1.0, "P18": 1.0, "P19": 1.0, "P2": 1.0, "P20": 1.0, "P21": 1.0, "P22": 1.0, "P23": 1.0, "P3": 1.0, "P4": 1.0, "P5": 1.0, "P6": 1.0, "P7": 1.0, "P8": 1.0, "P9": 1.0, "batt_V": 1.0, "humRelPercent": 1.0, "pm10_mg_m3": 1.0, "pm1_mg_m3": 1.0, "pm2_5_mg_m3": 1.0, "press_mBar": 1.0, "source_V": 1.0, "temp_celsius": 1.0}

#### `NewFixedNodes.zip!NewFixedNodes/COLOCATION&OPERATION_NEW/AQ107_merged.csv` (60,000,000 bytes)

```
AE_WE_mV,CO2mA,CO_WE_mV,NO2_AE_mV,NO2_WE_mV,OX_AE_mV,OX_WE_mV,P0,P1,P10,P11,P12,P13,P14,P15,P16,P17,P18,P19,P2,P20,P21,P22,P23,P3,P4,P5,P6,P7,P8,P9,batt_V,humRelPercent,pm10_mg_m3,pm1_mg_m3,pm2_5_mg_m3,press_mBar,source_V,station,temp_celsius,utc
342.373,4.0,434.57,219.471,228.115,225.539,218.516,39.0,4.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,2.2,0.0,0.0,0.0,0.0,0.7,0.6,0.24,0.28,0.055,0.029,0.048,13.8,45.0,4.5,0.8,2.0,999.03,20.5,AQ107,27.65,2020-08-03T15:48:00.000Z
344.905,4.0,436.643,219.741,228.667,225.564,219.05,37.0,4.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0242,2.2,0.0,0.0,0.0,0.0,0.8,0.85,0.46,0.19,0.098,0.0,0.025,13.8,45.0,4.2,0.8,2.2,999.0,0.0,AQ107,27.66,2020-08-03T15:50:00.000Z
1730.597,4.0,4711.414,322.736,338.604,37.986,0.377,19.0,4.0,0.052,0.024,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,2.1,0.0,0.0,0.0,0.0,1.1,0.85,1.04,0.46,0.255,0.238,0.142,13.5,51.0,16.6,0.7,3.5,1006.81,18.9,AQ107,23.57,2020-09-30T12:58:00.000Z
942.554,4.0,4669.183,294.726,305.254,37.364,0.377,19.0,5.0,0.024,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,2.5,0.0,0.0,0.0,0.0,0.6,1.14,0.71,0.37,0.252,0.176,0.076,13.5,49.0,10.7,0.7,3.0,1006.75,18.9,AQ107,23.98,2020-09-30T13:00:00.000Z
754.454,4.0,3885.92,280.353,289.324,48.997,6.803,20.0,4.0,0.025,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0207,2.1,0.0,0.0,0.0,0.0,0.7,1.01,0.7,0.33,0.311,0.099,0.075,13.5,48.0,10.0,0.7,2.9,1006.73,18.9,AQ107,24.31,2020-09-30T13:02:00.000Z
```
- rows read: 260,284; columns (41): 
  AE_WE_mV, CO2mA, CO_WE_mV, NO2_AE_mV, NO2_WE_mV, OX_AE_mV, OX_WE_mV, P0, P1, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P2, P20, P21, P22, P23, P3, P4, P5, P6, P7, P8, P9, batt_V, humRelPercent, pm10_mg_m3, pm1_mg_m3, pm2_5_mg_m3, press_mBar, source_V, station, temp_celsius, utc
- non-missing share of numeric columns: {"AE_WE_mV": 1.0, "CO2mA": 1.0, "CO_WE_mV": 1.0, "NO2_AE_mV": 1.0, "NO2_WE_mV": 1.0, "OX_AE_mV": 1.0, "OX_WE_mV": 1.0, "P0": 1.0, "P1": 1.0, "P10": 1.0, "P11": 1.0, "P12": 1.0, "P13": 1.0, "P14": 1.0, "P15": 1.0, "P16": 1.0, "P17": 1.0, "P18": 1.0, "P19": 1.0, "P2": 1.0, "P20": 1.0, "P21": 1.0, "P22": 1.0, "P23": 1.0, "P3": 1.0, "P4": 1.0, "P5": 1.0, "P6": 1.0, "P7": 1.0, "P8": 1.0, "P9": 1.0, "batt_V": 1.0, "humRelPercent": 1.0, "pm10_mg_m3": 1.0, "pm1_mg_m3": 1.0, "pm2_5_mg_m3": 1.0, "press_mBar": 1.0, "source_V": 1.0, "temp_celsius": 1.0}

#### `NewFixedNodes/Description_new.txt` (full text)

```
Authors: 
ENEA - Italian Agency for New Technologies, Energy and Sustainable Economic Development
Sensors and Photovoltaics Application Laboratory
Portici Research Center

Funding Projects: UIA-AirHeritage, H2020-VIDIS

Location : City of Portici (Naples) - Italy
Number of Stations: 7 - AQ101->AQ107
Sensors type: Alphasense B4 (CO, NO2, O3) Alphasense OPC N2 (PM10, PM2.5)
Multisensor Station: Prototype IoT multisensor station - Vendor: Digiteco SRL (Italy) 
Station Owner: Compune di Portici

Data are received from commercial platforms through their API system, and are provided as they were received and stored. Stations dataset files are reconstructed from original database records.

-File record description (coloumns in alphabetical order in the files):

utc -> UTC time readings
Station: Station ID
batt/source_V: Battery or External Power Source Voltage

XXX_WE_mV with XXX in <NO2, OX>: NO2/O3 Sensor Working Electrode potential in mV (wrt Reference Electrode)
XXX_AE_mV with XXX in <NO2, OX>: NO2/O3 Sensor Auxiliary Electrode potential in mV (wrt Reference Electrode)

CO_WE_mV CO Sensor Working Electrode potential in mV (wrt Reference Electrode)
AE_WE_mV CO Sensor Auxiliary Electrode potential in mV (wrt Reference Electrode)

CO2mA: uncalibrated readings from CO2 sensor in mA

P0-P23 : OPC N2 sensor raw output (sized particle counting, see later in this doc for sized bin details)
pm(10/2_5,1)_mg_m3: Vendor calibrated mass reading for PM10/PM2.5/PM1 fraction respectively 

temp_celsius: unit sampled Temperature readings in °C
humRelPercent: unit sampled Relative humidity expressed in percentage units
press_mBar: unit sampled Pressure data in mBar

-OPC N2 Sized Bin info:
Bin 0: 0.35 μm - 0.38 μm; Bin 1: 0.38 μm - 0.41 μm; Bin 2: 0.41 μm - 0.44 μm; Bin 3: 0.44 μm - 0.47 μm; Bin 4: 0.47 μm - 0.50 μm; Bin 5: 0.50 μm - 0.53 μm; Bin 6: 0.53 μm - 0.56 μm; Bin 7: 0.56 μm - 0.59 μm; Bin 8: 0.59 μm - 0.62 μm; Bin 9: 0.62 μm - 0.65 μm; Bin 10: 0.65 μm - 0.68 μm; Bin 11: 0.68 μm - 0.71 μm; Bin 12: 0.71 μm - 0.74 μm; Bin 13: 0.74 μm - 0.77 μm; Bin 14: 0.77 μm - 0.80 μm; Bin 15: 0.80 μm - 0.83 μm; Bin 16: 0.83 μm - 0.86 μm; Bin 17: 0.86 μm - 0.89 μm; Bin 18: 0.89 μm - 0.92 μm; Bin 19: 0.92 μm - 0.95 μm; Bin 20: 0.95 μm - 0.98 μm; Bin 21: 0.98 μm - 1.02 μm; Bin 22: 1.02 μm - 1.10 μm; Bin 23: 1.10 μm - 2.00 μm

-The dataset encompasses 3 phases detailed in the following:

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
1. Preoperative Deployment 
All recordings dated in 2020 were recorded before the first colocation period in operative deployment sites.
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
2. Station co-location periods with reference analyzers (see COLOCATION directory files) and Location:

3 Full Fleet Colocation Periods, during which the nodes are co-located with a mobile regulatory grade analyzer truck by ARPAC (Campania Environmental Protection Agency).


1st: From 2021 Jan, 13th to 2021 Mar, 24th @ Portici Waterfront Entrance (40.821721, 14.324336, about 20m from a main road)
[The seven fixed station were deployed at colocation site on Feb, 11th and removed on April 14th (after the departure of the ARPAC truck] to be deployed in their position confirmed on April 22th] 

2nd: From 2021 Jul, 4th  to 2021 Oct, 4th  @ Portici Isola Ecologica (40.825580, 14.332982, about 25m from a main road) - The colocation period is divided in three phases, it was actually suspended on Jul,27th (first short suspension) 
and Jul 30th (second long suspension) due to emergency operative redeployment of mobile regulatory grade truck by ARPAC and finally reactivated when the truck was redeployed @ Portici Isola Ecologica on Aug, 23th.
[The seven fixed station were deployed at colocation site on July, 10th, 2021 and removed on  September 30th to be deployed in their position] 

3rd: From 2022, Jan 11th to 2022 Apr, 12th @ Portici Scuola Da Vinci Comes - Viale Bernini (40.8170813,14.3426628, less than 50m from a main road)
[The seven fixed station were deployed at colocation site on March 3rd, 2022 and were never redeployed continuing to work at the site even after ARPAC regulatory grade truck removal on April 13th, 2022] 
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
3. Station Operative Deployment Locations:

AQ101 

long:14.337345123291016
lat:40.81184387207031
	
AQ102  
long:14.330756187438965
lat:40.818115234375

AQ103  
long:14.34794807434082
lat:40.8187370300293

AQ104 
long:14.331936836242676
lat:40.8250846862793

AQ105  
long:14.324498176574707
lat:40.821929931640625

AQ106  
long:14.339262962341309
lat:40.81422424316406

AQ107  
long:14.346156120300293
lat:40.82683563232422
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Known HW/TLC Issues


- AQ103 time coverage ends in March 3, 2022
- AQ104 OPC-N2 (reported NaNs) and Pressure Sensor (multiple isolated spikes) malfunction: from  July 13, 2021 to March 2, 2022  
- Battery Voltage communication errors (negative values)- frequency: few isolated records - Affected Station:  AQ101, AQ102
- PM10 Isolated Spikes: frequency: few isolated records - Affected Station:  AQ101, AQ106, AQ107


```

- `Nearby_RegulatoryStations.zip`: 20,345,973 bytes
### Archive `Nearby_RegulatoryStations.zip`: 35 members

- `Nearby_RegulatoryStations/Mobile Laboratory`: 19 members
- `Nearby_RegulatoryStations/NA09`: 8 members
- `Nearby_RegulatoryStations/Portici`: 8 members

#### `Nearby_RegulatoryStations/Mobile Laboratory/Description.txt` (full text)

```
This folder contains 7 subfolders and 2 files. They contains recordings from the Mobile Laboratory for Air Quality sensing used during AirHeritage Project.

Mobile laboratory is a midsized vehicle operated and maintained by Campania Regional Environmental Protection Agency (ARPAC) as a regulatory grade station thus abiding to the relevant standards. It is located on demand for short to mid term monitoring campaings. It operates multiple chemical analyzers and a meteo station targeting CO, NO, NO2, NOx, O3, PM2.5, PM10, Benzene, SO2, Toluene, Xylene (MP,O), Wind Speed (VVento), Wind Direction (DVento), External Temperature, Relative Humidity (UMR), Solar Radation (SN,SG), Internal Temperature (TempINt), UVA, UVB, Albedo (SUP,INF), Pressure, Pluviometry.


Subfolders contains original validated (hourly averaged) recordings form the mobile laboratory (codenamed LM02) deployments during the AirHeritage Project and, specifically, during the 7 deployment campaigns (Campagna no. 1-7) in 3 sites:
Isola Ecologica 	: Lat°: 40.825580, Long°: 14.332982
Waterfront 		: Lat°: 40.821721, Long°: 14.324336
DaVinci Comes School 	: Lat°: 40.817081, Long°: 14.342662

Campaign deployment dates:

1st Campaign (@ Isola Ecologica): 2019 May, 31th -> 2019 Jul, 18 
2nd Campaign (@ Waterfront)	: 2019 Dec, 24th -> 2020 May, 11st
3rd Campaign (@ Isola Ecologica): 2020 Jun 3rd -> 2020 Oct, 22nd 
4th Campaign (@ Waterfront)	: 2020 Dec, 18th -> 2021 Mar, 25th
5th Campaign (@ Isola Ecologica): 2021 Jun, 3rd -> 2021 Jul, 27th ; 2021, Aug 20 -> 2021, Oct 18th (This campaign was split in 2 due to emergency redeployment of mobile laboratory due to an industrial fire)
6th Campaign (@ DaVinci Comes School)	: 2021 Dec, 16th -> 2022 Apr, 14th
7th Campaign (@ Isola Ecologica): 2023 Feb, 2nd -> 2023 Mar, 7th

Additional notes:
Starting from 2021, Jan 13th 2021 to 2022 Apr 13th (DateTime - UTC+1,CO, NO, NO2, NOx, O3, PM25, PM10) validated hourly and minute recordings were stored in  LM02_UTC1_Hourly_All csv file and LM02_UTC1+1_PM_fixed, respectively, for easy of use in calibration experiments.  


```

#### `Nearby_RegulatoryStations.zip!Nearby_RegulatoryStations/Mobile Laboratory/LM02_UTC+1_PM_fixed.csv` (18,468,917 bytes)

```
DateTime,CO,NO,NO2,NOx,O3,PM2.5,PM10
2021-01-13 00:00:00+01:00,1.1,0.6,31.2,32.2,22.4,14.6,18.7
2021-01-13 00:01:00+01:00,1.09,1.1,30.5,32.2,26.2,14.6,18.7
2021-01-13 00:02:00+01:00,1.1,4.4,34.6,41.3,22.8,14.6,18.7
2021-01-13 00:03:00+01:00,1.08,11.5,39.5,57.0,17.2,14.6,18.7
2021-01-13 00:04:00+01:00,1.08,9.3,37.2,51.3,13.9,14.6,18.7
```
- rows read: 312,224; columns (8): 
  DateTime, CO, NO, NO2, NOx, O3, PM2.5, PM10
- `DateTime`: 2021-01-12 23:00:00+00:00 to 2022-04-13 08:23:00+00:00, median step 0 days 00:01:00
- non-missing share of numeric columns: {"CO": 1.0, "NO": 1.0, "NO2": 1.0, "NOx": 1.0, "O3": 1.0, "PM2.5": 1.0, "PM10": 1.0}

#### `Nearby_RegulatoryStations.zip!Nearby_RegulatoryStations/Mobile Laboratory/LM02_UTC1_Hourly_All.csv` (18,365,775 bytes)

```
DateTime,CO,NO,NO2,NOx,O3,PM25,PM10
2021-01-13 00:00:00+01:00,1.1,0.6,31.2,32.2,22.4,14.6,18.7
2021-01-13 00:01:00+01:00,1.09,1.1,30.5,32.2,26.2,14.6,18.7
2021-01-13 00:02:00+01:00,1.1,4.4,34.6,41.3,22.8,14.6,18.7
2021-01-13 00:03:00+01:00,1.08,11.5,39.5,57,17.2,14.6,18.7
2021-01-13 00:04:00+01:00,1.08,9.3,37.2,51.3,13.9,14.6,18.7
```
- rows read: 312,224; columns (8): 
  DateTime, CO, NO, NO2, NOx, O3, PM25, PM10
- `DateTime`: 2021-01-12 23:00:00+00:00 to 2022-04-13 08:23:00+00:00, median step 0 days 00:01:00
- non-missing share of numeric columns: {"CO": 1.0, "NO": 1.0, "NO2": 1.0, "NOx": 1.0, "O3": 1.0, "PM25": 1.0, "PM10": 1.0}

#### `Nearby_RegulatoryStations/NA09/Description.txt` (full text)

```
This Folder contains 1 subfolder.

NA09 (Via Argine, @40.863811LAT, 14.341534LONG) Station data as prepared and validated by ARPAC - Campania Environmental Protection Agency as they can be downloaded by the relevant website(2018-2022)

ARPAC data has to be used for comparison with AirHeritage linked publications.

NA09 Station, is operated and mantained by ARPAC abiding to regulatory grade standards. 
Specifically, it  is labeled as Urban Foreground type station.
During the relevant years it recorded NO2, CO, PM10 Hourly Averages.

Data is currently stored in its original XLS format and are here provided for easy of use. Original and authoritative data can be downloaded from ARPAC website. 



 
```

#### `Nearby_RegulatoryStations/Portici/Description.txt` (full text)

```
This Folder contains 1 subfolder.

Portici Station (@40.815971LAT,14.350250LONG) data as prepared and validated by ARPAC - Campania Environmental Protection Agency as downloaded by the relevant website (2018-2022)

ARPAC data has to be used for comparison with AirHeritage linked publications.

Portici Station, is operated and mantained by ARPAC abiding to regulatory grade standards. 
Specifically, it  is labeled as Regional Background type station.
During the relevant years it recorded NO2, O3, PM10 Hourly Averages (media oraria).

Data is currently stored in its original XLS format and are here provided for easy of use. Original and authoritative data can be downloaded from ARPAC website.

Additional notes:
During 2021 a malfunction in NO2 intrumentation has been detected and then corrected. 




 
```

- `MobileNodes.zip`: 1,796,797,784 bytes
### Archive `MobileNodes.zip`: 35 members

- `MobileNodes/`: 1 members
- `MobileNodes/COLOCATION`: 31 members
- `MobileNodes/Description.txt`: 1 members
- `MobileNodes/OPERATION`: 2 members

#### `MobileNodes.zip!MobileNodes/COLOCATION/final324.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
02/03/2021 14:00:09,44.2,18.9,238.118,376.145,301.885,300.271,415.697,425.383,15,22,23,15,22,23,2604,810,132,12,2,2
02/03/2021 14:00:12,43.9,18.7,246.19,376.952,302.692,304.306,414.89,430.226,15,21,25,15,21,25,2451,750,121,16,6,4
02/03/2021 14:00:16,44,18.7,235.696,376.952,302.692,303.499,413.276,430.226,15,21,26,15,21,26,2541,772,102,22,8,4
02/03/2021 14:00:19,44.3,18.5,238.925,375.338,302.692,303.499,416.504,433.455,15,20,26,15,20,26,2541,774,95,20,8,4
02/03/2021 14:00:23,44.2,18.7,234.238,375.589,304.51,305.317,416.782,438.591,15,21,25,15,21,25,2541,769,113,18,6,2
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-02-03 14:00:09+00:00 to 2021-12-03 23:59:51+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final325.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
05/02/2021 12:00:10,41.5,21.3,863.586,1573.001,131.761,176.582,215.994,59.892,24,32,35,22,31,35,4014,1169,206,10,4,2
05/02/2021 12:00:14,41.4,21.5,860.262,1561.643,131.816,174.347,216.105,69.179,23,31,35,21,30,35,4098,1185,196,10,6,4
05/02/2021 12:00:17,41.3,21.2,856.631,1551.363,132.533,179.673,221.403,60.665,23,31,36,22,30,36,3915,1149,193,14,8,4
05/02/2021 12:00:21,41.5,21.2,850.209,1538.444,134.136,190.587,222.292,60.673,24,31,35,22,30,35,3969,1178,191,12,6,4
05/02/2021 12:00:24,41.4,21.2,845.569,1524.524,136.456,190.587,224.612,61.446,23,29,33,22,29,33,3780,1127,162,12,6,2
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-05-02 12:00:10+00:00 to 2021-12-02 23:59:49+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final326.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
05/02/2021 13:00:09,51.3,20.5,277.256,436.361,337.017,332.361,441.018,475.167,32,39,44,27,35,44,4818,1495,227,14,8,2
05/02/2021 13:00:12,51.3,20.8,280.981,438.428,339.927,330.619,439.979,468.677,32,39,40,26,35,40,4824,1523,211,10,2,0
05/02/2021 13:00:16,51.9,21,281.913,438.689,339.346,333.137,444.898,474.391,36,43,44,28,38,44,5307,1661,219,12,2,0
05/02/2021 13:00:20,51.8,20.6,280.205,443.082,340.702,333.722,441.53,474.881,40,52,56,30,42,51,6234,1938,258,18,6,2
05/02/2021 13:00:23,51.8,21.2,280.825,445.143,338.956,329.655,441.267,473.046,44,60,65,32,46,57,6822,2085,329,18,8,2
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-05-02 13:00:09+00:00 to 2021-12-02 23:59:50+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final327.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
05/02/2021 12:00:09,40.7,21.7,275.042,429.04,338.498,343.915,439.874,452.256,34,43,44,27,38,44,5835,1606,207,7,1,0
05/02/2021 12:00:12,40.6,21.7,272.871,430.07,340.242,344.114,437.039,454.076,34,43,45,27,38,45,5766,1597,205,11,2,1
05/02/2021 12:00:16,40.4,21.7,273.494,433.683,342.368,344.689,440.648,454.578,33,42,46,27,37,46,5697,1560,200,13,5,2
05/02/2021 12:00:19,40.4,21.8,274.419,430.07,340.242,346.437,437.814,459.496,33,43,48,27,38,47,5757,1582,226,16,5,3
05/02/2021 12:00:23,40.4,21.7,275.815,432.909,337.724,343.141,437.553,444.517,31,41,46,26,37,46,5463,1487,219,22,8,2
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-05-02 12:00:09+00:00 to 2021-12-02 23:59:52+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final328.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
22/06/2021 09:35:06,51.3,27.8,221.187,1188.098,287.547,294.195,389.867,385.042,5,6,6,5,6,6,930,282,20,0,0,0
22/06/2021 09:35:09,51.3,27.8,222.778,1174.991,288.715,296.44,390.849,385.467,5,6,6,5,6,6,948,288,14,0,0,0
22/06/2021 09:35:12,51.5,27.7,220.379,1164.034,287.616,295.027,391.51,387.618,5,6,7,5,6,7,942,294,18,2,2,0
22/06/2021 09:35:14,51.1,27.8,219.668,1150.567,287.599,294.892,390.762,387.202,5,6,7,5,6,7,936,290,18,2,2,0
22/06/2021 09:35:17,51.2,27.8,219.513,1137.074,286.538,293.86,391.872,388.006,5,5,6,5,5,6,888,276,20,2,2,0
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-06-22 09:35:06+00:00 to 2021-07-05 07:44:32+00:00, median step 0 days 00:00:03
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final329.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
05/02/2021 12:00:08,37.6,23.4,340.684,1714.19,327.499,323.622,432.199,437.628,29,39,42,25,35,42,4740,1474,196,18,4,2
05/02/2021 12:00:11,37.6,23.4,342.038,1663.474,326.538,321.888,431.168,439.693,31,40,46,26,36,45,4866,1515,212,16,8,6
05/02/2021 12:00:15,37.4,23.4,337.388,1619.297,328.863,326.538,431.943,428.842,30,39,45,26,35,45,4746,1465,206,16,8,8
05/02/2021 12:00:19,37.6,23.5,339.713,1585.195,329.638,331.188,430.393,441.243,30,40,46,26,36,45,4758,1459,208,24,8,4
05/02/2021 12:00:22,37.6,23.1,337.388,1551.094,327.313,323.438,435.043,435.818,28,38,46,24,34,45,4521,1386,212,28,12,6
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-05-02 12:00:08+00:00 to 2021-12-02 23:59:51+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final330.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
02/03/2021 14:00:09,42.9,18.5,264.785,366.313,301.335,302.148,407.737,436.165,19,24,25,19,24,25,3141,911,151,8,1,0
02/03/2021 14:00:13,42.9,18.8,263.797,366.069,299.511,301.134,409.899,436.685,19,24,26,19,24,26,3237,930,145,11,4,0
02/03/2021 14:00:16,42.9,18.9,261.536,364.689,299.711,301.335,408.549,436.977,21,24,26,20,24,26,3309,963,150,4,3,0
02/03/2021 14:00:20,42.8,19,261.362,366.069,300.322,304.381,409.088,443.99,20,25,26,20,25,26,3222,959,156,4,3,0
02/03/2021 14:00:23,43.4,19.1,263.973,366.313,300.523,302.148,410.986,442.662,20,25,27,20,25,27,3312,973,143,6,4,0
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-02-03 14:00:09+00:00 to 2021-12-03 23:59:50+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final331.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
05/02/2021 12:00:11,37.7,23.5,207.596,1000.017,284.334,292.412,392.575,405.499,26,33,34,23,31,34,4380,1334,206,8,2,2
05/02/2021 12:00:14,37.4,23.3,211.494,992.084,287.373,291.41,390.699,400.385,28,35,37,25,33,37,4251,1303,200,10,2,2
05/02/2021 12:00:18,37.2,23.2,212.16,982.549,285.568,294.442,392.051,406.572,27,35,36,23,32,36,4428,1359,202,10,2,2
05/02/2021 12:00:21,37.3,23,210.687,971.903,283.337,293.831,393.928,408.458,26,33,33,23,31,33,4218,1301,193,8,0,0
05/02/2021 12:00:25,37.3,23.7,212.443,966.09,285.95,291.604,390.96,398.23,26,34,36,23,31,36,4353,1333,200,17,4,0
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-05-02 12:00:11+00:00 to 2021-12-02 23:59:49+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final332.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
05/02/2021 12:00:09,40.2,22.3,299.715,413.358,332.407,312.948,433.596,454.612,29,41,44,25,36,44,4590,1429,241,21,6,2
05/02/2021 12:00:13,39.9,22.5,298.159,416.472,334.742,337.856,443.715,456.947,28,41,46,24,36,45,4563,1411,247,25,6,4
05/02/2021 12:00:17,39.9,22.2,297.214,401.446,331.439,336.107,435.672,459.786,28,41,46,24,36,45,4566,1394,265,19,6,4
05/02/2021 12:00:20,39.9,22.2,295.045,413.358,333.186,338.634,439.045,464.731,27,40,45,24,36,45,4443,1342,271,17,8,2
05/02/2021 12:00:24,39.9,22.4,294.88,416.226,336.884,338.44,442.673,459.786,28,39,43,24,35,43,4404,1350,252,15,6,0
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-05-02 12:00:09+00:00 to 2021-12-02 23:59:50+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final333.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
05/02/2021 12:00:08,40.8,22.2,296.033,490.181,338.746,334.086,452.905,449.799,31,41,45,26,36,45,5346,1514,251,18,2,2
05/02/2021 12:00:11,40.9,22,296.976,489.7,337.386,332.723,454.73,451.622,29,41,45,25,36,44,5277,1488,261,24,2,2
05/02/2021 12:00:15,40.6,21.8,297.921,489.219,336.802,333.692,453.448,450.337,30,41,45,26,36,45,5367,1510,238,22,2,2
05/02/2021 12:00:18,40.6,22.2,301.031,489.996,336.025,332.914,452.67,455.003,31,41,47,26,36,46,5469,1527,247,20,6,4
05/02/2021 12:00:22,40.8,22,299.916,494.064,337.969,334.086,451.352,449.799,30,38,44,26,35,44,5382,1477,215,16,6,4
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-05-02 12:00:08+00:00 to 2021-12-02 23:59:51+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final334.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
02/03/2021 14:00:10,41.9,18.9,241.715,419.351,296.06,313.094,409.618,435.574,13,17,20,13,17,20,1857,576,85,10,4,0
02/03/2021 14:00:13,42,19.2,243.337,421.785,301.738,311.472,411.24,433.951,13,17,19,13,17,19,1899,592,82,8,4,0
02/03/2021 14:00:17,41.7,19.1,239.282,416.107,298.494,308.227,410.429,433.14,15,18,19,15,18,19,2040,638,87,6,2,0
02/03/2021 14:00:21,42.2,19.2,241.715,417.729,296.871,320.394,411.24,443.685,16,18,18,16,18,18,2091,639,74,2,0,0
02/03/2021 14:00:24,42.4,18.9,239.282,412.862,295.249,316.338,409.618,437.196,17,20,20,17,20,20,2337,703,81,4,0,0
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-02-03 14:00:10+00:00 to 2021-12-03 23:59:52+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final335.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
02/03/2021 14:00:08,41.4,19.5,237.399,380.323,303.612,296.345,413.429,422.312,15,24,27,15,24,27,2634,750,149,15,2,1
02/03/2021 14:00:11,41.4,19.7,242.244,380.323,301.997,297.96,409.392,423.119,14,24,27,14,24,27,2514,725,145,17,3,1
02/03/2021 14:00:15,41.2,19.8,234.976,379.515,307.65,300.382,408.584,432.809,15,24,28,15,24,28,2589,756,147,18,2,0
02/03/2021 14:00:19,41.3,19.4,238.206,377.093,310.88,300.382,410.199,431.194,15,25,29,15,25,29,2574,756,157,21,3,1
02/03/2021 14:00:22,41.7,19.2,235.626,378.454,309.058,300.181,410.732,434.94,15,25,29,15,25,29,2661,772,165,22,3,1
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-02-03 14:00:08+00:00 to 2021-12-03 23:59:51+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final337.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
13/01/2021 15:00:07,41,14.9,248.166,358.911,315.26,304.751,417.113,435.705,7,10,10,7,10,10,1284,396,54,4,0,0
13/01/2021 15:00:11,41.1,15.2,252.208,358.911,312.835,303.943,418.73,442.172,8,10,10,8,10,10,1326,406,64,4,0,0
13/01/2021 15:00:14,41.1,15.2,248.974,358.103,313.643,303.943,417.113,436.514,8,10,10,8,10,10,1344,410,58,4,0,0
13/01/2021 15:00:18,41,15,250.759,359.151,313.044,304.146,419.01,440.041,8,10,10,8,10,10,1308,398,50,4,0,0
13/01/2021 15:00:21,40.6,15.1,251.568,358.343,314.662,302.528,418.201,435.997,8,10,10,8,10,10,1314,400,43,1,0,0
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-01-13 15:00:07+00:00 to 2021-07-24 21:50:20+00:00, median step 0 days 00:00:03
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final338.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
22/06/2021 09:35:07,52.1,27.8,197.875,1051.814,300.728,297.53,391.932,375.324,4,5,6,4,5,6,687,216,21,2,2,0
22/06/2021 09:35:09,52,27.4,200.891,1043.447,300.435,296.087,393.013,377.07,3,4,8,3,4,8,651,206,24,6,6,2
22/06/2021 09:35:12,52.1,27.4,197.348,1032.096,300.48,295.931,392.052,376.203,3,4,8,3,4,8,663,208,26,6,6,2
22/06/2021 09:35:15,52.1,27.2,199.074,1025.104,300.007,296.876,392.831,376.703,4,4,8,4,4,8,654,208,26,6,6,2
22/06/2021 09:35:17,51.9,27.8,197.618,1012.935,302.484,297.687,391.845,376.343,4,4,8,4,4,8,618,199,17,6,6,2
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-06-22 09:35:07+00:00 to 2021-07-17 18:23:26+00:00, median step 0 days 00:00:03
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final339.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
13/01/2021 15:00:09,41.3,15.1,247.804,350.316,305.114,297.849,416.504,421.347,6,8,8,6,8,8,1101,316,31,4,0,0
13/01/2021 15:00:12,41.3,15.1,250.225,351.93,301.078,298.656,416.504,420.54,6,8,8,6,8,8,1134,324,31,4,0,0
13/01/2021 15:00:16,41.3,15.2,250.225,349.508,301.078,294.62,416.504,419.733,6,8,8,6,8,8,1119,326,40,4,0,0
13/01/2021 15:00:19,41.3,15.1,255.876,350.316,304.306,297.042,420.54,420.54,6,9,9,6,9,9,1185,343,49,4,0,0
13/01/2021 15:00:23,41,15.1,258.47,349.742,304.51,301.279,420.821,417.59,7,8,8,7,8,8,1179,347,44,0,0,0
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-01-13 15:00:09+00:00 to 2021-07-24 21:11:41+00:00, median step 0 days 00:00:03
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final340.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,NO2_WE,NO2_AE,NO2_O3_WE,NO2_O3_AE,CO_WE,CO_AE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
05/02/2021 12:00:08,40.2,22.4,0,36.409,18.609,132.689,2872.241,711.183,32,41,41,27,36,41,5493,1572,212,11,0,0
05/02/2021 12:00:11,40.3,22.2,0,38.027,24.272,135.926,2803.469,711.183,30,39,40,26,35,40,5361,1505,210,10,1,1
05/02/2021 12:00:15,39.9,22.2,0,35.6,22.654,137.544,2741.17,700.665,29,39,40,25,35,40,5430,1481,224,12,1,1
05/02/2021 12:00:18,39.8,22.1,0,35.6,28.318,141.589,2686.962,700.665,28,39,40,24,35,40,5283,1459,226,14,2,1
05/02/2021 12:00:22,39.8,22.2,0,36.409,29.127,144.826,2638.417,697.429,29,39,40,25,35,40,5190,1459,220,13,2,1
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, NO2_WE, NO2_AE, NO2_O3_WE, NO2_O3_AE, CO_WE, CO_AE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-05-02 12:00:08+00:00 to 2021-12-02 23:59:49+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "NO2_WE": 1.0, "NO2_AE": 1.0, "NO2_O3_WE": 1.0, "NO2_O3_AE": 1.0, "CO_WE": 1.0, "CO_AE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final341.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
05/02/2021 12:00:10,39.8,22.7,290.943,439.009,348.309,333.58,439.784,462.266,26,37,38,23,34,38,4215,1299,200,14,2,2
05/02/2021 12:00:14,39.9,22.7,289.392,441.335,346.758,332.804,439.009,460.715,25,35,37,23,33,37,4017,1248,185,16,2,2
05/02/2021 12:00:17,39.8,22.1,291.88,445.475,349.284,332.994,440.045,467.971,26,35,38,23,33,38,4125,1284,180,18,4,2
05/02/2021 12:00:20,40.2,22.5,289.232,441.848,347.334,335.714,437.2,463.54,26,36,39,23,33,39,4191,1320,194,16,4,2
05/02/2021 12:00:24,39.7,22.1,292.331,444.947,347.334,331.84,438.749,461.215,27,34,40,24,32,40,4170,1318,182,16,10,2
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-01-03 00:00:08+00:00 to 2021-12-02 21:59:49+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final343.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
02/03/2021 14:00:08,46.1,18.1,56.602,162.527,296.754,309.691,398.637,422.895,18,24,28,18,24,28,3021,895,150,16,4,2
02/03/2021 14:00:12,46.1,17.6,59.067,156.163,293.715,311.516,403.757,429.65,18,23,27,18,23,27,3102,921,148,10,4,2
02/03/2021 14:00:16,46,17.7,56.602,152.016,297.562,311.309,401.871,424.512,18,24,26,18,24,26,2976,890,140,12,2,2
02/03/2021 14:00:19,46.6,17.9,52.594,147.262,294.524,312.325,401.33,433.695,18,23,24,18,23,24,2955,877,136,6,0,0
02/03/2021 14:00:23,46.3,17.4,58.258,141.598,297.761,316.371,406.185,430.459,17,21,21,17,21,21,2781,827,118,4,0,0
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-02-03 14:00:08+00:00 to 2022-10-02 06:03:02+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final344.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
13/01/2021 15:00:07,41.1,15,266.691,354.78,299.826,307.099,408.119,424.282,6,7,7,6,7,7,1023,304,32,2,0,0
13/01/2021 15:00:10,41,15.1,269.116,355.589,298.21,303.867,408.119,423.474,6,7,7,6,7,7,1017,304,28,2,0,0
13/01/2021 15:00:14,40.8,15.2,267.5,355.589,297.401,305.483,410.543,421.857,5,6,6,5,6,6,927,281,24,2,0,0
13/01/2021 15:00:18,40.7,14.9,269.116,357.205,299.018,304.675,409.735,423.474,5,6,7,5,6,7,876,269,22,4,2,0
13/01/2021 15:00:21,40.7,15.2,267.678,358.252,296.791,304.878,406.774,419.713,5,7,8,5,7,8,942,298,30,6,2,0
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-01-13 15:00:07+00:00 to 2021-07-24 18:32:03+00:00, median step 0 days 00:00:03
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final345.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
13/01/2021 15:00:09,40.5,14.9,258.109,373.452,300.859,296.826,401.682,421.041,6,7,11,6,7,11,1248,327,40,6,6,4
13/01/2021 15:00:13,40.5,14.8,265.368,378.291,299.245,297.632,401.682,423.46,6,7,10,6,7,10,1257,326,38,4,4,2
13/01/2021 15:00:16,40.3,14.8,257.303,375.065,296.826,293.599,400.069,418.621,6,7,9,6,7,9,1290,324,34,4,4,2
13/01/2021 15:00:19,40.3,14.9,262.142,375.872,297.632,297.632,400.876,419.427,6,7,8,6,7,8,1329,322,30,2,2,0
13/01/2021 15:00:23,40.1,14.8,257.303,376.678,299.245,295.212,400.876,420.234,6,6,8,6,6,8,1305,317,32,2,2,2
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-01-13 15:00:09+00:00 to 2021-08-26 23:29:55+00:00, median step 0 days 00:00:03
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final347.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
05/02/2021 12:00:11,41.3,21.7,298.909,1517.147,331.395,333.716,438.136,457.473,30,38,43,27,36,43,4800,1307,190,18,6,0
05/02/2021 12:00:15,41.1,21.7,298.135,1490.849,330.622,332.942,439.683,455.926,29,38,40,25,36,40,4653,1274,194,16,4,0
05/02/2021 12:00:18,41.2,21.7,302.607,1468.244,329.661,335.071,438.649,464.93,30,39,42,26,37,42,4650,1281,197,16,4,0
05/02/2021 12:00:22,41.2,21.4,295.042,1441.345,329.075,336.036,438.136,460.567,28,37,40,26,36,40,4497,1243,174,16,2,0
05/02/2021 12:00:25,41.2,21.8,296.589,1425.102,328.301,334.489,438.91,464.435,27,39,40,25,36,40,4437,1222,193,18,0,0
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-01-07 00:00:06+00:00 to 2021-09-02 16:14:13+00:00, median step 0 days 00:00:03
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final349.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
14/01/2021 00:00:09,61.1,8,257.948,372.771,307.273,306.464,414.01,442.312,75,113,130,49,75,87,10974,3328,664,50,24,6
14/01/2021 00:00:13,61.1,8,261.182,373.579,309.699,308.082,416.436,444.737,75,112,133,49,74,88,10869,3305,666,52,30,10
14/01/2021 00:00:16,61.3,8.5,256.159,374.945,307.875,307.067,414.54,442.015,77,111,122,50,73,86,10776,3270,608,38,16,6
14/01/2021 00:00:20,61.2,8,257.948,371.962,310.508,309.699,414.01,442.312,75,109,119,49,72,84,10488,3191,582,44,14,6
14/01/2021 00:00:24,61.1,8,257.948,373.579,309.699,308.082,414.01,443.12,73,106,119,48,70,84,10338,3110,579,48,18,4
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-01-14 00:00:09+00:00 to 2021-07-01 00:19:29+00:00, median step 0 days 00:00:03
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final350.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
02/03/2021 14:00:07,42.9,18.9,248.348,361.601,305.783,296.885,406.902,414.183,17,24,24,17,24,24,2739,804,142,6,0,0
02/03/2021 14:00:11,42.8,18.7,249.157,360.792,306.592,297.694,407.711,415.801,17,25,26,17,25,26,2757,799,131,8,2,2
02/03/2021 14:00:14,42.8,18.7,245.921,358.365,307.401,300.121,406.093,416.61,17,24,26,17,24,26,2703,801,129,6,2,2
02/03/2021 14:00:18,42.6,18.9,245.276,359.415,305.179,300.322,404.747,418.508,17,25,26,17,25,26,2817,836,123,6,2,2
02/03/2021 14:00:22,42.8,18.8,245.921,362.41,305.783,300.93,406.093,426.317,20,28,31,20,28,31,3258,971,125,8,4,2
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-02-03 14:00:07+00:00 to 2021-12-03 23:59:52+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final351.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
02/03/2021 14:00:08,41.9,19.4,247.296,398.107,310.54,307.296,402.161,426.485,15,17,17,15,17,17,2280,705,75,0,0,0
02/03/2021 14:00:12,41.7,19.4,248.107,394.864,310.54,308.918,402.161,432.161,14,19,19,14,19,19,2295,710,99,0,0,0
02/03/2021 14:00:16,41.7,19.3,248.107,397.296,311.35,310.54,401.35,431.35,15,23,23,15,23,23,2403,751,133,8,0,0
02/03/2021 14:00:19,41.8,19.2,244.864,393.242,311.35,312.161,400.539,438.647,15,26,28,15,26,28,2571,796,176,16,4,2
02/03/2021 14:00:23,42.3,18.9,246.486,393.242,308.107,311.35,402.161,437.026,15,25,28,15,25,28,2583,788,176,14,4,2
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-02-03 14:00:08+00:00 to 2021-12-03 23:59:52+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final353.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
13/01/2021 15:00:07,40.1,15.2,249.871,363.89,299.198,295.155,405.94,422.921,7,10,10,7,10,10,1215,378,48,2,0,0
13/01/2021 15:00:11,40.3,15.1,252.297,364.699,297.581,296.773,406.748,428.582,7,9,9,7,9,9,1194,369,35,2,0,0
13/01/2021 15:00:14,40.2,14.8,253.106,363.89,297.581,295.964,401.896,419.687,7,10,10,7,10,10,1200,371,40,4,0,0
13/01/2021 15:00:39,39.7,15.1,254.723,363.081,300.007,298.39,406.748,426.156,7,9,14,7,9,14,1275,375,29,14,4,4
13/01/2021 15:00:49,39.7,14.9,254.084,364.942,298.589,299.398,405.401,426.44,6,7,12,6,7,12,1119,334,29,14,4,0
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-01-13 15:00:07+00:00 to 2021-06-26 20:52:03+00:00, median step 0 days 00:00:03
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final355.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
13/01/2021 15:00:10,41.1,14.5,243.316,352.444,310.41,320.11,421.963,415.496,7,9,9,7,9,9,1164,355,48,4,0,0
13/01/2021 15:00:13,41.1,14.7,244.933,354.061,309.601,320.11,419.538,413.071,7,9,10,7,9,10,1197,364,38,6,2,2
13/01/2021 15:00:17,41.1,14.8,244.933,364.57,307.176,319.302,416.305,415.496,7,8,10,7,8,10,1134,349,38,4,2,2
13/01/2021 15:00:20,40.7,14.7,245.097,351.871,312.235,318.706,423.055,411.73,7,8,10,7,8,10,1188,361,44,2,2,2
13/01/2021 15:00:24,40.7,14.4,248.166,352.444,311.218,317.685,420.346,413.88,6,8,9,6,8,9,1113,351,44,6,2,2
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-01-13 15:00:10+00:00 to 2021-07-24 15:57:54+00:00, median step 0 days 00:00:03
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final356.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
13/01/2021 15:00:07,40.8,15.1,249.729,360.81,311.35,296.756,407.837,410.269,5,7,7,5,7,7,1200,354,40,0,0,0
13/01/2021 15:00:10,40.9,15.1,255.405,359.188,307.296,295.945,410.269,413.512,6,7,7,6,7,7,1221,365,42,0,0,0
13/01/2021 15:00:14,40.7,14.9,252.161,360.81,308.107,296.756,413.512,408.647,5,7,8,5,7,8,1167,344,42,2,2,2
13/01/2021 15:00:17,40.6,15.1,249.729,359.999,307.296,296.756,410.269,411.08,6,7,10,6,7,10,1257,368,46,4,4,2
13/01/2021 15:00:21,40.8,15.1,249.729,358.377,307.296,295.945,412.701,410.269,6,7,10,6,7,10,1305,384,44,4,4,2
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-01-13 15:00:07+00:00 to 2021-07-04 02:12:55+00:00, median step 0 days 00:00:03
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final361.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
13/01/2021 15:00:09,41.5,14.7,260.893,358.627,289.971,296.432,413.551,424.052,8,9,11,8,9,11,1491,409,43,3,1,1
13/01/2021 15:00:12,41.5,14.9,261.067,359.674,287.74,295.822,413.828,421.102,8,11,11,8,11,11,1533,413,43,4,1,1
13/01/2021 15:00:16,41.6,14.9,260.085,357.819,287.547,294.009,411.936,422.436,8,10,13,8,10,13,1515,405,51,5,3,2
13/01/2021 15:00:19,41.4,15,260.893,359.434,285.932,296.432,413.551,423.244,7,9,13,7,9,13,1407,383,47,6,3,2
13/01/2021 15:00:23,41.2,14.8,260.085,360.242,287.547,294.817,411.936,422.436,7,8,11,7,8,11,1323,362,35,4,2,1
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-01-13 15:00:09+00:00 to 2021-07-25 00:42:16+00:00, median step 0 days 00:00:03
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final362.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
22/06/2021 12:30:07,25.2,34.4,277.94,426.464,293.707,286.966,400.68,394.931,6,11,13,6,11,13,1134,352,82,12,4,0
22/06/2021 12:30:10,25.1,34.6,273.767,423.109,294.268,286.898,400.98,391.67,6,10,12,6,10,12,1041,322,73,12,4,0
22/06/2021 12:30:13,25.1,34.4,275.784,422.66,291.48,283.145,400.95,387.686,4,8,9,4,8,9,924,285,63,8,2,0
22/06/2021 12:30:15,24.8,34.5,276.31,420.89,291.325,285.845,400.92,398.015,5,8,10,5,8,10,912,278,58,8,2,0
22/06/2021 12:30:20,25.1,34.8,279.557,425.17,292.403,284.746,401.609,399.003,5,7,13,5,7,13,870,270,63,14,10,2
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-06-22 12:30:07+00:00 to 2021-07-05 19:19:11+00:00, median step 0 days 00:00:03
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes.zip!MobileNodes/COLOCATION/final363.csv` (60,000,000 bytes)

```
Timestamp,humidity,temperature,CO_AE,CO_WE,NO2_AE,NO2_WE,NO2_O3_AE,NO2_O3_WE,PM_SP_UG_1_0,PM_SP_UG_2_5,PM_SP_UG_10_0,PM_AE_UG_1_0,PM_AE_UG_2_5,PM_AE_UG_10_0,PM_NP_0_3,PM_NP_0_5,PM_NP_1_0,PM_NP_2_5,PM_NP_5_0,PM_NP_10_0
02/03/2021 14:00:10,46.1,18,276.794,372.825,306.652,293.741,406.718,426.892,19,25,28,19,25,28,2802,828,137,12,4,2
02/03/2021 14:00:13,46.1,18.1,261.636,373.88,309.279,297.166,409.411,427.984,18,25,28,18,25,28,2655,788,139,16,4,2
02/03/2021 14:00:17,46.2,18.1,259.213,370.65,310.894,297.974,411.026,432.829,18,25,27,18,25,27,2691,813,132,14,4,2
02/03/2021 14:00:20,46.3,18.3,258.234,367.983,309.88,301.003,406.718,435.769,19,25,28,19,25,28,2685,821,127,14,4,2
02/03/2021 14:00:24,46.6,18.3,255.006,388.157,312.301,300.196,404.297,434.962,19,23,28,19,23,28,2634,801,116,16,6,2
```
- rows read: 400,000; columns (21): 
  Timestamp, humidity, temperature, CO_AE, CO_WE, NO2_AE, NO2_WE, NO2_O3_AE, NO2_O3_WE, PM_SP_UG_1_0, PM_SP_UG_2_5, PM_SP_UG_10_0, PM_AE_UG_1_0, PM_AE_UG_2_5, PM_AE_UG_10_0, PM_NP_0_3, PM_NP_0_5, PM_NP_1_0, PM_NP_2_5, PM_NP_5_0, PM_NP_10_0
- `Timestamp`: 2021-02-03 14:00:10+00:00 to 2021-12-03 23:59:51+00:00, median step 0 days 00:00:04
- non-missing share of numeric columns: {"humidity": 1.0, "temperature": 1.0, "CO_AE": 1.0, "CO_WE": 1.0, "NO2_AE": 1.0, "NO2_WE": 1.0, "NO2_O3_AE": 1.0, "NO2_O3_WE": 1.0, "PM_SP_UG_1_0": 1.0, "PM_SP_UG_2_5": 1.0, "PM_SP_UG_10_0": 1.0, "PM_AE_UG_1_0": 1.0, "PM_AE_UG_2_5": 1.0, "PM_AE_UG_10_0": 1.0, "PM_NP_0_3": 1.0, "PM_NP_0_5": 1.0, "PM_NP_1_0": 1.0, "PM_NP_2_5": 1.0, "PM_NP_5_0": 1.0, "PM_NP_10_0": 1.0}

#### `MobileNodes/Description.txt` (full text)

```
Authors: 
ENEA - Italian Agency for New Technologies, Energy and Sustainable Economic Development
Sensors and Photovoltaics Application Laboratory
Portici Research Center

Funding Projects: UIA-AirHeritage (Scientific Coordination: Saverio De Vito, Ph.D. - ENEA ), H2020-VIDIS
----------------------------------------------------------------------------------------------------------------------------------------------
Location : City of Portici (Naples) - Italy
Number of total produced Mobile Monitoring Nodes: 30
Sensors type: Alphasense A4 (CO, NO2, O3) Plantower PMS 7003  (PM10, PM2.5)
Multisensor Station Type: ENEA MONICA(tm) IoT multisensor station - Current Vendor: Solerzia SRL (Italy) 
----------------------------------------------------------------------------------------------------------------------------------------------
Colocation File record:
Timestamp -> Europe/Rome time zone with DST time readings (convert to UTC+1 to match with reference data from regulatory grade analyzers)
Station: Station ID

XXX_WE with XXX in <NO2, NO2_O3, CO>: NO2/O3/CO Sensor Working Electrode potential in mV (wrt Reference Electrode)
XXX_AE with XXX in <NO2, NO2_O3, CO>: NO2/O3/CO Sensor Auxiliary Electrode potential in mV (wrt Reference Electrode)
PM_SP_UG_(XXX) : size (1.0, 2.5, 10) μm mass concentration in μg/m3 according to "Standard Particle" vendor calibration
PM_AE_UG_(XXX) :size (1.0, 2.5, 10) μm mass concentration in μg/m3 according to "Atmospheric Environment" vendor calibration
PM_NP_(XXX) : size (0.3, 0.5, 1, 2.5, 5, 10) μm number of particles counted
temperature : unit sampled Temperature readings in °C
humidity: unit sampled Relative humidity expressed in percentage units
----------------------------------------------------------------------------------------------------------------------------------------------

Nodes co-location periods with reference analyzers and Location:

3 Full Fleet Colocation Periods during which the nodes are co-located with a mobile regulatory grade analyzer truck (LM data can be found in LM02_UTC+1_PM_fixed file) by ARPAC (Campania Environmental Protection Agency).
Each Period is divided in 3 time slots (about 3 weeks each). In each time slot, typically 10 devices were colocated with reference station.
In each period, selected MONICA device are co-located during  one time slot (max, possibly exceeding the foreseen duration of deployment).

Colocation report:

1st: From 2021 Jan, 13th to 2021 Mar, 24th @ Portici Waterfront Entrance (Lat°: 40.821721, Long°: 14.324336, about 20m from a main road)
Deployment dates are regular and almost constant for all the devices in the batch.
Batch 1 : Jan, 13th 15:00 -> Feb, 5 12:00;
Batch 2 : Feb, 5th 12:00 -> Mar 2nd, 10:00;	
Batch 3 : Mar, 2nd 14:00 -> Mar 24th 10:00;

Colocated Devices Codes x Batch:
#	Batch1       Batch2        Batch3
1	 337             325             324
2	 339             326             330
3	 344             327             334
4	 345             329             335
5	 349             331             343
6	 353             332             350
7	 355             333             351
8	 356             340             352
9	 360             341             362
10	361             364             363


----------------------------------------------------------------------------------------------------------------------------------------------


2nd: From 2021 Jul, 4th  to 2021 Oct, 4th  @ Portici Isola Ecologica (Lat°: 40.825580, Long°: 14.332982, about 25m from a main road) - The colocation period is divided in three phases, it was actually suspended on Jul,27th (first short suspension) 
and Jul 30th (second long suspension) due to emergency operative redeployment of mobile regulatory grade truck by ARPAC and finally reactivated when the truck was redeployed @ Portici Isola Ecologica on Aug, 23rd.
Warning: These events caused the need for accelerating the deployment due to unpredictable redeployment of the mobile regulatory grade truck with more than 10 devices deployed in Batch2.

Batch 1: Jul, 4th 00:00 -> Jul 19th 23:59;	
Batch 2: Aug, 24th 11:00 -> Sep, 14th 8:40;	
Batch 3: Sep 14th 10:15 -> Oct, 4th 9:20;

#	Batch1       Batch2        Batch3
1   332             327             324
2   340             330             325
3   349             331             326
4   350             333             329
5   353             334             343
6   356             335              _
7   360             337              _
8   362             339              _
9   _                 341              _
10 _                 344              _
11 _                 345              _
12 _                 351              _
13 _                 355              _
14 _                 363              _


---------------------------------------------------------------------------------------------------------------------------------------------


3rd: From 2022, Jan 11st to 2022 Apr, 13nd @ Portici Scuola Da Vinci Comes - Viale Bernini (Lat°: 40.8170813, Long°: 14.3426628, less than 50m from a main road)

Batch 1:   Nov 01st, 2022 00:00 -> Feb, 02nd, 2022 23:59
Batch 2:   Feb 9th, 2022  00:00 -> March 3rd, 2022 23:59
Batch 3:   March 3rd, 2022 00:00  -> Apr, 13th, 2022 23:59
Warning: 3rd period deployment dates were not totally regular. In the following, the exact date of deployment is reported along with approximative batch imputation.

Batch 1                                Batch2                                Batch3
1 324     11/01 - 09/02      327     09/02 - 03/03       325    22/02 - 13/04
2 326     11/01 - 09/02      328     09/02 - 03/03       356    22/02 - 13/04
3 329     09/01 - 24/03      349     09/02 - 03/03       353    22/02 - 13/04
4 334     11/01 - 09/02      355     11/02 - 23/03       350    22/02 - 13/04
5 339     11/01 - 23/02      347     09/02 - 03/03       335    03/03 - 13/04
6 338     11/01 - 09/02      345     09/02 - 03/03       330    03/03 - 13/04
7 344     11/01 - 24/03      331     09/02 - 03/03       332    03/03 - 13/04
8 361     11/01 - 20/03      333     09/02 - 03/03       341    23/02 - 25/03       
9   -      -      -          337     09/02 - 26/02       351    22/02 - 24/03                                         
10  -      -      -          343     09/02 - 03/03        -      -       -                                                         
---------------------------------------------------------------------------------------------------------------------------------------------
Notes on Operation Time (OPERATION Folder):

(Calibrated) Nodes were operated by citizens during so called "OPERATION" periods, between 2 colocation period. During these periods, citizens were free to choose their own route within the city of portici.During commuting or just walking or cycling across the cities NO2, O3, CO and PM were monitored and recorded. A single file (Air-Heritage.monica_raw_all) contains the actual recording from all the operated stations in all operation periods.
Record description:
_id : Single Measurement ID  
Device : MONICA Device ID
user : user id (anonymized)
session_from : Message sender device type
StartSession,EndSession: Start/End Time of measurement session
Ver_FMW: Firmware Version
long,lat: longitue and latitude of the measurement
t: measurement timestamp
XXX_WE with XXX in <NO2, NO2_O3, CO>: NO2/O3/CO Sensor Working Electrode potential in mV (wrt Reference Electrode)
XXX_AE with XXX in <NO2, NO2_O3, CO>: NO2/O3/CO Sensor Auxiliary Electrode potential in mV (wrt Reference Electrode)
PM_SP_UG_(XXX) : size (1.0, 2.5, 10) μm mass concentration in μg/m3 according to "Standard Particle" vendor calibration
PM_AE_UG_(XXX) :size (1.0, 2.5, 10) μm mass concentration in μg/m3 according to "Atmospheric Environment" vendor calibration
PM_NP_(XXX) : size (0.3, 0.5, 1, 2.5, 5, 10) μm number of particles counted
temp : unit sampled Temperature readings in °C
hum: unit sampled Relative humidity expressed in percentage units

```
