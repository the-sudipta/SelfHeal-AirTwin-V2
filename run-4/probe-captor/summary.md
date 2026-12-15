# Zenodo record 17751285: Data set: Long-term deployment of low-cost sensor IoT CAPTOR nodes measuring O3 and NO2 in Barcelona (2022-2024)

- DOI: 10.5281/zenodo.17751285; licence: {'id': 'cc-by-4.0'}
- published: 2025-11-28

## Description

<p>This data set corresponds to a low-cost Internet of Things (IoT) sensor deployment with three sensors at three locations in the city of Barcelona, measuring ozone (O₃), nitrogen dioxide (NO₂), temperature (T) and relative humidity (RH) during the period July 2022 to February 2024. This long-term deployment can therefore be used to evaluate sensor data processing techniques, as well as for exposure studies. The IoT nodes included two Alphasense electrochemical sensors measuring O₃ and NO₂, as well as a DHT sensor measuring temperature and relative humidity, collecting hourly measures. This deployment was funded by MCIN/AEI by a DIDEROT project (PID2022-138155OB-I00 funded by MCIN/AEI/ 10.13039/501100011033) and AGAUR project (2021SGR-01059).</p>
<p>The three sensors were collocated with reference stations at "Gala Placidia", "Palau Reial", and "Avenida Roma" (more details on the sites are available in the Readme.txt file). Ground-truth values can be found at Generalitat de Catalunya webpage: https://mediambient.gencat.cat/ca/05_ambits_dactuacio/atmosfera/qualitat_de_laire/vols-saber-que-respires/descarrega-de-dades/.</p>
<p>We have also included a calibrated version of the data ('_calibrated_NN.csv'), for which a feed-forward neural network (FFNN) was employed to calibrate the O₃ and NO₂ sensors. Two extra columns representing the estimated O₃ and NO₂ values have been added. Regarding the sensor calibration methodology, we used the first month of deployment to calibrate the sensors, and we used the same model for the remainder of the deployment (&gt;1.5 years). We cannot guarantee accurate estimations over such a long period. For more details on general sensor calibration, please refer to the following reference: "A data-driven framework for air quality sensor networks, Ferrer-Cid et al. 2024", "A comparative study of calibration methods for low-cost ozone sensors in IoT platforms, Ferrer-Cid et al. 2019", "Sampling trade-offs in duty-cycled systems for air quality low-cost sensors, Ferrer-Cid et al. 2022".</p>

## Files

- `Dataset_CAPTOR_2022_2024.zip`: 1,793,492 bytes
### Archive `Dataset_CAPTOR_2022_2024.zip`: 7 members

- `P2103007.63_calibrated_NN.csv`: 1 members
- `P2103007.63_raw.csv`: 1 members
- `P2103016.63_calibrated_NN.csv`: 1 members
- `P2103016.63_raw.csv`: 1 members
- `P2103019.63_calibrated_NN.csv`: 1 members
- `P2103019.63_raw.csv`: 1 members
- `Readme.txt`: 1 members

#### `Dataset_CAPTOR_2022_2024.zip!P2103007.63_calibrated_NN.csv` (1,307,285 bytes)

```
timestamp,A0,A1,A2,A3,temperature,humidity,captorid,location,O3_predicted,NO2_predicted
2022-07-01 00:00:00,441.67,450.17,438.92,444.92,25.24,55.61,P2103007.63,Gala_Placidia,71.63517,18.254656
2022-07-01 01:00:00,443.58,450.25,438.42,444.83,24.73,55.12,P2103007.63,Gala_Placidia,65.16637,18.01374
2022-07-01 02:00:00,444.33,451.08,437.75,446.0,23.99,55.9,P2103007.63,Gala_Placidia,59.84176,17.670128
2022-07-01 03:00:00,441.75,450.92,434.08,445.75,23.88,54.85,P2103007.63,Gala_Placidia,59.98234,17.108349
2022-07-01 04:00:00,441.42,450.0,432.83,444.17,23.82,54.32,P2103007.63,Gala_Placidia,56.829872,17.163195
```
- rows read: 12,390; columns (11): 
  timestamp, A0, A1, A2, A3, temperature, humidity, captorid, location, O3_predicted, NO2_predicted
