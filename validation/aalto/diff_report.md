# Aalto_Woods: FireTwins-generated vs firemodels/fds Validation input files

## Roomcorner_M12.fds  -  0 real, 31 benign

    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF WOODENWALLS                           GEOMETRY=CARTESIAN
    benign  ours only         VENT BURNER XB 0,0.2,0,0.2,0,0             ID=BURNER_0
    benign  ours only         VENT WOODENWALLS MB XMIN                   ID=WOODENWALLS_1
    benign  ours only         VENT WOODENWALLS XB 0,3.6,0,0,0,2.4        ID=WOODENWALLS_2
    benign  ours only         VENT WOODENWALLS XB 0,3.6,2.4,2.4,0,2.4    ID=WOODENWALLS_3
    benign  ours only         VENT WOODENWALLS XB 0,3.6,0,2.4,2.4,2.4    ID=WOODENWALLS_4
    benign  ours only         VENT CONCRETEWALLS XB 0,3.6,0,2.4,0,0      ID=CONCRETEWALLS_5
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_6
    benign  ours only         VENT OPEN XB 3.8,5.3,0,0,0,2.4             ID=OPEN_7
    benign  ours only         VENT OPEN XB 3.8,5.3,2.4,2.4,0,2.4         ID=OPEN_8
    benign  ours only         VENT OPEN XB 3.8,5.3,0,2.4,2.4,2.4         ID=OPEN_9
    benign  ours only         OBST WOODENWALLS XB 3.6,3.8,0,2.4,0,2.4    COLOR=GRAY
    benign  ours only         OBST WOODENWALLS XB 3.6,3.8,0,2.4,0,2.4    ID=FRONT_WALL
    benign  ours only         HOLE  XB 3.59,3.81,0.8,1.6,0,2             ID=DOOR
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         SURF CONCRETEWALLS                         BACKING=VOID
    benign  ours only         SURF CONCRETEWALLS                         GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRR                                   INITIAL_STATE=False
    benign  ours only         DEVC HRR                                   TRIP_DIRECTION=1
    benign  differs           RAMP WOOD_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Roomcorner_modified.fds  -  0 real, 44 benign

    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF WOODENWALLS                           GEOMETRY=CARTESIAN
    benign  ours only         VENT BURNER XB 0,0.2,0,0.2,0,0             ID=BURNER_0
    benign  ours only         VENT WOODENWALLS MB XMIN                   ID=WOODENWALLS_1
    benign  ours only         VENT WOODENWALLS XB 0,2.4,0,0,0,2.4        ID=WOODENWALLS_2
    benign  ours only         VENT CONCRETEWALLS XB 2.4,3.6,0,0,0,2.4    ID=CONCRETEWALLS_3
    benign  ours only         VENT CONCRETEWALLS XB 0,3.6,2.4,2.4,0,2.4  ID=CONCRETEWALLS_4
    benign  ours only         VENT WOODENWALLS XB 0,0.2,2.1,2.3,2.4,2.4  ID=WOODENWALLS_5
    benign  ours only         VENT WOODENWALLS XB 0,0.4,1.9,2.1,2.4,2.4  ID=WOODENWALLS_6
    benign  ours only         VENT WOODENWALLS XB 0,0.6,1.7,1.9,2.4,2.4  ID=WOODENWALLS_7
    benign  ours only         VENT WOODENWALLS XB 0,0.8,1.5,1.7,2.4,2.4  ID=WOODENWALLS_8
    benign  ours only         VENT WOODENWALLS XB 0,1,1.3,1.5,2.4,2.4    ID=WOODENWALLS_9
    benign  ours only         VENT WOODENWALLS XB 0,1.2,0,1.3,2.4,2.4    ID=WOODENWALLS_10
    benign  ours only         VENT WOODENWALLS XB 1.2,1.4,0.9,1.1,2.4,2.4 ID=WOODENWALLS_11
    benign  ours only         VENT WOODENWALLS XB 1.2,1.6,0.7,0.9,2.4,2.4 ID=WOODENWALLS_12
    benign  ours only         VENT WOODENWALLS XB 1.2,1.8,0.5,0.7,2.4,2.4 ID=WOODENWALLS_13
    benign  ours only         VENT WOODENWALLS XB 1.2,2,0.3,0.5,2.4,2.4  ID=WOODENWALLS_14
    benign  ours only         VENT WOODENWALLS XB 1.2,2.2,0.1,0.3,2.4,2.4 ID=WOODENWALLS_15
    benign  ours only         VENT WOODENWALLS XB 1.2,2.4,0,0.1,2.4,2.4  ID=WOODENWALLS_16
    benign  ours only         VENT CONCRETEWALLS XB 0,3.6,0,2.4,2.4,2.4  ID=CONCRETEWALLS_17
    benign  ours only         VENT CONCRETEWALLS XB 0,3.6,0,2.4,0,0      ID=CONCRETEWALLS_18
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_19
    benign  ours only         VENT OPEN XB 3.8,5.3,0,0,0,2.4             ID=OPEN_20
    benign  ours only         VENT OPEN XB 3.8,5.3,2.4,2.4,0,2.4         ID=OPEN_21
    benign  ours only         VENT OPEN XB 3.8,5.3,0,2.4,2.4,2.4         ID=OPEN_22
    benign  ours only         OBST CONCRETEWALLS XB 3.6,3.8,0,2.4,0,2.4  COLOR=GRAY
    benign  ours only         OBST CONCRETEWALLS XB 3.6,3.8,0,2.4,0,2.4  ID=FRONT_WALL
    benign  ours only         HOLE  XB 3.59,3.81,0.8,1.6,0,2             ID=DOOR
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         SURF CONCRETEWALLS                         BACKING=VOID
    benign  ours only         SURF CONCRETEWALLS                         GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRR                                   INITIAL_STATE=False
    benign  ours only         DEVC HRR                                   TRIP_DIRECTION=1
    benign  differs           RAMP WOOD_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## pine_N2_35.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.03 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       

