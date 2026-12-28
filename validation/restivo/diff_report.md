# Restivo_Experiment: FireTwins-generated vs firemodels/fds Validation input files

## Restivo.fds  -  19 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=144,48,48 ours=90,30,30
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    reference only    MESH#1                                     TRNZ_ID=TRNZ
    REAL    differs           MESH#1                                     XB: ref=0,3,0,3,0,3 ours=0,9,0,3,0,3
    REAL    only in reference MULT MESH                                  
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference TRNZ TRNZ                                  
    REAL    differs           TIME                                       T_END: ref=900 ours=300
    REAL    reference only    SURF INLET                                 NO_SLIP=True
    REAL    only in reference DEVC U_LEFT                                
    REAL    only in reference DEVC U_RIGHT                               
    REAL    differs           DEVC U_BOTTOM                              POINTS: ref=144 ours=90
    REAL    differs           DEVC U_BOTTOM                              XB: ref=0.03,8.97,1.5,1.5,0.084,0.084 ours=0,9,1.5,1.5,0.084,0.084
    REAL    reference only    DEVC U_BOTTOM                              X_ID=LENGTH
    REAL    differs           DEVC U_TOP                                 POINTS: ref=144 ours=90
    REAL    differs           DEVC U_TOP                                 XB: ref=0.03,8.97,1.5,1.5,2.916,2.916 ours=0,9,1.5,1.5,2.916,2.916
    REAL    only in ours      DUMP                                       
    REAL    only in ours      DEVC U_VERT_3M                             
    REAL    only in ours      DEVC U_VERT_6M                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN
    benign  ours only         VENT INLET XB 0,0,0,3,2.832,3              ID=INLET
    benign  ours only         VENT OPEN XB 9,9,0,3,0,0.48                ID=EXHAUST
    benign  reference only    DEVC U_TOP                                 HIDE_COORDINATES=True
    benign  only in ours      MISC                                       