- `timestamp`: 2022-07-01 00:00:00+00:00 to 2024-02-01 11:00:00+00:00, median step 0 days 01:00:00
- non-missing share of numeric columns: {"A0": 1.0, "A1": 1.0, "A2": 1.0, "A3": 1.0, "temperature": 1.0, "humidity": 1.0, "O3_predicted": 1.0, "NO2_predicted": 1.0}

#### `Dataset_CAPTOR_2022_2024.zip!P2103007.63_raw.csv` (1,066,453 bytes)

```
timestamp,A0,A1,A2,A3,temperature,humidity,captorid,location
2022-07-01 00:00:00,441.67,450.17,438.92,444.92,25.24,55.61,P2103007.63,Gala_Placidia
2022-07-01 01:00:00,443.58,450.25,438.42,444.83,24.73,55.12,P2103007.63,Gala_Placidia
2022-07-01 02:00:00,444.33,451.08,437.75,446.0,23.99,55.9,P2103007.63,Gala_Placidia
2022-07-01 03:00:00,441.75,450.92,434.08,445.75,23.88,54.85,P2103007.63,Gala_Placidia
2022-07-01 04:00:00,441.42,450.0,432.83,444.17,23.82,54.32,P2103007.63,Gala_Placidia
```
- rows read: 12,390; columns (9): 
  timestamp, A0, A1, A2, A3, temperature, humidity, captorid, location
- `timestamp`: 2022-07-01 00:00:00+00:00 to 2024-02-01 11:00:00+00:00, median step 0 days 01:00:00
- non-missing share of numeric columns: {"A0": 1.0, "A1": 1.0, "A2": 1.0, "A3": 1.0, "temperature": 1.0, "humidity": 1.0}

#### `Dataset_CAPTOR_2022_2024.zip!P2103016.63_calibrated_NN.csv` (1,429,228 bytes)

```
timestamp,A2,A3,A0,A1,temperature,humidity,captorid,location,O3_predicted,NO2_predicted
2022-07-01 00:00:00,413.5,427.58,442.08,407.67,23.79,58.5,P2103016.63,Palau_Reial,67.78489,8.861748
2022-07-01 01:00:00,412.42,427.75,440.58,405.5,23.45,57.52,P2103016.63,Palau_Reial,74.646194,9.607471
2022-07-01 02:00:00,415.25,427.25,441.0,407.75,23.02,58.66,P2103016.63,Palau_Reial,58.863174,9.559532
2022-07-01 03:00:00,414.25,427.17,440.33,407.83,22.9,59.0,P2103016.63,Palau_Reial,59.169098,9.356833
2022-07-01 04:00:00,410.83,427.25,436.92,406.92,23.37,58.28,P2103016.63,Palau_Reial,66.33827,8.990337
```
- rows read: 13,820; columns (11): 
  timestamp, A2, A3, A0, A1, temperature, humidity, captorid, location, O3_predicted, NO2_predicted
- `timestamp`: 2022-07-01 00:00:00+00:00 to 2024-04-10 23:00:00+00:00, median step 0 days 01:00:00
- non-missing share of numeric columns: {"A2": 1.0, "A3": 1.0, "A0": 1.0, "A1": 1.0, "temperature": 1.0, "humidity": 1.0, "O3_predicted": 1.0, "NO2_predicted": 1.0}

#### `Dataset_CAPTOR_2022_2024.zip!P2103016.63_raw.csv` (1,161,601 bytes)

```
timestamp,A2,A3,A0,A1,temperature,humidity,captorid,location
2022-07-01 00:00:00,413.5,427.58,442.08,407.67,23.79,58.5,P2103016.63,Palau_Reial
2022-07-01 01:00:00,412.42,427.75,440.58,405.5,23.45,57.52,P2103016.63,Palau_Reial
2022-07-01 02:00:00,415.25,427.25,441.0,407.75,23.02,58.66,P2103016.63,Palau_Reial
2022-07-01 03:00:00,414.25,427.17,440.33,407.83,22.9,59.0,P2103016.63,Palau_Reial
2022-07-01 04:00:00,410.83,427.25,436.92,406.92,23.37,58.28,P2103016.63,Palau_Reial
```
- rows read: 13,820; columns (9): 
  timestamp, A2, A3, A0, A1, temperature, humidity, captorid, location