## pine_N2_50.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.03 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       

## pine_flaming_25.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.03 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       

## pine_flaming_35.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.03 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       

## pine_flaming_50.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.03 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       

## pine_smolder_20.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.03 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       

## pine_smolder_30.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.03 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       

## spruce_N2_35.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.25 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       

## spruce_N2_50.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.25 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       

## spruce_flaming_25.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.25 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       

## spruce_flaming_35.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.25 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       

## spruce_flaming_50.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.25 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       

## spruce_smolder_25.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.25 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       

## spruce_smolder_35.fds  -  0 real, 28 benign

    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF SAMPLE                                COLOR=GRAY
    benign  ours only         SURF SAMPLE                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=False
    benign  ours only         DEVC HRRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC HRRPUA                                TRIP_DIRECTION=1
    benign  ours only         DEVC MLRPUA                                INITIAL_STATE=False
    benign  ours only         DEVC MLRPUA                                TRIP_DIRECTION=1
    benign  ours only         REAC#1 PYROLYZATE                          CO_YIELD=0
    benign  ours only         REAC#1 PYROLYZATE                          EPUMO2=13100
    benign  ours only         REAC#1 PYROLYZATE                          ID=WOOD_PYROLYZATE
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT SAMPLE XB -0.05,0.05,-0.05,0.05,0,0   ID=SPECIMEN
    benign  ours only         MATL CERAMIC                               EMISSIVITY=0.9
    benign  differs           RAMP WOOD_K                                same curve within 0.25 % (2 vs 2 points)
    benign  differs           RAMP KC_RAMP                               same curve within 0.00 % (6 vs 6 points)
    benign  differs           RAMP CHAR_K                                same curve within 0.00 % (2 vs 2 points)
    benign  differs           RAMP WOOD_CP                               same curve within 0.02 % (3 vs 3 points)
    benign  differs           RAMP CHAR_CP                               same curve within 0.00 % (16 vs 16 points)
    benign  only in ours      RADI                                       
