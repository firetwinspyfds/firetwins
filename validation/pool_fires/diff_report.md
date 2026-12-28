# Pool_Fires: FireTwins-generated vs firemodels/fds Validation input files

## VTT_heptane_1_m2.fds  -  316 real, 14 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=40,40,60
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-2,-1,-2,-1,0,1 ours=-2,2,-2,2,0,6
    REAL    differs           TIME                                       T_END: ref=500 ours=120
    REAL    reference only    TIME                                       WALL_INCREMENT=1
    REAL    ours only         REAC#1 N-HEPTANE                           C=7
    REAL    reference only    REAC#1 N-HEPTANE                           FYI=HEPTANE C_7 H_16
    REAL    ours only         REAC#1 N-HEPTANE                           H=16
    REAL    ours only         REAC#1 N-HEPTANE                           HEAT_OF_COMBUSTION=43580
    REAL    ours only         REAC#1 N-HEPTANE                           O=0
    REAL    ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.33
    REAL    only in reference SPEC WATER VAPOR                           
    REAL    only in reference MATL N-HEPTANE LIQUID                      
    REAL    only in reference MATL WATER                                 
    REAL    ours only         SURF POOL                                  EXTERNAL_FLUX=50
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=N-HEPTANE LIQUID ours=N-HEPTANE
    REAL    reference only    SURF POOL                                  MATL_ID(2,1)=WATER
    REAL    ours only         SURF POOL                                  RAMP_EF=IGN
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.025,0.02 ours=0.1
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    only in reference SURF STEEL                                 
    REAL    only in reference OBST POOL XB -0.41366,0.41366,-0.41366,0.41366,0,1 
    REAL    only in reference OBST POOL XB 0.12458,-0.12458,-0.57158,0.57158,0,1 
    REAL    only in reference OBST POOL XB 0.46789,-0.46789,0.35114,-0.35114,0,1 
    REAL    only in reference OBST POOL XB -0.51276,0.51276,-0.2816,0.2816,0,1 
    REAL    only in reference OBST POOL XB 0.12205,-0.12205,0.57213,-0.57213,0,1 
    REAL    only in reference OBST POOL XB 0.58325,-0.58325,0.045254,-0.045254,0,1 
    REAL    only in reference OBST POOL XB 0.57266,-0.57266,-0.11952,0.11952,0,1 
    REAL    only in reference OBST POOL XB 0.51025,-0.51025,0.28613,-0.28613,0,1 
    REAL    only in reference OBST POOL XB -0.35732,0.35732,0.46319,-0.46319,0,1 
    REAL    only in reference OBST POOL XB 0.13468,-0.13468,-0.56929,0.56929,0,1 
    REAL    only in reference OBST POOL XB -0.42271,0.42271,0.4044,-0.4044,0,1 
    REAL    only in reference OBST POOL XB 0.40253,-0.40253,0.42449,-0.42449,0,1 
    REAL    only in reference OBST POOL XB 0.56745,-0.56745,0.14223,-0.14223,0,1 
    REAL    only in reference OBST POOL XB 0.45517,-0.45517,0.36748,-0.36748,0,1 
    REAL    only in reference OBST POOL XB -0.30179,0.30179,0.50114,-0.50114,0,1 
    REAL    only in reference OBST POOL XB -0.096618,0.096618,-0.57697,0.57697,0,1 
    REAL    only in reference OBST POOL XB -0.073583,0.073583,0.58035,-0.58035,0,1 
    REAL    only in reference OBST POOL XB 0.5782,-0.5782,-0.088949,0.088949,0,1 
    REAL    only in reference OBST POOL XB 0.31499,-0.31499,-0.49295,0.49295,0,1 
    REAL    only in reference OBST POOL XB 0.38532,-0.38532,-0.44018,0.44018,0,1 
    REAL    only in reference OBST POOL XB 0.5591,-0.5591,0.17215,-0.17215,0,1 
    REAL    only in reference OBST POOL XB -0.45026,0.45026,0.37348,-0.37348,0,1 
    REAL    only in reference OBST POOL XB 0.45355,-0.45355,-0.36948,0.36948,0,1 
    REAL    only in reference OBST POOL XB -0.55433,0.55433,-0.18693,0.18693,0,1 
    REAL    only in reference OBST POOL XB -0.40442,0.40442,0.4227,-0.4227,0,1 
    REAL    only in reference OBST POOL XB -0.34491,0.34491,0.4725,-0.4725,0,1 
    REAL    only in reference OBST POOL XB -0.58344,0.58344,0.042655,-0.042655,0,1 
    REAL    only in reference OBST POOL XB 0.12965,-0.12965,-0.57045,0.57045,0,1 
    REAL    only in reference OBST POOL XB 0.029735,-0.029735,0.58424,-0.58424,0,1 
    REAL    only in reference OBST POOL XB 0.36548,-0.36548,-0.45678,0.45678,0,1 
    REAL    only in reference OBST POOL XB -0.39494,0.39494,-0.43157,0.43157,0,1 
    REAL    only in reference OBST POOL XB -0.53564,0.53564,-0.2352,0.2352,0,1 
    REAL    only in reference OBST POOL XB -0.31714,0.31714,-0.49157,0.49157,0,1 
    REAL    only in reference OBST POOL XB 0.49574,-0.49574,-0.31059,0.31059,0,1 
    REAL    only in reference OBST POOL XB -0.25634,0.25634,0.52584,-0.52584,0,1 
    REAL    only in reference OBST POOL XB 0.45681,-0.45681,-0.36544,0.36544,0,1 
    REAL    only in reference OBST POOL XB -0.42089,0.42089,-0.4063,0.4063,0,1 
    REAL    only in reference OBST POOL XB -0.58362,0.58362,-0.040125,0.040125,0,1 
    REAL    only in reference OBST STEEL XB -0.45962,0.45962,-0.45962,0.45962,0,1.05 
    REAL    only in reference HOLE  XB -0.41366,0.41366,-0.41366,0.41366,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.13842,-0.13842,-0.63509,0.63509,0,1.05 
    REAL    only in reference HOLE  XB 0.12458,-0.12458,-0.57158,0.57158,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.51988,-0.51988,0.39016,-0.39016,0,1.05 
    REAL    only in reference HOLE  XB 0.46789,-0.46789,0.35114,-0.35114,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.56974,0.56974,-0.31289,0.31289,0,1.05 
    REAL    only in reference HOLE  XB -0.51276,0.51276,-0.2816,0.2816,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.13561,-0.13561,0.6357,-0.6357,0,1.05 
    REAL    only in reference HOLE  XB 0.12205,-0.12205,0.57213,-0.57213,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.64805,-0.64805,0.050282,-0.050282,0,1.05 
    REAL    only in reference HOLE  XB 0.58325,-0.58325,0.045254,-0.045254,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.63629,-0.63629,-0.1328,0.1328,0,1.05 
    REAL    only in reference HOLE  XB 0.57266,-0.57266,-0.11952,0.11952,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.56695,-0.56695,0.31792,-0.31792,0,1.05 
    REAL    only in reference HOLE  XB 0.51025,-0.51025,0.28613,-0.28613,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.39703,0.39703,0.51466,-0.51466,0,1.05 
    REAL    only in reference HOLE  XB -0.35732,0.35732,0.46319,-0.46319,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.14964,-0.14964,-0.63254,0.63254,0,1.05 
    REAL    only in reference HOLE  XB 0.13468,-0.13468,-0.56929,0.56929,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.46968,0.46968,0.44934,-0.44934,0,1.05 
    REAL    only in reference HOLE  XB -0.42271,0.42271,0.4044,-0.4044,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.44725,-0.44725,0.47166,-0.47166,0,1.05 
    REAL    only in reference HOLE  XB 0.40253,-0.40253,0.42449,-0.42449,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.6305,-0.6305,0.15803,-0.15803,0,1.05 
    REAL    only in reference HOLE  XB 0.56745,-0.56745,0.14223,-0.14223,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.50574,-0.50574,0.40832,-0.40832,0,1.05 
    REAL    only in reference HOLE  XB 0.45517,-0.45517,0.36748,-0.36748,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.33533,0.33533,0.55683,-0.55683,0,1.05 
    REAL    only in reference HOLE  XB -0.30179,0.30179,0.50114,-0.50114,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.10735,0.10735,-0.64107,0.64107,0,1.05 
    REAL    only in reference HOLE  XB -0.096618,0.096618,-0.57697,0.57697,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.081759,0.081759,0.64484,-0.64484,0,1.05 
    REAL    only in reference HOLE  XB -0.073583,0.073583,0.58035,-0.58035,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.64244,-0.64244,-0.098832,0.098832,0,1.05 
    REAL    only in reference HOLE  XB 0.5782,-0.5782,-0.088949,0.088949,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.34999,-0.34999,-0.54773,0.54773,0,1.05 
    REAL    only in reference HOLE  XB 0.31499,-0.31499,-0.49295,0.49295,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.42813,-0.42813,-0.48908,0.48908,0,1.05 
    REAL    only in reference HOLE  XB 0.38532,-0.38532,-0.44018,0.44018,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.62122,-0.62122,0.19127,-0.19127,0,1.05 
    REAL    only in reference HOLE  XB 0.5591,-0.5591,0.17215,-0.17215,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.50029,0.50029,0.41498,-0.41498,0,1.05 
    REAL    only in reference HOLE  XB -0.45026,0.45026,0.37348,-0.37348,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.50394,-0.50394,-0.41054,0.41054,0,1.05 
    REAL    only in reference HOLE  XB 0.45355,-0.45355,-0.36948,0.36948,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.61592,0.61592,-0.2077,0.2077,0,1.05 
    REAL    only in reference HOLE  XB -0.55433,0.55433,-0.18693,0.18693,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.44935,0.44935,0.46966,-0.46966,0,1.05 
    REAL    only in reference HOLE  XB -0.40442,0.40442,0.4227,-0.4227,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.38324,0.38324,0.525,-0.525,0,1.05 
    REAL    only in reference HOLE  XB -0.34491,0.34491,0.4725,-0.4725,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.64827,0.64827,0.047394,-0.047394,0,1.05 
    REAL    only in reference HOLE  XB -0.58344,0.58344,0.042655,-0.042655,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.14406,-0.14406,-0.63384,0.63384,0,1.05 
    REAL    only in reference HOLE  XB 0.12965,-0.12965,-0.57045,0.57045,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.033039,-0.033039,0.64916,-0.64916,0,1.05 
    REAL    only in reference HOLE  XB 0.029735,-0.029735,0.58424,-0.58424,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.40609,-0.40609,-0.50753,0.50753,0,1.05 
    REAL    only in reference HOLE  XB 0.36548,-0.36548,-0.45678,0.45678,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.43882,0.43882,-0.47952,0.47952,0,1.05 
    REAL    only in reference HOLE  XB -0.39494,0.39494,-0.43157,0.43157,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.59515,0.59515,-0.26134,0.26134,0,1.05 
    REAL    only in reference HOLE  XB -0.53564,0.53564,-0.2352,0.2352,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.35238,0.35238,-0.54619,0.54619,0,1.05 
    REAL    only in reference HOLE  XB -0.31714,0.31714,-0.49157,0.49157,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.55082,-0.55082,-0.3451,0.3451,0,1.05 
    REAL    only in reference HOLE  XB 0.49574,-0.49574,-0.31059,0.31059,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.28483,0.28483,0.58427,-0.58427,0,1.05 
    REAL    only in reference HOLE  XB -0.25634,0.25634,0.52584,-0.52584,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.50757,-0.50757,-0.40604,0.40604,0,1.05 
    REAL    only in reference HOLE  XB 0.45681,-0.45681,-0.36544,0.36544,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.46766,0.46766,-0.45144,0.45144,0,1.05 
    REAL    only in reference HOLE  XB -0.42089,0.42089,-0.4063,0.4063,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.64847,0.64847,-0.044583,0.044583,0,1.05 
    REAL    only in reference HOLE  XB -0.58362,0.58362,-0.040125,0.040125,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.60612,0.60612,-0.23477,0.23477,0,1.05 
    REAL    only in reference HOLE  XB -0.54551,0.54551,-0.21129,0.21129,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.064648,-0.064648,-0.64678,0.64678,0,1.05 
    REAL    only in reference HOLE  XB 0.058184,-0.058184,-0.5821,0.5821,0.95,1.075 
    REAL    only in reference OBST STEEL XB 0.43881,-0.43881,0.47953,-0.47953,0,1.05 
    REAL    only in reference HOLE  XB 0.39493,-0.39493,0.43158,-0.43158,0.95,1.075 
    REAL    only in reference OBST STEEL XB -0.35719,0.35719,-0.54306,0.54306,0,1.05 
    REAL    only in reference HOLE  XB -0.32147,0.32147,-0.48876,0.48876,0.95,1.075 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    differs           DUMP                                       DT_SLCF: ref=1 ours=0.1
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference DEVC C 1                                   
    REAL    only in reference DEVC C 2                                   
    REAL    only in reference DEVC R 1                                   
    REAL    only in reference DEVC R 2                                   
    REAL    only in reference DEVC G 1                                   
    REAL    only in reference DEVC G 2                                   
    REAL    only in reference DEVC R 1.1                                 
    REAL    only in reference DEVC R 1.2                                 
    REAL    only in reference DEVC R 1.3                                 
    REAL    only in reference DEVC R 1.4                                 
    REAL    only in reference DEVC T_SURF_MEAN                           
    REAL    only in reference DEVC T_SURF_MAX                            
    REAL    only in reference DEVC HF_MEAN                               
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      SURF STEEL SHEET                           
    REAL    only in ours      OBST STEEL SHEET XB -0.7,-0.6,-0.1,0,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.7,-0.6,0,0.1,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.6,-0.5,-0.4,-0.3,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.6,-0.5,-0.3,-0.2,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.6,-0.5,-0.2,-0.1,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.6,-0.5,-0.1,0,0.9,1        
    REAL    only in ours      OBST POOL XB -0.6,-0.5,0,0.1,0.9,1         
    REAL    only in ours      OBST STEEL SHEET XB -0.6,-0.5,0.1,0.2,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.6,-0.5,0.2,0.3,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.6,-0.5,0.3,0.4,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.5,-0.4,-0.5,-0.4,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.5,-0.4,-0.4,-0.3,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.5,-0.4,-0.3,-0.2,0.9,1     
    REAL    only in ours      OBST POOL XB -0.5,-0.4,-0.2,-0.1,0.9,1     
    REAL    only in ours      OBST POOL XB -0.5,-0.4,-0.1,0,0.9,1        
    REAL    only in ours      OBST POOL XB -0.5,-0.4,0,0.1,0.9,1         
    REAL    only in ours      OBST POOL XB -0.5,-0.4,0.1,0.2,0.9,1       
    REAL    only in ours      OBST POOL XB -0.5,-0.4,0.2,0.3,0.9,1       
    REAL    only in ours      OBST STEEL SHEET XB -0.5,-0.4,0.3,0.4,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.5,-0.4,0.4,0.5,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.4,-0.3,-0.6,-0.5,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.4,-0.3,-0.5,-0.4,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.4,-0.3,-0.4,-0.3,0.9,1     
    REAL    only in ours      OBST POOL XB -0.4,-0.3,-0.3,-0.2,0.9,1     
    REAL    only in ours      OBST POOL XB -0.4,-0.3,-0.2,-0.1,0.9,1     
    REAL    only in ours      OBST POOL XB -0.4,-0.3,-0.1,0,0.9,1        
    REAL    only in ours      OBST POOL XB -0.4,-0.3,0,0.1,0.9,1         
    REAL    only in ours      OBST POOL XB -0.4,-0.3,0.1,0.2,0.9,1       
    REAL    only in ours      OBST POOL XB -0.4,-0.3,0.2,0.3,0.9,1       
    REAL    only in ours      OBST POOL XB -0.4,-0.3,0.3,0.4,0.9,1       
    REAL    only in ours      OBST STEEL SHEET XB -0.4,-0.3,0.4,0.5,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.4,-0.3,0.5,0.6,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.3,-0.2,-0.6,-0.5,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.3,-0.2,-0.5,-0.4,0.9,1     
    REAL    only in ours      OBST POOL XB -0.3,-0.2,-0.4,-0.3,0.9,1     
    REAL    only in ours      OBST POOL XB -0.3,-0.2,-0.3,-0.2,0.9,1     
    REAL    only in ours      OBST POOL XB -0.3,-0.2,-0.2,-0.1,0.9,1     
    REAL    only in ours      OBST POOL XB -0.3,-0.2,-0.1,0,0.9,1        
    REAL    only in ours      OBST POOL XB -0.3,-0.2,0,0.1,0.9,1         
    REAL    only in ours      OBST POOL XB -0.3,-0.2,0.1,0.2,0.9,1       
    REAL    only in ours      OBST POOL XB -0.3,-0.2,0.2,0.3,0.9,1       
    REAL    only in ours      OBST POOL XB -0.3,-0.2,0.3,0.4,0.9,1       
    REAL    only in ours      OBST POOL XB -0.3,-0.2,0.4,0.5,0.9,1       
    REAL    only in ours      OBST STEEL SHEET XB -0.3,-0.2,0.5,0.6,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.2,-0.1,-0.6,-0.5,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.2,-0.1,-0.5,-0.4,0.9,1     
    REAL    only in ours      OBST POOL XB -0.2,-0.1,-0.4,-0.3,0.9,1     
    REAL    only in ours      OBST POOL XB -0.2,-0.1,-0.3,-0.2,0.9,1     
    REAL    only in ours      OBST POOL XB -0.2,-0.1,-0.2,-0.1,0.9,1     
    REAL    only in ours      OBST POOL XB -0.2,-0.1,-0.1,0,0.9,1        
    REAL    only in ours      OBST POOL XB -0.2,-0.1,0,0.1,0.9,1         
    REAL    only in ours      OBST POOL XB -0.2,-0.1,0.1,0.2,0.9,1       
    REAL    only in ours      OBST POOL XB -0.2,-0.1,0.2,0.3,0.9,1       
    REAL    only in ours      OBST POOL XB -0.2,-0.1,0.3,0.4,0.9,1       
    REAL    only in ours      OBST POOL XB -0.2,-0.1,0.4,0.5,0.9,1       
    REAL    only in ours      OBST STEEL SHEET XB -0.2,-0.1,0.5,0.6,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.1,0,-0.7,-0.6,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.1,0,-0.6,-0.5,0.9,1        
    REAL    only in ours      OBST POOL XB -0.1,0,-0.5,-0.4,0.9,1        
    REAL    only in ours      OBST POOL XB -0.1,0,-0.4,-0.3,0.9,1        
    REAL    only in ours      OBST POOL XB -0.1,0,-0.3,-0.2,0.9,1        
    REAL    only in ours      OBST POOL XB -0.1,0,-0.2,-0.1,0.9,1        
    REAL    only in ours      OBST POOL XB -0.1,0,-0.1,0,0.9,1           
    REAL    only in ours      OBST POOL XB -0.1,0,0,0.1,0.9,1            
    REAL    only in ours      OBST POOL XB -0.1,0,0.1,0.2,0.9,1          
    REAL    only in ours      OBST POOL XB -0.1,0,0.2,0.3,0.9,1          
    REAL    only in ours      OBST POOL XB -0.1,0,0.3,0.4,0.9,1          
    REAL    only in ours      OBST POOL XB -0.1,0,0.4,0.5,0.9,1          
    REAL    only in ours      OBST POOL XB -0.1,0,0.5,0.6,0.9,1          
    REAL    only in ours      OBST STEEL SHEET XB -0.1,0,0.6,0.7,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0,0.1,-0.7,-0.6,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0,0.1,-0.6,-0.5,0.9,1         
    REAL    only in ours      OBST POOL XB 0,0.1,-0.5,-0.4,0.9,1         
    REAL    only in ours      OBST POOL XB 0,0.1,-0.4,-0.3,0.9,1         
    REAL    only in ours      OBST POOL XB 0,0.1,-0.3,-0.2,0.9,1         
    REAL    only in ours      OBST POOL XB 0,0.1,-0.2,-0.1,0.9,1         
    REAL    only in ours      OBST POOL XB 0,0.1,-0.1,0,0.9,1            
    REAL    only in ours      OBST POOL XB 0,0.1,0,0.1,0.9,1             
    REAL    only in ours      OBST POOL XB 0,0.1,0.1,0.2,0.9,1           
    REAL    only in ours      OBST POOL XB 0,0.1,0.2,0.3,0.9,1           
    REAL    only in ours      OBST POOL XB 0,0.1,0.3,0.4,0.9,1           
    REAL    only in ours      OBST POOL XB 0,0.1,0.4,0.5,0.9,1           
    REAL    only in ours      OBST POOL XB 0,0.1,0.5,0.6,0.9,1           
    REAL    only in ours      OBST STEEL SHEET XB 0,0.1,0.6,0.7,0.9,1.1  
    REAL    only in ours      OBST STEEL SHEET XB 0.1,0.2,-0.6,-0.5,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0.1,0.2,-0.5,-0.4,0.9,1       
    REAL    only in ours      OBST POOL XB 0.1,0.2,-0.4,-0.3,0.9,1       
    REAL    only in ours      OBST POOL XB 0.1,0.2,-0.3,-0.2,0.9,1       
    REAL    only in ours      OBST POOL XB 0.1,0.2,-0.2,-0.1,0.9,1       
    REAL    only in ours      OBST POOL XB 0.1,0.2,-0.1,0,0.9,1          
    REAL    only in ours      OBST POOL XB 0.1,0.2,0,0.1,0.9,1           
    REAL    only in ours      OBST POOL XB 0.1,0.2,0.1,0.2,0.9,1         
    REAL    only in ours      OBST POOL XB 0.1,0.2,0.2,0.3,0.9,1         
    REAL    only in ours      OBST POOL XB 0.1,0.2,0.3,0.4,0.9,1         
    REAL    only in ours      OBST POOL XB 0.1,0.2,0.4,0.5,0.9,1         
    REAL    only in ours      OBST STEEL SHEET XB 0.1,0.2,0.5,0.6,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.2,0.3,-0.6,-0.5,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0.2,0.3,-0.5,-0.4,0.9,1       
    REAL    only in ours      OBST POOL XB 0.2,0.3,-0.4,-0.3,0.9,1       
    REAL    only in ours      OBST POOL XB 0.2,0.3,-0.3,-0.2,0.9,1       
    REAL    only in ours      OBST POOL XB 0.2,0.3,-0.2,-0.1,0.9,1       
    REAL    only in ours      OBST POOL XB 0.2,0.3,-0.1,0,0.9,1          
    REAL    only in ours      OBST POOL XB 0.2,0.3,0,0.1,0.9,1           
    REAL    only in ours      OBST POOL XB 0.2,0.3,0.1,0.2,0.9,1         
    REAL    only in ours      OBST POOL XB 0.2,0.3,0.2,0.3,0.9,1         
    REAL    only in ours      OBST POOL XB 0.2,0.3,0.3,0.4,0.9,1         
    REAL    only in ours      OBST POOL XB 0.2,0.3,0.4,0.5,0.9,1         
    REAL    only in ours      OBST STEEL SHEET XB 0.2,0.3,0.5,0.6,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.3,0.4,-0.6,-0.5,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.3,0.4,-0.5,-0.4,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0.3,0.4,-0.4,-0.3,0.9,1       
    REAL    only in ours      OBST POOL XB 0.3,0.4,-0.3,-0.2,0.9,1       
    REAL    only in ours      OBST POOL XB 0.3,0.4,-0.2,-0.1,0.9,1       
    REAL    only in ours      OBST POOL XB 0.3,0.4,-0.1,0,0.9,1          
    REAL    only in ours      OBST POOL XB 0.3,0.4,0,0.1,0.9,1           
    REAL    only in ours      OBST POOL XB 0.3,0.4,0.1,0.2,0.9,1         
    REAL    only in ours      OBST POOL XB 0.3,0.4,0.2,0.3,0.9,1         
    REAL    only in ours      OBST POOL XB 0.3,0.4,0.3,0.4,0.9,1         
    REAL    only in ours      OBST STEEL SHEET XB 0.3,0.4,0.4,0.5,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.3,0.4,0.5,0.6,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.4,0.5,-0.5,-0.4,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.4,0.5,-0.4,-0.3,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0.4,0.5,-0.3,-0.2,0.9,1       
    REAL    only in ours      OBST POOL XB 0.4,0.5,-0.2,-0.1,0.9,1       
    REAL    only in ours      OBST POOL XB 0.4,0.5,-0.1,0,0.9,1          
    REAL    only in ours      OBST POOL XB 0.4,0.5,0,0.1,0.9,1           
    REAL    only in ours      OBST POOL XB 0.4,0.5,0.1,0.2,0.9,1         
    REAL    only in ours      OBST POOL XB 0.4,0.5,0.2,0.3,0.9,1         
    REAL    only in ours      OBST STEEL SHEET XB 0.4,0.5,0.3,0.4,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.4,0.5,0.4,0.5,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.5,0.6,-0.4,-0.3,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.5,0.6,-0.3,-0.2,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.5,0.6,-0.2,-0.1,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0.5,0.6,-0.1,0,0.9,1          
    REAL    only in ours      OBST POOL XB 0.5,0.6,0,0.1,0.9,1           
    REAL    only in ours      OBST STEEL SHEET XB 0.5,0.6,0.1,0.2,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.5,0.6,0.2,0.3,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.5,0.6,0.3,0.4,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.6,0.7,-0.1,0,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.6,0.7,0,0.1,0.9,1.1  
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=FUEL
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## VTT_heptane_2_m2.fds  -  471 real, 14 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=40,40,60
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-2,-1,-2,-1,0,1 ours=-2,2,-2,2,0,6
    REAL    differs           TIME                                       T_END: ref=500 ours=120
    REAL    reference only    TIME                                       WALL_INCREMENT=1
    REAL    ours only         REAC#1 N-HEPTANE                           C=7
    REAL    reference only    REAC#1 N-HEPTANE                           FYI=HEPTANE C_7 H_16
    REAL    ours only         REAC#1 N-HEPTANE                           H=16
    REAL    ours only         REAC#1 N-HEPTANE                           HEAT_OF_COMBUSTION=43580
    REAL    ours only         REAC#1 N-HEPTANE                           O=0
    REAL    ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.33
    REAL    only in reference SPEC WATER VAPOR                           
    REAL    only in reference MATL N-HEPTANE LIQUID                      
    REAL    only in reference MATL WATER                                 
    REAL    ours only         SURF POOL                                  EXTERNAL_FLUX=50
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=N-HEPTANE LIQUID ours=N-HEPTANE
    REAL    reference only    SURF POOL                                  MATL_ID(2,1)=WATER
    REAL    ours only         SURF POOL                                  RAMP_EF=IGN
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.022,0.02 ours=0.1
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    only in reference SURF STEEL                                 
    REAL    only in reference OBST POOL XB -0.56569,0.56569,-0.56569,0.56569,0,1 
    REAL    only in reference OBST POOL XB 0.17037,-0.17037,-0.78165,0.78165,0,1 
    REAL    only in reference OBST POOL XB 0.63985,-0.63985,0.48019,-0.48019,0,1 
    REAL    only in reference OBST POOL XB -0.70122,0.70122,-0.38509,0.38509,0,1 
    REAL    only in reference OBST POOL XB 0.16691,-0.16691,0.7824,-0.7824,0,1 
    REAL    only in reference OBST POOL XB 0.7976,-0.7976,0.061886,-0.061886,0,1 
    REAL    only in reference OBST POOL XB 0.78313,-0.78313,-0.16344,0.16344,0,1 
    REAL    only in reference OBST POOL XB 0.69778,-0.69778,0.39128,-0.39128,0,1 
    REAL    only in reference OBST POOL XB -0.48865,0.48865,0.63342,-0.63342,0,1 
    REAL    only in reference OBST POOL XB 0.18418,-0.18418,-0.77851,0.77851,0,1 
    REAL    only in reference OBST POOL XB -0.57806,0.57806,0.55303,-0.55303,0,1 
    REAL    only in reference OBST POOL XB 0.55047,-0.55047,0.58051,-0.58051,0,1 
    REAL    only in reference OBST POOL XB 0.776,-0.776,0.1945,-0.1945,0,1 
    REAL    only in reference OBST POOL XB 0.62245,-0.62245,0.50254,-0.50254,0,1 
    REAL    only in reference OBST POOL XB -0.41271,0.41271,0.68532,-0.68532,0,1 
    REAL    only in reference OBST POOL XB -0.13213,0.13213,-0.78901,0.78901,0,1 
    REAL    only in reference OBST POOL XB -0.10063,0.10063,0.79365,-0.79365,0,1 
    REAL    only in reference OBST POOL XB 0.7907,-0.7907,-0.12164,0.12164,0,1 
    REAL    only in reference OBST POOL XB 0.43076,-0.43076,-0.67413,0.67413,0,1 
    REAL    only in reference OBST POOL XB 0.52693,-0.52693,-0.60195,0.60195,0,1 
    REAL    only in reference OBST POOL XB 0.76458,-0.76458,0.23542,-0.23542,0,1 
    REAL    only in reference OBST POOL XB -0.61574,0.61574,0.51074,-0.51074,0,1 
    REAL    only in reference OBST POOL XB 0.62024,-0.62024,-0.50527,0.50527,0,1 
    REAL    only in reference OBST POOL XB -0.75806,0.75806,-0.25563,0.25563,0,1 
    REAL    only in reference OBST POOL XB -0.55305,0.55305,0.57805,-0.57805,0,1 
    REAL    only in reference OBST POOL XB -0.47168,0.47168,0.64616,-0.64616,0,1 
    REAL    only in reference OBST POOL XB -0.79787,0.79787,0.058331,-0.058331,0,1 
    REAL    only in reference OBST POOL XB 0.1773,-0.1773,-0.78011,0.78011,0,1 
    REAL    only in reference OBST POOL XB 0.040663,-0.040663,0.79897,-0.79897,0,1 
    REAL    only in reference OBST POOL XB 0.4998,-0.4998,-0.62466,0.62466,0,1 
    REAL    only in reference OBST POOL XB -0.54009,0.54009,-0.59018,0.59018,0,1 
    REAL    only in reference OBST POOL XB -0.73249,0.73249,-0.32164,0.32164,0,1 
    REAL    only in reference OBST POOL XB -0.4337,0.4337,-0.67224,0.67224,0,1 
    REAL    only in reference OBST POOL XB 0.67794,-0.67794,-0.42474,0.42474,0,1 
    REAL    only in reference OBST POOL XB -0.35056,0.35056,0.7191,-0.7191,0,1 
    REAL    only in reference OBST POOL XB 0.6247,-0.6247,-0.49975,0.49975,0,1 
    REAL    only in reference OBST POOL XB -0.57558,0.57558,-0.55562,0.55562,0,1 
    REAL    only in reference OBST POOL XB -0.79812,0.79812,-0.054872,0.054872,0,1 
    REAL    only in reference OBST POOL XB -0.746,0.746,-0.28894,0.28894,0,1 
    REAL    only in reference OBST POOL XB 0.079567,-0.079567,-0.79603,0.79603,0,1 
    REAL    only in reference OBST POOL XB 0.54007,-0.54007,0.59019,-0.59019,0,1 
    REAL    only in reference OBST POOL XB -0.43961,0.43961,-0.66839,0.66839,0,1 
    REAL    only in reference OBST POOL XB -0.43675,0.43675,0.67026,-0.67026,0,1 
    REAL    only in reference OBST POOL XB 0.31506,-0.31506,0.73535,-0.73535,0,1 
    REAL    only in reference OBST POOL XB 0.30199,-0.30199,0.74081,-0.74081,0,1 
    REAL    only in reference OBST POOL XB -0.47172,0.47172,0.64613,-0.64613,0,1 
    REAL    only in reference OBST POOL XB -0.37881,0.37881,-0.70463,0.70463,0,1 
    REAL    only in reference OBST POOL XB 0.46298,-0.46298,0.65242,-0.65242,0,1 
    REAL    only in reference OBST POOL XB 0.20485,-0.20485,-0.77333,0.77333,0,1 
    REAL    only in reference OBST POOL XB -0.67599,0.67599,-0.42783,0.42783,0,1 
    REAL    only in reference OBST POOL XB -0.76456,0.76456,-0.23548,0.23548,0,1 
    REAL    only in reference OBST STEEL XB -0.60811,0.60811,-0.60811,0.60811,0,1.05 
    REAL    only in reference HOLE  XB -0.56569,0.56569,-0.56569,0.56569,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.18314,-0.18314,-0.84027,0.84027,0,1.05 
    REAL    only in reference HOLE  XB 0.17037,-0.17037,-0.78165,0.78165,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.68784,-0.68784,0.51621,-0.51621,0,1.05 
    REAL    only in reference HOLE  XB 0.63985,-0.63985,0.48019,-0.48019,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.75381,0.75381,-0.41398,0.41398,0,1.05 
    REAL    only in reference HOLE  XB -0.70122,0.70122,-0.38509,0.38509,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.17942,-0.17942,0.84107,-0.84107,0,1.05 
    REAL    only in reference HOLE  XB 0.16691,-0.16691,0.7824,-0.7824,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.85742,-0.85742,0.066527,-0.066527,0,1.05 
    REAL    only in reference HOLE  XB 0.7976,-0.7976,0.061886,-0.061886,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.84186,-0.84186,-0.1757,0.1757,0,1.05 
    REAL    only in reference HOLE  XB 0.78313,-0.78313,-0.16344,0.16344,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.75011,-0.75011,0.42063,-0.42063,0,1.05 
    REAL    only in reference HOLE  XB 0.69778,-0.69778,0.39128,-0.39128,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.5253,0.5253,0.68093,-0.68093,0,1.05 
    REAL    only in reference HOLE  XB -0.48865,0.48865,0.63342,-0.63342,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.19799,-0.19799,-0.8369,0.8369,0,1.05 
    REAL    only in reference HOLE  XB 0.18418,-0.18418,-0.77851,0.77851,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.62142,0.62142,0.59451,-0.59451,0,1.05 
    REAL    only in reference HOLE  XB -0.57806,0.57806,0.55303,-0.55303,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.59175,-0.59175,0.62404,-0.62404,0,1.05 
    REAL    only in reference HOLE  XB 0.55047,-0.55047,0.58051,-0.58051,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.8342,-0.8342,0.20908,-0.20908,0,1.05 
    REAL    only in reference HOLE  XB 0.776,-0.776,0.1945,-0.1945,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.66914,-0.66914,0.54023,-0.54023,0,1.05 
    REAL    only in reference HOLE  XB 0.62245,-0.62245,0.50254,-0.50254,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.44366,0.44366,0.73672,-0.73672,0,1.05 
    REAL    only in reference HOLE  XB -0.41271,0.41271,0.68532,-0.68532,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.14204,0.14204,-0.84819,0.84819,0,1.05 
    REAL    only in reference HOLE  XB -0.13213,0.13213,-0.78901,0.78901,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.10817,0.10817,0.85317,-0.85317,0,1.05 
    REAL    only in reference HOLE  XB -0.10063,0.10063,0.79365,-0.79365,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.85,-0.85,-0.13076,0.13076,0,1.05 
    REAL    only in reference HOLE  XB 0.7907,-0.7907,-0.12164,0.12164,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.46307,-0.46307,-0.72468,0.72468,0,1.05 
    REAL    only in reference HOLE  XB 0.43076,-0.43076,-0.67413,0.67413,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.56645,-0.56645,-0.6471,0.6471,0,1.05 
    REAL    only in reference HOLE  XB 0.52693,-0.52693,-0.60195,0.60195,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.82192,-0.82192,0.25307,-0.25307,0,1.05 
    REAL    only in reference HOLE  XB 0.76458,-0.76458,0.23542,-0.23542,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.66192,0.66192,0.54905,-0.54905,0,1.05 
    REAL    only in reference HOLE  XB -0.61574,0.61574,0.51074,-0.51074,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.66676,-0.66676,-0.54317,0.54317,0,1.05 
    REAL    only in reference HOLE  XB 0.62024,-0.62024,-0.50527,0.50527,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.81491,0.81491,-0.2748,0.2748,0,1.05 
    REAL    only in reference HOLE  XB -0.75806,0.75806,-0.25563,0.25563,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.59453,0.59453,0.6214,-0.6214,0,1.05 
    REAL    only in reference HOLE  XB -0.55305,0.55305,0.57805,-0.57805,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.50705,0.50705,0.69462,-0.69462,0,1.05 
    REAL    only in reference HOLE  XB -0.47168,0.47168,0.64616,-0.64616,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.85771,0.85771,0.062706,-0.062706,0,1.05 
    REAL    only in reference HOLE  XB -0.79787,0.79787,0.058331,-0.058331,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.1906,-0.1906,-0.83861,0.83861,0,1.05 
    REAL    only in reference HOLE  XB 0.1773,-0.1773,-0.78011,0.78011,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.043713,-0.043713,0.85889,-0.85889,0,1.05 
    REAL    only in reference HOLE  XB 0.040663,-0.040663,0.79897,-0.79897,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.53729,-0.53729,-0.67151,0.67151,0,1.05 
    REAL    only in reference HOLE  XB 0.4998,-0.4998,-0.62466,0.62466,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.58059,0.58059,-0.63444,0.63444,0,1.05 
    REAL    only in reference HOLE  XB -0.54009,0.54009,-0.59018,0.59018,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.78743,0.78743,-0.34577,0.34577,0,1.05 
    REAL    only in reference HOLE  XB -0.73249,0.73249,-0.32164,0.32164,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.46623,0.46623,-0.72266,0.72266,0,1.05 
    REAL    only in reference HOLE  XB -0.4337,0.4337,-0.67224,0.67224,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.72878,-0.72878,-0.45659,0.45659,0,1.05 
    REAL    only in reference HOLE  XB 0.67794,-0.67794,-0.42474,0.42474,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.37685,0.37685,0.77304,-0.77304,0,1.05 
    REAL    only in reference HOLE  XB -0.35056,0.35056,0.7191,-0.7191,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.67156,-0.67156,-0.53723,0.53723,0,1.05 
    REAL    only in reference HOLE  XB 0.6247,-0.6247,-0.49975,0.49975,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.61875,0.61875,-0.59729,0.59729,0,1.05 
    REAL    only in reference HOLE  XB -0.57558,0.57558,-0.55562,0.55562,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.85797,0.85797,-0.058987,0.058987,0,1.05 
    REAL    only in reference HOLE  XB -0.79812,0.79812,-0.054872,0.054872,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.80195,0.80195,-0.31061,0.31061,0,1.05 
    REAL    only in reference HOLE  XB -0.746,0.746,-0.28894,0.28894,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.085535,-0.085535,-0.85574,0.85574,0,1.05 
    REAL    only in reference HOLE  XB 0.079567,-0.079567,-0.79603,0.79603,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.58057,-0.58057,0.63446,-0.63446,0,1.05 
    REAL    only in reference HOLE  XB 0.54007,-0.54007,0.59019,-0.59019,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.47258,0.47258,-0.71852,0.71852,0,1.05 
    REAL    only in reference HOLE  XB -0.43961,0.43961,-0.66839,0.66839,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.46951,0.46951,0.72053,-0.72053,0,1.05 
    REAL    only in reference HOLE  XB -0.43675,0.43675,0.67026,-0.67026,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.33869,-0.33869,0.7905,-0.7905,0,1.05 
    REAL    only in reference HOLE  XB 0.31506,-0.31506,0.73535,-0.73535,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.32464,-0.32464,0.79637,-0.79637,0,1.05 
    REAL    only in reference HOLE  XB 0.30199,-0.30199,0.74081,-0.74081,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.50709,0.50709,0.69459,-0.69459,0,1.05 
    REAL    only in reference HOLE  XB -0.47172,0.47172,0.64613,-0.64613,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.40722,0.40722,-0.75748,0.75748,0,1.05 
    REAL    only in reference HOLE  XB -0.37881,0.37881,-0.70463,0.70463,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.4977,-0.4977,0.70135,-0.70135,0,1.05 
    REAL    only in reference HOLE  XB 0.46298,-0.46298,0.65242,-0.65242,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.22022,-0.22022,-0.83133,0.83133,0,1.05 
    REAL    only in reference HOLE  XB 0.20485,-0.20485,-0.77333,0.77333,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.72669,0.72669,-0.45992,0.45992,0,1.05 
    REAL    only in reference HOLE  XB -0.67599,0.67599,-0.42783,0.42783,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.8219,0.8219,-0.25315,0.25315,0,1.05 
    REAL    only in reference HOLE  XB -0.76456,0.76456,-0.23548,0.23548,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.44031,0.44031,-0.73873,0.73873,0,1.05 
    REAL    only in reference HOLE  XB -0.40959,0.40959,-0.68719,0.68719,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.80062,-0.80062,-0.31402,0.31402,0,1.05 
    REAL    only in reference HOLE  XB 0.74476,-0.74476,-0.29211,0.29211,0.95,1.1 
    REAL    only in reference OBST STEEL XB -0.61087,0.61087,0.60534,-0.60534,0,1.05 
    REAL    only in reference HOLE  XB -0.56825,0.56825,0.56311,-0.56311,0.95,1.1 
    REAL    only in reference OBST STEEL XB 0.84486,-0.84486,-0.16067,0.16067,0,1.05 
    REAL    only in reference HOLE  XB 0.78591,-0.78591,-0.14946,0.14946,0.95,1.1 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    differs           DUMP                                       DT_SLCF: ref=1 ours=0.1
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference DEVC C 1                                   
    REAL    only in reference DEVC C 2                                   
    REAL    only in reference DEVC R 1                                   
    REAL    only in reference DEVC R 2                                   
    REAL    only in reference DEVC G 1                                   
    REAL    only in reference DEVC G 2                                   
    REAL    only in reference DEVC R 1.1                                 
    REAL    only in reference DEVC R 1.2                                 
    REAL    only in reference DEVC R 1.3                                 
    REAL    only in reference DEVC R 1.4                                 
    REAL    only in reference DEVC T_SURF_MEAN                           
    REAL    only in reference DEVC T_SURF_MAX                            
    REAL    only in reference DEVC HF_MEAN                               
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      SURF STEEL SHEET                           
    REAL    only in ours      OBST STEEL SHEET XB -0.9,-0.8,-0.3,-0.2,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.9,-0.8,-0.2,-0.1,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.9,-0.8,-0.1,0,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.9,-0.8,0,0.1,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.9,-0.8,0.1,0.2,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.9,-0.8,0.2,0.3,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.8,-0.7,-0.5,-0.4,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.8,-0.7,-0.4,-0.3,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.8,-0.7,-0.3,-0.2,0.9,1     
    REAL    only in ours      OBST POOL XB -0.8,-0.7,-0.2,-0.1,0.9,1     
    REAL    only in ours      OBST POOL XB -0.8,-0.7,-0.1,0,0.9,1        
    REAL    only in ours      OBST POOL XB -0.8,-0.7,0,0.1,0.9,1         
    REAL    only in ours      OBST POOL XB -0.8,-0.7,0.1,0.2,0.9,1       
    REAL    only in ours      OBST POOL XB -0.8,-0.7,0.2,0.3,0.9,1       
    REAL    only in ours      OBST STEEL SHEET XB -0.8,-0.7,0.3,0.4,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.8,-0.7,0.4,0.5,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.7,-0.6,-0.6,-0.5,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.7,-0.6,-0.5,-0.4,0.9,1     
    REAL    only in ours      OBST POOL XB -0.7,-0.6,-0.4,-0.3,0.9,1     
    REAL    only in ours      OBST POOL XB -0.7,-0.6,-0.3,-0.2,0.9,1     
    REAL    only in ours      OBST POOL XB -0.7,-0.6,-0.2,-0.1,0.9,1     
    REAL    only in ours      OBST POOL XB -0.7,-0.6,-0.1,0,0.9,1        
    REAL    only in ours      OBST POOL XB -0.7,-0.6,0,0.1,0.9,1         
    REAL    only in ours      OBST POOL XB -0.7,-0.6,0.1,0.2,0.9,1       
    REAL    only in ours      OBST POOL XB -0.7,-0.6,0.2,0.3,0.9,1       
    REAL    only in ours      OBST POOL XB -0.7,-0.6,0.3,0.4,0.9,1       
    REAL    only in ours      OBST POOL XB -0.7,-0.6,0.4,0.5,0.9,1       
    REAL    only in ours      OBST STEEL SHEET XB -0.7,-0.6,0.5,0.6,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.6,-0.5,-0.7,-0.6,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.6,-0.5,-0.6,-0.5,0.9,1     
    REAL    only in ours      OBST POOL XB -0.6,-0.5,-0.5,-0.4,0.9,1     
    REAL    only in ours      OBST POOL XB -0.6,-0.5,-0.4,-0.3,0.9,1     
    REAL    only in ours      OBST POOL XB -0.6,-0.5,-0.3,-0.2,0.9,1     
    REAL    only in ours      OBST POOL XB -0.6,-0.5,-0.2,-0.1,0.9,1     
    REAL    only in ours      OBST POOL XB -0.6,-0.5,-0.1,0,0.9,1        
    REAL    only in ours      OBST POOL XB -0.6,-0.5,0,0.1,0.9,1         
    REAL    only in ours      OBST POOL XB -0.6,-0.5,0.1,0.2,0.9,1       
    REAL    only in ours      OBST POOL XB -0.6,-0.5,0.2,0.3,0.9,1       
    REAL    only in ours      OBST POOL XB -0.6,-0.5,0.3,0.4,0.9,1       
    REAL    only in ours      OBST POOL XB -0.6,-0.5,0.4,0.5,0.9,1       
    REAL    only in ours      OBST POOL XB -0.6,-0.5,0.5,0.6,0.9,1       
    REAL    only in ours      OBST STEEL SHEET XB -0.6,-0.5,0.6,0.7,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.5,-0.4,-0.8,-0.7,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.5,-0.4,-0.7,-0.6,0.9,1     
    REAL    only in ours      OBST POOL XB -0.5,-0.4,-0.6,-0.5,0.9,1     
    REAL    only in ours      OBST POOL XB -0.5,-0.4,-0.5,-0.4,0.9,1     
    REAL    only in ours      OBST POOL XB -0.5,-0.4,-0.4,-0.3,0.9,1     
    REAL    only in ours      OBST POOL XB -0.5,-0.4,-0.3,-0.2,0.9,1     
    REAL    only in ours      OBST POOL XB -0.5,-0.4,-0.2,-0.1,0.9,1     
    REAL    only in ours      OBST POOL XB -0.5,-0.4,-0.1,0,0.9,1        
    REAL    only in ours      OBST POOL XB -0.5,-0.4,0,0.1,0.9,1         
    REAL    only in ours      OBST POOL XB -0.5,-0.4,0.1,0.2,0.9,1       
    REAL    only in ours      OBST POOL XB -0.5,-0.4,0.2,0.3,0.9,1       
    REAL    only in ours      OBST POOL XB -0.5,-0.4,0.3,0.4,0.9,1       
    REAL    only in ours      OBST POOL XB -0.5,-0.4,0.4,0.5,0.9,1       
    REAL    only in ours      OBST POOL XB -0.5,-0.4,0.5,0.6,0.9,1       
    REAL    only in ours      OBST POOL XB -0.5,-0.4,0.6,0.7,0.9,1       
    REAL    only in ours      OBST STEEL SHEET XB -0.5,-0.4,0.7,0.8,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.4,-0.3,-0.8,-0.7,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.4,-0.3,-0.7,-0.6,0.9,1     
    REAL    only in ours      OBST POOL XB -0.4,-0.3,-0.6,-0.5,0.9,1     
    REAL    only in ours      OBST POOL XB -0.4,-0.3,-0.5,-0.4,0.9,1     
    REAL    only in ours      OBST POOL XB -0.4,-0.3,-0.4,-0.3,0.9,1     
    REAL    only in ours      OBST POOL XB -0.4,-0.3,-0.3,-0.2,0.9,1     
    REAL    only in ours      OBST POOL XB -0.4,-0.3,-0.2,-0.1,0.9,1     
    REAL    only in ours      OBST POOL XB -0.4,-0.3,-0.1,0,0.9,1        
    REAL    only in ours      OBST POOL XB -0.4,-0.3,0,0.1,0.9,1         
    REAL    only in ours      OBST POOL XB -0.4,-0.3,0.1,0.2,0.9,1       
    REAL    only in ours      OBST POOL XB -0.4,-0.3,0.2,0.3,0.9,1       
    REAL    only in ours      OBST POOL XB -0.4,-0.3,0.3,0.4,0.9,1       
    REAL    only in ours      OBST POOL XB -0.4,-0.3,0.4,0.5,0.9,1       
    REAL    only in ours      OBST POOL XB -0.4,-0.3,0.5,0.6,0.9,1       
    REAL    only in ours      OBST POOL XB -0.4,-0.3,0.6,0.7,0.9,1       
    REAL    only in ours      OBST STEEL SHEET XB -0.4,-0.3,0.7,0.8,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.3,-0.2,-0.9,-0.8,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.3,-0.2,-0.8,-0.7,0.9,1     
    REAL    only in ours      OBST POOL XB -0.3,-0.2,-0.7,-0.6,0.9,1     
    REAL    only in ours      OBST POOL XB -0.3,-0.2,-0.6,-0.5,0.9,1     
    REAL    only in ours      OBST POOL XB -0.3,-0.2,-0.5,-0.4,0.9,1     
    REAL    only in ours      OBST POOL XB -0.3,-0.2,-0.4,-0.3,0.9,1     
    REAL    only in ours      OBST POOL XB -0.3,-0.2,-0.3,-0.2,0.9,1     
    REAL    only in ours      OBST POOL XB -0.3,-0.2,-0.2,-0.1,0.9,1     
    REAL    only in ours      OBST POOL XB -0.3,-0.2,-0.1,0,0.9,1        
    REAL    only in ours      OBST POOL XB -0.3,-0.2,0,0.1,0.9,1         
    REAL    only in ours      OBST POOL XB -0.3,-0.2,0.1,0.2,0.9,1       
    REAL    only in ours      OBST POOL XB -0.3,-0.2,0.2,0.3,0.9,1       
    REAL    only in ours      OBST POOL XB -0.3,-0.2,0.3,0.4,0.9,1       
    REAL    only in ours      OBST POOL XB -0.3,-0.2,0.4,0.5,0.9,1       
    REAL    only in ours      OBST POOL XB -0.3,-0.2,0.5,0.6,0.9,1       
    REAL    only in ours      OBST POOL XB -0.3,-0.2,0.6,0.7,0.9,1       
    REAL    only in ours      OBST POOL XB -0.3,-0.2,0.7,0.8,0.9,1       
    REAL    only in ours      OBST STEEL SHEET XB -0.3,-0.2,0.8,0.9,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.2,-0.1,-0.9,-0.8,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.2,-0.1,-0.8,-0.7,0.9,1     
    REAL    only in ours      OBST POOL XB -0.2,-0.1,-0.7,-0.6,0.9,1     
    REAL    only in ours      OBST POOL XB -0.2,-0.1,-0.6,-0.5,0.9,1     
    REAL    only in ours      OBST POOL XB -0.2,-0.1,-0.5,-0.4,0.9,1     
    REAL    only in ours      OBST POOL XB -0.2,-0.1,-0.4,-0.3,0.9,1     
    REAL    only in ours      OBST POOL XB -0.2,-0.1,-0.3,-0.2,0.9,1     
    REAL    only in ours      OBST POOL XB -0.2,-0.1,-0.2,-0.1,0.9,1     
    REAL    only in ours      OBST POOL XB -0.2,-0.1,-0.1,0,0.9,1        
    REAL    only in ours      OBST POOL XB -0.2,-0.1,0,0.1,0.9,1         
    REAL    only in ours      OBST POOL XB -0.2,-0.1,0.1,0.2,0.9,1       
    REAL    only in ours      OBST POOL XB -0.2,-0.1,0.2,0.3,0.9,1       
    REAL    only in ours      OBST POOL XB -0.2,-0.1,0.3,0.4,0.9,1       
    REAL    only in ours      OBST POOL XB -0.2,-0.1,0.4,0.5,0.9,1       
    REAL    only in ours      OBST POOL XB -0.2,-0.1,0.5,0.6,0.9,1       
    REAL    only in ours      OBST POOL XB -0.2,-0.1,0.6,0.7,0.9,1       
    REAL    only in ours      OBST POOL XB -0.2,-0.1,0.7,0.8,0.9,1       
    REAL    only in ours      OBST STEEL SHEET XB -0.2,-0.1,0.8,0.9,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB -0.1,0,-0.9,-0.8,0.9,1.1 
    REAL    only in ours      OBST POOL XB -0.1,0,-0.8,-0.7,0.9,1        
    REAL    only in ours      OBST POOL XB -0.1,0,-0.7,-0.6,0.9,1        
    REAL    only in ours      OBST POOL XB -0.1,0,-0.6,-0.5,0.9,1        
    REAL    only in ours      OBST POOL XB -0.1,0,-0.5,-0.4,0.9,1        
    REAL    only in ours      OBST POOL XB -0.1,0,-0.4,-0.3,0.9,1        
    REAL    only in ours      OBST POOL XB -0.1,0,-0.3,-0.2,0.9,1        
    REAL    only in ours      OBST POOL XB -0.1,0,-0.2,-0.1,0.9,1        
    REAL    only in ours      OBST POOL XB -0.1,0,-0.1,0,0.9,1           
    REAL    only in ours      OBST POOL XB -0.1,0,0,0.1,0.9,1            
    REAL    only in ours      OBST POOL XB -0.1,0,0.1,0.2,0.9,1          
    REAL    only in ours      OBST POOL XB -0.1,0,0.2,0.3,0.9,1          
    REAL    only in ours      OBST POOL XB -0.1,0,0.3,0.4,0.9,1          
    REAL    only in ours      OBST POOL XB -0.1,0,0.4,0.5,0.9,1          
    REAL    only in ours      OBST POOL XB -0.1,0,0.5,0.6,0.9,1          
    REAL    only in ours      OBST POOL XB -0.1,0,0.6,0.7,0.9,1          
    REAL    only in ours      OBST POOL XB -0.1,0,0.7,0.8,0.9,1          
    REAL    only in ours      OBST STEEL SHEET XB -0.1,0,0.8,0.9,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0,0.1,-0.9,-0.8,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0,0.1,-0.8,-0.7,0.9,1         
    REAL    only in ours      OBST POOL XB 0,0.1,-0.7,-0.6,0.9,1         
    REAL    only in ours      OBST POOL XB 0,0.1,-0.6,-0.5,0.9,1         
    REAL    only in ours      OBST POOL XB 0,0.1,-0.5,-0.4,0.9,1         
    REAL    only in ours      OBST POOL XB 0,0.1,-0.4,-0.3,0.9,1         
    REAL    only in ours      OBST POOL XB 0,0.1,-0.3,-0.2,0.9,1         
    REAL    only in ours      OBST POOL XB 0,0.1,-0.2,-0.1,0.9,1         
    REAL    only in ours      OBST POOL XB 0,0.1,-0.1,0,0.9,1            
    REAL    only in ours      OBST POOL XB 0,0.1,0,0.1,0.9,1             
    REAL    only in ours      OBST POOL XB 0,0.1,0.1,0.2,0.9,1           
    REAL    only in ours      OBST POOL XB 0,0.1,0.2,0.3,0.9,1           
    REAL    only in ours      OBST POOL XB 0,0.1,0.3,0.4,0.9,1           
    REAL    only in ours      OBST POOL XB 0,0.1,0.4,0.5,0.9,1           
    REAL    only in ours      OBST POOL XB 0,0.1,0.5,0.6,0.9,1           
    REAL    only in ours      OBST POOL XB 0,0.1,0.6,0.7,0.9,1           
    REAL    only in ours      OBST POOL XB 0,0.1,0.7,0.8,0.9,1           
    REAL    only in ours      OBST STEEL SHEET XB 0,0.1,0.8,0.9,0.9,1.1  
    REAL    only in ours      OBST STEEL SHEET XB 0.1,0.2,-0.9,-0.8,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0.1,0.2,-0.8,-0.7,0.9,1       
    REAL    only in ours      OBST POOL XB 0.1,0.2,-0.7,-0.6,0.9,1       
    REAL    only in ours      OBST POOL XB 0.1,0.2,-0.6,-0.5,0.9,1       
    REAL    only in ours      OBST POOL XB 0.1,0.2,-0.5,-0.4,0.9,1       
    REAL    only in ours      OBST POOL XB 0.1,0.2,-0.4,-0.3,0.9,1       
    REAL    only in ours      OBST POOL XB 0.1,0.2,-0.3,-0.2,0.9,1       
    REAL    only in ours      OBST POOL XB 0.1,0.2,-0.2,-0.1,0.9,1       
    REAL    only in ours      OBST POOL XB 0.1,0.2,-0.1,0,0.9,1          
    REAL    only in ours      OBST POOL XB 0.1,0.2,0,0.1,0.9,1           
    REAL    only in ours      OBST POOL XB 0.1,0.2,0.1,0.2,0.9,1         
    REAL    only in ours      OBST POOL XB 0.1,0.2,0.2,0.3,0.9,1         
    REAL    only in ours      OBST POOL XB 0.1,0.2,0.3,0.4,0.9,1         
    REAL    only in ours      OBST POOL XB 0.1,0.2,0.4,0.5,0.9,1         
    REAL    only in ours      OBST POOL XB 0.1,0.2,0.5,0.6,0.9,1         
    REAL    only in ours      OBST POOL XB 0.1,0.2,0.6,0.7,0.9,1         
    REAL    only in ours      OBST POOL XB 0.1,0.2,0.7,0.8,0.9,1         
    REAL    only in ours      OBST STEEL SHEET XB 0.1,0.2,0.8,0.9,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.2,0.3,-0.9,-0.8,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0.2,0.3,-0.8,-0.7,0.9,1       
    REAL    only in ours      OBST POOL XB 0.2,0.3,-0.7,-0.6,0.9,1       
    REAL    only in ours      OBST POOL XB 0.2,0.3,-0.6,-0.5,0.9,1       
    REAL    only in ours      OBST POOL XB 0.2,0.3,-0.5,-0.4,0.9,1       
    REAL    only in ours      OBST POOL XB 0.2,0.3,-0.4,-0.3,0.9,1       
    REAL    only in ours      OBST POOL XB 0.2,0.3,-0.3,-0.2,0.9,1       
    REAL    only in ours      OBST POOL XB 0.2,0.3,-0.2,-0.1,0.9,1       
    REAL    only in ours      OBST POOL XB 0.2,0.3,-0.1,0,0.9,1          
    REAL    only in ours      OBST POOL XB 0.2,0.3,0,0.1,0.9,1           
    REAL    only in ours      OBST POOL XB 0.2,0.3,0.1,0.2,0.9,1         
    REAL    only in ours      OBST POOL XB 0.2,0.3,0.2,0.3,0.9,1         
    REAL    only in ours      OBST POOL XB 0.2,0.3,0.3,0.4,0.9,1         
    REAL    only in ours      OBST POOL XB 0.2,0.3,0.4,0.5,0.9,1         
    REAL    only in ours      OBST POOL XB 0.2,0.3,0.5,0.6,0.9,1         
    REAL    only in ours      OBST POOL XB 0.2,0.3,0.6,0.7,0.9,1         
    REAL    only in ours      OBST POOL XB 0.2,0.3,0.7,0.8,0.9,1         
    REAL    only in ours      OBST STEEL SHEET XB 0.2,0.3,0.8,0.9,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.3,0.4,-0.8,-0.7,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0.3,0.4,-0.7,-0.6,0.9,1       
    REAL    only in ours      OBST POOL XB 0.3,0.4,-0.6,-0.5,0.9,1       
    REAL    only in ours      OBST POOL XB 0.3,0.4,-0.5,-0.4,0.9,1       
    REAL    only in ours      OBST POOL XB 0.3,0.4,-0.4,-0.3,0.9,1       
    REAL    only in ours      OBST POOL XB 0.3,0.4,-0.3,-0.2,0.9,1       
    REAL    only in ours      OBST POOL XB 0.3,0.4,-0.2,-0.1,0.9,1       
    REAL    only in ours      OBST POOL XB 0.3,0.4,-0.1,0,0.9,1          
    REAL    only in ours      OBST POOL XB 0.3,0.4,0,0.1,0.9,1           
    REAL    only in ours      OBST POOL XB 0.3,0.4,0.1,0.2,0.9,1         
    REAL    only in ours      OBST POOL XB 0.3,0.4,0.2,0.3,0.9,1         
    REAL    only in ours      OBST POOL XB 0.3,0.4,0.3,0.4,0.9,1         
    REAL    only in ours      OBST POOL XB 0.3,0.4,0.4,0.5,0.9,1         
    REAL    only in ours      OBST POOL XB 0.3,0.4,0.5,0.6,0.9,1         
    REAL    only in ours      OBST POOL XB 0.3,0.4,0.6,0.7,0.9,1         
    REAL    only in ours      OBST STEEL SHEET XB 0.3,0.4,0.7,0.8,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.4,0.5,-0.8,-0.7,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0.4,0.5,-0.7,-0.6,0.9,1       
    REAL    only in ours      OBST POOL XB 0.4,0.5,-0.6,-0.5,0.9,1       
    REAL    only in ours      OBST POOL XB 0.4,0.5,-0.5,-0.4,0.9,1       
    REAL    only in ours      OBST POOL XB 0.4,0.5,-0.4,-0.3,0.9,1       
    REAL    only in ours      OBST POOL XB 0.4,0.5,-0.3,-0.2,0.9,1       
    REAL    only in ours      OBST POOL XB 0.4,0.5,-0.2,-0.1,0.9,1       
    REAL    only in ours      OBST POOL XB 0.4,0.5,-0.1,0,0.9,1          
    REAL    only in ours      OBST POOL XB 0.4,0.5,0,0.1,0.9,1           
    REAL    only in ours      OBST POOL XB 0.4,0.5,0.1,0.2,0.9,1         
    REAL    only in ours      OBST POOL XB 0.4,0.5,0.2,0.3,0.9,1         
    REAL    only in ours      OBST POOL XB 0.4,0.5,0.3,0.4,0.9,1         
    REAL    only in ours      OBST POOL XB 0.4,0.5,0.4,0.5,0.9,1         
    REAL    only in ours      OBST POOL XB 0.4,0.5,0.5,0.6,0.9,1         
    REAL    only in ours      OBST POOL XB 0.4,0.5,0.6,0.7,0.9,1         
    REAL    only in ours      OBST STEEL SHEET XB 0.4,0.5,0.7,0.8,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.5,0.6,-0.7,-0.6,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0.5,0.6,-0.6,-0.5,0.9,1       
    REAL    only in ours      OBST POOL XB 0.5,0.6,-0.5,-0.4,0.9,1       
    REAL    only in ours      OBST POOL XB 0.5,0.6,-0.4,-0.3,0.9,1       
    REAL    only in ours      OBST POOL XB 0.5,0.6,-0.3,-0.2,0.9,1       
    REAL    only in ours      OBST POOL XB 0.5,0.6,-0.2,-0.1,0.9,1       
    REAL    only in ours      OBST POOL XB 0.5,0.6,-0.1,0,0.9,1          
    REAL    only in ours      OBST POOL XB 0.5,0.6,0,0.1,0.9,1           
    REAL    only in ours      OBST POOL XB 0.5,0.6,0.1,0.2,0.9,1         
    REAL    only in ours      OBST POOL XB 0.5,0.6,0.2,0.3,0.9,1         
    REAL    only in ours      OBST POOL XB 0.5,0.6,0.3,0.4,0.9,1         
    REAL    only in ours      OBST POOL XB 0.5,0.6,0.4,0.5,0.9,1         
    REAL    only in ours      OBST POOL XB 0.5,0.6,0.5,0.6,0.9,1         
    REAL    only in ours      OBST STEEL SHEET XB 0.5,0.6,0.6,0.7,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.6,0.7,-0.6,-0.5,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0.6,0.7,-0.5,-0.4,0.9,1       
    REAL    only in ours      OBST POOL XB 0.6,0.7,-0.4,-0.3,0.9,1       
    REAL    only in ours      OBST POOL XB 0.6,0.7,-0.3,-0.2,0.9,1       
    REAL    only in ours      OBST POOL XB 0.6,0.7,-0.2,-0.1,0.9,1       
    REAL    only in ours      OBST POOL XB 0.6,0.7,-0.1,0,0.9,1          
    REAL    only in ours      OBST POOL XB 0.6,0.7,0,0.1,0.9,1           
    REAL    only in ours      OBST POOL XB 0.6,0.7,0.1,0.2,0.9,1         
    REAL    only in ours      OBST POOL XB 0.6,0.7,0.2,0.3,0.9,1         
    REAL    only in ours      OBST POOL XB 0.6,0.7,0.3,0.4,0.9,1         
    REAL    only in ours      OBST POOL XB 0.6,0.7,0.4,0.5,0.9,1         
    REAL    only in ours      OBST STEEL SHEET XB 0.6,0.7,0.5,0.6,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.7,0.8,-0.5,-0.4,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.7,0.8,-0.4,-0.3,0.9,1.1 
    REAL    only in ours      OBST POOL XB 0.7,0.8,-0.3,-0.2,0.9,1       
    REAL    only in ours      OBST POOL XB 0.7,0.8,-0.2,-0.1,0.9,1       
    REAL    only in ours      OBST POOL XB 0.7,0.8,-0.1,0,0.9,1          
    REAL    only in ours      OBST POOL XB 0.7,0.8,0,0.1,0.9,1           
    REAL    only in ours      OBST POOL XB 0.7,0.8,0.1,0.2,0.9,1         
    REAL    only in ours      OBST POOL XB 0.7,0.8,0.2,0.3,0.9,1         
    REAL    only in ours      OBST STEEL SHEET XB 0.7,0.8,0.3,0.4,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.7,0.8,0.4,0.5,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.8,0.9,-0.3,-0.2,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.8,0.9,-0.2,-0.1,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.8,0.9,-0.1,0,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.8,0.9,0,0.1,0.9,1.1  
    REAL    only in ours      OBST STEEL SHEET XB 0.8,0.9,0.1,0.2,0.9,1.1 
    REAL    only in ours      OBST STEEL SHEET XB 0.8,0.9,0.2,0.3,0.9,1.1 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=FUEL
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## acetone_1_m.fds  -  51 real, 15 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=40,40,60
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.8,0,-0.8,0,0,0.8 ours=-2,2,-2,2,0,6
    REAL    differs           TIME                                       T_END: ref=400 ours=120
    REAL    reference only    TIME                                       WALL_INCREMENT=1
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    ours only         REAC#1 ACETONE                             C=3
    REAL    reference only    REAC#1 ACETONE                             FYI=ACETONE C_3 H_6 O_1
    REAL    ours only         REAC#1 ACETONE                             H=6
    REAL    ours only         REAC#1 ACETONE                             HEAT_OF_COMBUSTION=28555
    REAL    ours only         REAC#1 ACETONE                             O=1
    REAL    ours only         REAC#1 ACETONE                             RADIATIVE_FRACTION=0.27
    REAL    only in reference MATL ACETONE LIQUID                        
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=20 ours=50
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=ACETONE LIQUID ours=ACETONE
    REAL    differs           SURF POOL                                  RAMP_EF: ref=FLUX ours=IGN
    REAL    differs           SURF STEEL SHEET                           BACKING: ref=EXPOSED ours=VOID
    REAL    differs           SURF STEEL SHEET                           COLOR: ref=BLACK ours=GRAY
    REAL    differs           SURF STEEL SHEET                           THICKNESS: ref=0.003 ours=0.1
    REAL    only in reference OBST POOL XB -0.5,0.5,-0.5,0.5,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.5,-0.5,-0.5,0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.5,0.5,-0.5,0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.5,0.5,-0.5,-0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.5,0.5,0.5,0.5,0,0.1 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=RADIATION LOSS 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference DEVC QDOT                                  
    REAL    only in reference DEVC MDOT_IDEAL                            
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL ACETONE                               
    REAL    only in ours      OBST POOL XB -0.5,0.5,-0.5,0.5,0,0.1       
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ACETONE                             EPUMO2=13100
    benign  ours only         REAC#1 ACETONE                             ID=FUEL
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL SHEET                           GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## benzene_1_m.fds  -  51 real, 15 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=40,40,60
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.8,0,-0.8,0,0,0.8 ours=-2,2,-2,2,0,6
    REAL    differs           TIME                                       T_END: ref=400 ours=120
    REAL    reference only    TIME                                       WALL_INCREMENT=1
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    ours only         REAC#1 BENZENE                             C=6
    REAL    reference only    REAC#1 BENZENE                             FYI=BENZENE C_6 H_6
    REAL    ours only         REAC#1 BENZENE                             H=6
    REAL    ours only         REAC#1 BENZENE                             HEAT_OF_COMBUSTION=33823
    REAL    ours only         REAC#1 BENZENE                             O=0
    REAL    ours only         REAC#1 BENZENE                             RADIATIVE_FRACTION=0.6
    REAL    only in reference MATL BENZENE LIQUID                        
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=20 ours=50
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=BENZENE LIQUID ours=BENZENE
    REAL    differs           SURF POOL                                  RAMP_EF: ref=FLUX ours=IGN
    REAL    differs           SURF STEEL SHEET                           BACKING: ref=EXPOSED ours=VOID
    REAL    differs           SURF STEEL SHEET                           COLOR: ref=BLACK ours=GRAY
    REAL    differs           SURF STEEL SHEET                           THICKNESS: ref=0.003 ours=0.1
    REAL    only in reference OBST POOL XB -0.5,0.5,-0.5,0.5,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.5,-0.5,-0.5,0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.5,0.5,-0.5,0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.5,0.5,-0.5,-0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.5,0.5,0.5,0.5,0,0.1 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=RADIATION LOSS 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference DEVC QDOT                                  
    REAL    only in reference DEVC MDOT_IDEAL                            
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL BENZENE                               
    REAL    only in ours      OBST POOL XB -0.5,0.5,-0.5,0.5,0,0.1       
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 BENZENE                             EPUMO2=13100
    benign  ours only         REAC#1 BENZENE                             ID=FUEL
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL SHEET                           GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## butane_1_m.fds  -  52 real, 15 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=40,40,60
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.8,0,-0.8,0,0,0.8 ours=-2,2,-2,2,0,6
    REAL    differs           TIME                                       T_END: ref=400 ours=120
    REAL    reference only    TIME                                       WALL_INCREMENT=1
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    ours only         REAC#1 BUTANE                              C=4
    REAL    reference only    REAC#1 BUTANE                              FYI=BUTANE  C_4 H_10
    REAL    ours only         REAC#1 BUTANE                              H=10
    REAL    ours only         REAC#1 BUTANE                              HEAT_OF_COMBUSTION=44680
    REAL    ours only         REAC#1 BUTANE                              O=0
    REAL    ours only         REAC#1 BUTANE                              RADIATIVE_FRACTION=0.31
    REAL    only in reference MATL BUTANE LIQUID                         
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=20 ours=50
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=BUTANE LIQUID ours=BUTANE
    REAL    differs           SURF POOL                                  RAMP_EF: ref=FLUX ours=IGN
    REAL    reference only    SURF POOL                                  TMP_INNER=-10
    REAL    differs           SURF STEEL SHEET                           BACKING: ref=EXPOSED ours=VOID
    REAL    differs           SURF STEEL SHEET                           COLOR: ref=BLACK ours=GRAY
    REAL    differs           SURF STEEL SHEET                           THICKNESS: ref=0.003 ours=0.1
    REAL    only in reference OBST POOL XB -0.5,0.5,-0.5,0.5,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.5,-0.5,-0.5,0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.5,0.5,-0.5,0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.5,0.5,-0.5,-0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.5,0.5,0.5,0.5,0,0.1 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=RADIATION LOSS 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference DEVC QDOT                                  
    REAL    only in reference DEVC MDOT_IDEAL                            
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL BUTANE                                
    REAL    only in ours      OBST POOL XB -0.5,0.5,-0.5,0.5,0,0.1       
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 BUTANE                              EPUMO2=13100
    benign  ours only         REAC#1 BUTANE                              ID=FUEL
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL SHEET                           GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## ethanol_1_m.fds  -  51 real, 15 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=40,40,60
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.8,0,-0.8,0,0,0.8 ours=-2,2,-2,2,0,6
    REAL    differs           TIME                                       T_END: ref=400 ours=120
    REAL    reference only    TIME                                       WALL_INCREMENT=1
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    ours only         REAC#1 ETHANOL                             C=2
    REAL    reference only    REAC#1 ETHANOL                             FYI=ETHANOL C_2 H_6 O_1
    REAL    ours only         REAC#1 ETHANOL                             H=6
    REAL    ours only         REAC#1 ETHANOL                             HEAT_OF_COMBUSTION=27474
    REAL    ours only         REAC#1 ETHANOL                             O=1
    REAL    ours only         REAC#1 ETHANOL                             RADIATIVE_FRACTION=0.25
    REAL    only in reference MATL ETHANOL LIQUID                        
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=20 ours=50
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=ETHANOL LIQUID ours=ETHANOL
    REAL    differs           SURF POOL                                  RAMP_EF: ref=FLUX ours=IGN
    REAL    differs           SURF STEEL SHEET                           BACKING: ref=EXPOSED ours=VOID
    REAL    differs           SURF STEEL SHEET                           COLOR: ref=BLACK ours=GRAY
    REAL    differs           SURF STEEL SHEET                           THICKNESS: ref=0.003 ours=0.1
    REAL    only in reference OBST POOL XB -0.5,0.5,-0.5,0.5,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.5,-0.5,-0.5,0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.5,0.5,-0.5,0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.5,0.5,-0.5,-0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.5,0.5,0.5,0.5,0,0.1 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=RADIATION LOSS 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference DEVC QDOT                                  
    REAL    only in reference DEVC MDOT_IDEAL                            
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL ETHANOL                               
    REAL    only in ours      OBST POOL XB -0.5,0.5,-0.5,0.5,0,0.1       
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ETHANOL                             EPUMO2=13100
    benign  ours only         REAC#1 ETHANOL                             ID=FUEL
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL SHEET                           GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## heptane_1_m.fds  -  51 real, 15 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=40,40,60
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.8,0,-0.8,0,0,0.8 ours=-2,2,-2,2,0,6
    REAL    differs           TIME                                       T_END: ref=400 ours=120
    REAL    reference only    TIME                                       WALL_INCREMENT=1
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    ours only         REAC#1 N-HEPTANE                           C=7
    REAL    reference only    REAC#1 N-HEPTANE                           FYI=HEPTANE C_7 H_16
    REAL    ours only         REAC#1 N-HEPTANE                           H=16
    REAL    ours only         REAC#1 N-HEPTANE                           HEAT_OF_COMBUSTION=43580
    REAL    ours only         REAC#1 N-HEPTANE                           O=0
    REAL    ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.33
    REAL    only in reference MATL N-HEPTANE LIQUID                      
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=20 ours=50
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=N-HEPTANE LIQUID ours=N-HEPTANE
    REAL    differs           SURF POOL                                  RAMP_EF: ref=FLUX ours=IGN
    REAL    differs           SURF STEEL SHEET                           BACKING: ref=EXPOSED ours=VOID
    REAL    differs           SURF STEEL SHEET                           COLOR: ref=BLACK ours=GRAY
    REAL    differs           SURF STEEL SHEET                           THICKNESS: ref=0.003 ours=0.1
    REAL    only in reference OBST POOL XB -0.5,0.5,-0.5,0.5,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.5,-0.5,-0.5,0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.5,0.5,-0.5,0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.5,0.5,-0.5,-0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.5,0.5,0.5,0.5,0,0.1 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=RADIATION LOSS 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference DEVC QDOT                                  
    REAL    only in reference DEVC MDOT_IDEAL                            
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      OBST POOL XB -0.5,0.5,-0.5,0.5,0,0.1       
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=FUEL
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL SHEET                           GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## methanol_1_m.fds  -  51 real, 15 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=40,40,60
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.8,0,-0.8,0,0,0.8 ours=-2,2,-2,2,0,6
    REAL    differs           TIME                                       T_END: ref=400 ours=120
    REAL    reference only    TIME                                       WALL_INCREMENT=1
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    ours only         REAC#1 METHANOL                            C=1
    REAL    reference only    REAC#1 METHANOL                            FYI=METHANOL C_1 H_4 O_1
    REAL    ours only         REAC#1 METHANOL                            H=4
    REAL    ours only         REAC#1 METHANOL                            HEAT_OF_COMBUSTION=20934
    REAL    ours only         REAC#1 METHANOL                            O=1
    REAL    ours only         REAC#1 METHANOL                            RADIATIVE_FRACTION=0.16
    REAL    only in reference MATL METHANOL LIQUID                       
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=20 ours=50
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=METHANOL LIQUID ours=METHANOL
    REAL    differs           SURF POOL                                  RAMP_EF: ref=FLUX ours=IGN
    REAL    differs           SURF STEEL SHEET                           BACKING: ref=EXPOSED ours=VOID
    REAL    differs           SURF STEEL SHEET                           COLOR: ref=BLACK ours=GRAY
    REAL    differs           SURF STEEL SHEET                           THICKNESS: ref=0.003 ours=0.1
    REAL    only in reference OBST POOL XB -0.5,0.5,-0.5,0.5,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.5,-0.5,-0.5,0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.5,0.5,-0.5,0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.5,0.5,-0.5,-0.5,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.5,0.5,0.5,0.5,0,0.1 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=RADIATION LOSS 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference DEVC QDOT                                  
    REAL    only in reference DEVC MDOT_IDEAL                            
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL METHANOL                              
    REAL    only in ours      OBST POOL XB -0.5,0.5,-0.5,0.5,0,0.1       
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=FUEL
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL SHEET                           GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       