- `timestamp`: 2022-07-01 00:00:00+00:00 to 2024-04-10 23:00:00+00:00, median step 0 days 01:00:00
- non-missing share of numeric columns: {"A2": 1.0, "A3": 1.0, "A0": 1.0, "A1": 1.0, "temperature": 1.0, "humidity": 1.0}

#### `Dataset_CAPTOR_2022_2024.zip!P2103019.63_calibrated_NN.csv` (1,440,382 bytes)

```
timestamp,A0,A1,A2,A3,temperature,humidity,captorid,location,O3_predicted,NO2_predicted
2022-06-21 00:00:00,453.67,423.5,488.0,456.67,26.18,56.64,P2103019.63,Eixample_AvRoma,55.915188,47.59259
2022-06-21 01:00:00,439.67,423.92,475.17,456.58,25.73,57.28,P2103019.63,Eixample_AvRoma,60.748474,11.44305
2022-06-21 02:00:00,438.42,424.5,472.25,456.25,25.47,57.27,P2103019.63,Eixample_AvRoma,57.39833,12.013788
2022-06-21 03:00:00,436.08,424.17,467.5,455.42,25.35,56.66,P2103019.63,Eixample_AvRoma,56.394707,12.884335
2022-06-21 04:00:00,437.25,423.5,466.92,454.75,25.05,56.46,P2103019.63,Eixample_AvRoma,52.83465,15.086693
```
- rows read: 13,410; columns (11): 
  timestamp, A0, A1, A2, A3, temperature, humidity, captorid, location, O3_predicted, NO2_predicted
- `timestamp`: 2022-06-21 00:00:00+00:00 to 2024-04-10 15:00:00+00:00, median step 0 days 01:00:00
- non-missing share of numeric columns: {"A0": 1.0, "A1": 1.0, "A2": 1.0, "A3": 1.0, "temperature": 1.0, "humidity": 1.0, "O3_predicted": 1.0, "NO2_predicted": 1.0}

#### `Dataset_CAPTOR_2022_2024.zip!P2103019.63_raw.csv` (1,181,008 bytes)

```
timestamp,A0,A1,A2,A3,temperature,humidity,captorid,location
2022-06-21 00:00:00,453.67,423.5,488.0,456.67,26.18,56.64,P2103019.63,Eixample_AvRoma
2022-06-21 01:00:00,439.67,423.92,475.17,456.58,25.73,57.28,P2103019.63,Eixample_AvRoma
2022-06-21 02:00:00,438.42,424.5,472.25,456.25,25.47,57.27,P2103019.63,Eixample_AvRoma
2022-06-21 03:00:00,436.08,424.17,467.5,455.42,25.35,56.66,P2103019.63,Eixample_AvRoma
2022-06-21 04:00:00,437.25,423.5,466.92,454.75,25.05,56.46,P2103019.63,Eixample_AvRoma
```
- rows read: 13,410; columns (9): 
  timestamp, A0, A1, A2, A3, temperature, humidity, captorid, location
- `timestamp`: 2022-06-21 00:00:00+00:00 to 2024-04-10 15:00:00+00:00, median step 0 days 01:00:00
- non-missing share of numeric columns: {"A0": 1.0, "A1": 1.0, "A2": 1.0, "A3": 1.0, "temperature": 1.0, "humidity": 1.0}

#### `Dataset_CAPTOR_2022_2024.zip!Readme.txt` (4,073 bytes)

```
################################################################################################################################################
##    Data set: Long-term deployment of low-cost sensor IoT CAPTOR nodes measuring O3 and NO2 in Barcelona (2022-2024) ############
################################################################################################################################################

######
# AUTHORS: Pau Ferrer-Cid, Camilo E. Rojas-Sanchez, Jose M. Barcelo-Ordinas, Jorge Garcia-Vidal
```
- rows read: 38; columns (145): 
  Unnamed: 0, Unnamed: 1, Unnamed: 2, Unnamed: 3, Unnamed: 4, Unnamed: 5, Unnamed: 6, Unnamed: 7, Unnamed: 8, Unnamed: 9, Unnamed: 10, Unnamed: 11, Unnamed: 12, Unnamed: 13, Unnamed: 14, Unnamed: 15, Unnamed: 16, Unnamed: 17, Unnamed: 18, Unnamed: 19, Unnamed: 20, Unnamed: 21, Unnamed: 22, Unnamed: 23, Unnamed: 24, Unnamed: 25, Unnamed: 26, Unnamed: 27, Unnamed: 28, Unnamed: 29, Unnamed: 30, Unnamed: 31, Unnamed: 32, Unnamed: 33, Unnamed: 34, Unnamed: 35, Unnamed: 36, Unnamed: 37, Unnamed: 38, Unnamed: 39, Unnamed: 40, Unnamed: 41, Unnamed: 42, Unnamed: 43, Unnamed: 44, Unnamed: 45, Unnamed: 46, Unnamed: 47, Unnamed: 48, Unnamed: 49, Unnamed: 50, Unnamed: 51, Unnamed: 52, Unnamed: 53, Unnamed: 54, Unnamed: 55, Unnamed: 56, Unnamed: 57, Unnamed: 58, Unnamed: 59, Unnamed: 60, Unnamed: 61, Unnamed: 62, Unnamed: 63, Unnamed: 64, Unnamed: 65, Unnamed: 66, Unnamed: 67, Unnamed: 68, Unnamed: 69, Unnamed: 70, Unnamed: 71, Unnamed: 72, Unnamed: 73, Unnamed: 74, Unnamed: 75, Unnamed: 76, Unnamed: 77, Unnamed: 78, Unnamed: 79, Unnamed: 80, Unnamed: 81, Unnamed: 82, Unnamed: 83, Unnamed: 84, Unnamed: 85, Unnamed: 86, Unnamed: 87, Unnamed: 88, Unnamed: 89, Unnamed: 90, Unnamed: 91, Unnamed: 92, Unnamed: 93, Unnamed: 94, Unnamed: 95, Unnamed: 96, Unnamed: 97, Unnamed: 98, Unnamed: 99, Unnamed: 100, Unnamed: 101, Unnamed: 102, Unnamed: 103, Unnamed: 104, Unnamed: 105, Unnamed: 106, Unnamed: 107, Unnamed: 108, Unnamed: 109, Unnamed: 110, Unnamed: 111, Unnamed: 112, Unnamed: 113, Unnamed: 114, Unnamed: 115, Unnamed: 116, Unnamed: 117, Unnamed: 118, Unnamed: 119, Unnamed: 120, Unnamed: 121, Unnamed: 122, Unnamed: 123, Unnamed: 124, Unnamed: 125, Unnamed: 126, Unnamed: 127, Unnamed: 128, Unnamed: 129, Unnamed: 130, Unnamed: 131, Unnamed: 132, Unnamed: 133, Unnamed: 134, Unnamed: 135, Unnamed: 136, Unnamed: 137, Unnamed: 138, Unnamed: 139, Unnamed: 140, Unnamed: 141, Unnamed: 142, Unnamed: 143, Unnamed: 144
- non-missing share of numeric columns: {"Unnamed: 3": 0.0, "Unnamed: 4": 0.0, "Unnamed: 5": 0.0, "Unnamed: 7": 0.0, "Unnamed: 8": 0.0, "Unnamed: 9": 0.0, "Unnamed: 10": 0.0, "Unnamed: 11": 0.0, "Unnamed: 12": 0.0, "Unnamed: 13": 0.0, "Unnamed: 14": 0.0, "Unnamed: 15": 0.0, "Unnamed: 16": 0.0, "Unnamed: 17": 0.0, "Unnamed: 18": 0.0, "Unnamed: 19": 0.0, "Unnamed: 20": 0.0, "Unnamed: 21": 0.0, "Unnamed: 22": 0.0, "Unnamed: 23": 0.0, "Unnamed: 24": 0.0, "Unnamed: 25": 0.0, "Unnamed: 26": 0.0, "Unnamed: 27": 0.0, "Unnamed: 28": 0.0, "Unnamed: 29": 0.0, "Unnamed: 30": 0.0, "Unnamed: 31": 0.0, "Unnamed: 32": 0.0, "Unnamed: 33": 0.0, "Unnamed: 34": 0.0, "Unnamed: 35": 0.0, "Unnamed: 36": 0.0, "Unnamed: 37": 0.0, "Unnamed: 38": 0.0, "Unnamed: 39": 0.0, "Unnamed: 40": 0.0, "Unnamed: 41": 0.0, "Unnamed: 42": 0.0, "Unnamed: 43": 0.0, "Unnamed: 44": 0.0, "Unnamed: 45": 0.0, "Unnamed: 46": 0.0, "Unnamed: 47": 0.0, "Unnamed: 48": 0.0, "Unnamed: 49": 0.0, "Unnamed: 50": 0.0, "Unnamed: 51": 0.0, "Unnamed: 52": 0.0, "Unnamed: 53": 0.0, "Unnamed: 54": 0.0, "Unnamed: 55": 0.0, "Unnamed: 56": 0.0, "Unnamed: 57": 0.0, "Unnamed: 58": 0.0, "Unnamed: 59": 0.0, "Unnamed: 60": 0.0, "Unnamed: 61": 0.0, "Unnamed: 62": 0.0, "Unnamed: 63": 0.0, "Unnamed: 64": 0.0, "Unnamed: 65": 0.0, "Unnamed: 66": 0.0, "Unnamed: 67": 0.0, "Unnamed: 68": 0.0, "Unnamed: 69": 0.0, "Unnamed: 70": 0.0, "Unnamed: 71": 0.0, "Unnamed: 72": 0.0, "Unnamed: 73": 0.0, "Unnamed: 74": 0.0, "Unnamed: 75": 0.0, "Unnamed: 76": 0.0, "Unnamed: 77": 0.0, "Unnamed: 78": 0.0, "Unnamed: 79": 0.0, "Unnamed: 80": 0.0, "Unnamed: 81": 0.0, "Unnamed: 82": 0.0, "Unnamed: 83": 0.0, "Unnamed: 84": 0.0, "Unnamed: 85": 0.0, "Unnamed: 86": 0.0, "Unnamed: 87": 0.0, "Unnamed: 88": 0.0, "Unnamed: 89": 0.0, "Unnamed: 90": 0.0, "Unnamed: 91": 0.0, "Unnamed: 92": 0.0, "Unnamed: 93": 0.0, "Unnamed: 94": 0.0, "Unnamed: 95": 0.0, "Unnamed: 96": 0.0, "Unnamed: 97": 0.0, "Unnamed: 98": 0.0, "Unnamed: 99": 0.0, "Unnamed: 100": 0.0, "Unnamed: 101": 0.0, "Unnamed: 102": 0.0, "Unnamed: 103": 0.0, "Unnamed: 104": 0.0, "Unnamed: 105": 0.0, "Unnamed: 106": 0.0, "Unnamed: 107": 0.0, "Unnamed: 108": 0.0, "Unnamed: 109": 0.0, "Unnamed: 110": 0.0, "Unnamed: 111": 0.0, "Unnamed: 112": 0.0, "Unnamed: 113": 0.0, "Unnamed: 114": 0.0, "Unnamed: 115": 0.0, "Unnamed: 116": 0.0, "Unnamed: 117": 0.0, "Unnamed: 118": 0.0, "Unnamed: 119": 0.0, "Unnamed: 120": 0.0, "Unnamed: 121": 0.0, "Unnamed: 122": 0.0, "Unnamed: 123": 0.0, "Unnamed: 124": 0.0, "Unnamed: 125": 0.0, "Unnamed: 126": 0.0, "Unnamed: 127": 0.
