# FM_SNL: FireTwins-generated vs firemodels/fds Validation input files

## FM_SNL_01.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=11,13.4,5,7.4,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=800 ours=660
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    reference only    REAC#1 PROPYLENE                           FYI=PROPYLENE, C_3 H_6
    REAL    differs           REAC#1 PROPYLENE                           SOOT_YIELD: ref=0.02 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=806 ours=793.372
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 11.8,12.6,5.7,6.5,0,0.2     
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 11.735,12.645,5.645,6.555,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 11.735,12.645,5.645,6.555,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 PROPYLENE                           CO_YIELD=0
    benign  ours only         REAC#1 PROPYLENE                           EPUMO2=13100
    benign  ours only         REAC#1 PROPYLENE                           ID=PROPYLENE
    benign  ours only         REAC#1 PROPYLENE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_02.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=11,13.4,5,7.4,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=1210 ours=660
    REAL    differs           MISC                                       TMPA: ref=14 ours=20
    REAL    reference only    REAC#1 PROPYLENE                           FYI=PROPYLENE, C_3 H_6
    REAL    differs           REAC#1 PROPYLENE                           SOOT_YIELD: ref=0.02 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=806 ours=793.372
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 11.8,12.6,5.7,6.5,0,0.2     
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 11.735,12.645,5.645,6.555,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 11.735,12.645,5.645,6.555,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 PROPYLENE                           CO_YIELD=0
    benign  ours only         REAC#1 PROPYLENE                           EPUMO2=13100
    benign  ours only         REAC#1 PROPYLENE                           ID=PROPYLENE
    benign  ours only         REAC#1 PROPYLENE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_03.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=11,13.4,5,7.4,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=510 ours=660
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    reference only    REAC#1 PROPYLENE                           FYI=PROPYLENE, C_3 H_6
    REAL    differs           REAC#1 PROPYLENE                           SOOT_YIELD: ref=0.02 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=3124 ours=3075.09
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 11.8,12.6,5.7,6.5,0,0.2     
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 11.735,12.645,5.645,6.555,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 11.735,12.645,5.645,6.555,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 PROPYLENE                           CO_YIELD=0
    benign  ours only         REAC#1 PROPYLENE                           EPUMO2=13100
    benign  ours only         REAC#1 PROPYLENE                           ID=PROPYLENE
    benign  ours only         REAC#1 PROPYLENE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_04.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=11,13.4,5,7.4,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=1210 ours=660
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    reference only    REAC#1 PROPYLENE                           FYI=PROPYLENE, C_3 H_6
    REAL    differs           REAC#1 PROPYLENE                           SOOT_YIELD: ref=0.02 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=806 ours=793.372
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 11.8,12.6,5.7,6.5,0,0.2     
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 11.735,12.645,5.645,6.555,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 11.735,12.645,5.645,6.555,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 PROPYLENE                           CO_YIELD=0
    benign  ours only         REAC#1 PROPYLENE                           EPUMO2=13100
    benign  ours only         REAC#1 PROPYLENE                           ID=PROPYLENE
    benign  ours only         REAC#1 PROPYLENE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_05.fds  -  168 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=11,13.4,5,7.4,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=900 ours=660
    REAL    differs           MISC                                       TMPA: ref=19 ours=20
    REAL    reference only    REAC#1 PROPYLENE                           FYI=PROPYLENE, C_3 H_6
    REAL    differs           REAC#1 PROPYLENE                           SOOT_YIELD: ref=0.02 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=806 ours=793.372
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 11.8,12.6,5.7,6.5,0,0.2     
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in reference RAMP DUCTRAMP                              
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 11.735,12.645,5.645,6.555,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 11.735,12.645,5.645,6.555,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 PROPYLENE                           CO_YIELD=0
    benign  ours only         REAC#1 PROPYLENE                           EPUMO2=13100
    benign  ours only         REAC#1 PROPYLENE                           ID=PROPYLENE
    benign  ours only         REAC#1 PROPYLENE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_06.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=8,10.4,9.8,12.2,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=975 ours=660
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    reference only    REAC#1 N-HEPTANE                           FYI=HEPTANE, C_7 H_16
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.2 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=781 ours=768.772
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 8.75,9.55,11.4,12.2,0,0.2   
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 8.675,9.585,11.295,12.205,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 8.675,9.585,11.295,12.205,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 N-HEPTANE                           CO_YIELD=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=N-HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_07.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=11,13.4,5,7.4,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=900 ours=660
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    reference only    REAC#1 PROPYLENE                           FYI=PROPYLENE, C_3 H_6
    REAL    differs           REAC#1 PROPYLENE                           SOOT_YIELD: ref=0.02 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=806 ours=793.372
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 11.8,12.6,5.7,6.5,0,0.2     
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 11.735,12.645,5.645,6.555,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 11.735,12.645,5.645,6.555,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 PROPYLENE                           CO_YIELD=0
    benign  ours only         REAC#1 PROPYLENE                           EPUMO2=13100
    benign  ours only         REAC#1 PROPYLENE                           ID=PROPYLENE
    benign  ours only         REAC#1 PROPYLENE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_08.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=11,13.4,5,7.4,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=1080 ours=660
    REAL    differs           MISC                                       TMPA: ref=21 ours=20
    REAL    reference only    REAC#1 PROPYLENE                           FYI=PROPYLENE, C_3 H_6
    REAL    differs           REAC#1 PROPYLENE                           SOOT_YIELD: ref=0.02 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=1563 ours=1537.54
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 11.8,12.6,5.7,6.5,0,0.2     
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 11.735,12.645,5.645,6.555,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 11.735,12.645,5.645,6.555,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 PROPYLENE                           CO_YIELD=0
    benign  ours only         REAC#1 PROPYLENE                           EPUMO2=13100
    benign  ours only         REAC#1 PROPYLENE                           ID=PROPYLENE
    benign  ours only         REAC#1 PROPYLENE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_09.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=11,13.4,5,7.4,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=1080 ours=660
    REAL    differs           MISC                                       TMPA: ref=24 ours=20
    REAL    reference only    REAC#1 PROPYLENE                           FYI=PROPYLENE, C_3 H_6
    REAL    differs           REAC#1 PROPYLENE                           SOOT_YIELD: ref=0.02 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=1563 ours=1537.54
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 11.8,12.6,5.7,6.5,0,0.2     
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 11.735,12.645,5.645,6.555,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 11.735,12.645,5.645,6.555,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 PROPYLENE                           CO_YIELD=0
    benign  ours only         REAC#1 PROPYLENE                           EPUMO2=13100
    benign  ours only         REAC#1 PROPYLENE                           ID=PROPYLENE
    benign  ours only         REAC#1 PROPYLENE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_10.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=8,10.4,9.8,12.2,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=960 ours=660
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    REAC#1 N-HEPTANE                           FYI=HEPTANE, C_7 H_16
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.2 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=1560 ours=1537.54
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 8.75,9.55,11.4,12.2,0,0.2   
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 8.675,9.585,11.295,12.205,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 8.675,9.585,11.295,12.205,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 N-HEPTANE                           CO_YIELD=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=N-HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_11.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=8,10.4,9.8,12.2,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=1350 ours=660
    REAL    differs           MISC                                       TMPA: ref=16 ours=20
    REAL    reference only    REAC#1 METHANOL                            FYI=METHANOL, C H_4 O
    REAL    differs           REAC#1 METHANOL                            SOOT_YIELD: ref=0.02 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=780 ours=768.772
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 8.75,9.55,11.4,12.2,0,0.2   
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 8.675,9.585,11.295,12.205,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 8.675,9.585,11.295,12.205,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANOL                            CO_YIELD=0
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=METHANOL
    benign  ours only         REAC#1 METHANOL                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_12.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=8,10.4,9.8,12.2,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=930 ours=660
    REAL    differs           MISC                                       TMPA: ref=17 ours=20
    REAL    reference only    REAC#1 N-HEPTANE                           FYI=HEPTANE, C_7 H_16
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.2 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=3125 ours=3075.09
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 8.75,9.55,11.4,12.2,0,0.2   
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 8.675,9.585,11.295,12.205,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 8.675,9.585,11.295,12.205,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 N-HEPTANE                           CO_YIELD=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=N-HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_13.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=32,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=7.6,10.8,9.8,12.2,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=930 ours=660
    REAL    differs           MISC                                       TMPA: ref=21 ours=20
    REAL    reference only    REAC#1 N-HEPTANE                           FYI=HEPTANE, C_7 H_16
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.2 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=3125 ours=3075.09
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 8.75,9.55,11.4,12.2,0,0.2   
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 8.675,9.585,11.295,12.205,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 8.675,9.585,11.295,12.205,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 N-HEPTANE                           CO_YIELD=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=N-HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_14.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=8,10.4,9.8,12.2,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=1140 ours=660
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    reference only    REAC#1 METHANOL                            FYI=METHANOL, C H_4 O
    REAL    differs           REAC#1 METHANOL                            SOOT_YIELD: ref=0.02 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=780 ours=768.772
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 8.75,9.55,11.4,12.2,0,0.2   
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 8.675,9.585,11.295,12.205,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 8.675,9.585,11.295,12.205,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANOL                            CO_YIELD=0
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=METHANOL
    benign  ours only         REAC#1 METHANOL                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_15.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=8,10.4,9.8,12.2,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=1620 ours=660
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    REAC#1 N-HEPTANE                           FYI=HEPTANE, C_7 H_16
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.2 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=780 ours=1537.54
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 8.75,9.55,11.4,12.2,0,0.2   
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 8.675,9.585,11.295,12.205,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 8.675,9.585,11.295,12.205,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 N-HEPTANE                           CO_YIELD=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=N-HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_16.fds  -  166 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,26,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=15.8,18.2,9.6,12.2,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=1020 ours=660
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    REAC#1 N-HEPTANE                           FYI=HEPTANE, C_7 H_16
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.2 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=780 ours=768.772
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 17.4,18.2,11.4,12.2,0,0.2   
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 17.325,18.235,11.295,12.205,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 17.325,18.235,11.295,12.205,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 N-HEPTANE                           CO_YIELD=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=N-HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_17.fds  -  166 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=34,42,60 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=14.8,18.2,8,12.2,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=1680 ours=660
    REAL    differs           MISC                                       TMPA: ref=10 ours=20
    REAL    reference only    REAC#1 N-HEPTANE                           FYI=HEPTANE, C_7 H_16
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.2 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=780 ours=768.772
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference OBST BURNER XB 17.4,18.2,11.4,12.2,0,0.2   
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 17.325,18.235,11.295,12.205,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 17.325,18.235,11.295,12.205,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 N-HEPTANE                           CO_YIELD=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=N-HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_21.fds  -  173 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,48,64 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=8,10.4,4,8.8,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=1800 ours=1260
    REAL    differs           MISC                                       TMPA: ref=14 ours=20
    REAL    reference only    REAC#1 PROPYLENE                           FYI=PROPYLENE, C_3 H_6
    REAL    differs           REAC#1 PROPYLENE                           SOOT_YIELD: ref=0.02 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=734 ours=768.772
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference OBST BURNER XB 8.7,9.5,7.4,8.2,0,0.2       
    REAL    only in reference OBST STEEL SHEET XB 8.5,9.7,8.6,8.6,0,2.4  
    REAL    only in reference OBST STEEL SHEET XB 8.5,8.5,6.8,8.6,0,2.4  
    REAL    only in reference OBST STEEL SHEET XB 9.7,9.7,6.8,8.6,0,2.4  
    REAL    only in reference OBST STEEL SHEET XB 8.5,9.7,6.8,8.6,2.4,2.4 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 11.735,12.645,5.645,6.555,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 11.735,12.645,5.645,6.555,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 PROPYLENE                           CO_YIELD=0
    benign  ours only         REAC#1 PROPYLENE                           EPUMO2=13100
    benign  ours only         REAC#1 PROPYLENE                           ID=PROPYLENE
    benign  ours only         REAC#1 PROPYLENE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## FM_SNL_22.fds  -  173 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,48,64 ours=92,61,30
    REAL    differs           MESH#1                                     XB: ref=8,10.4,4,8.8,0,6.1 ours=0,18.3,0,12.2,0,6.1
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    differs           TIME                                       T_END: ref=1440 ours=1260
    REAL    differs           MISC                                       TMPA: ref=14 ours=20
    REAL    reference only    REAC#1 PROPYLENE                           FYI=PROPYLENE, C_3 H_6
    REAL    differs           REAC#1 PROPYLENE                           SOOT_YIELD: ref=0.02 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=1468 ours=1537.54
    REAL    reference only    SURF BURNER                                RAMP_Q=FIRE
    REAL    ours only         SURF BURNER                                TAU_Q=-240
    REAL    only in reference MATL MARINITE                              
    REAL    only in reference SURF WALL BOARD                            
    REAL    only in reference SURF DUCT                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference OBST BURNER XB 8.7,9.5,7.4,8.2,0,0.2       
    REAL    only in reference OBST STEEL SHEET XB 8.5,9.7,8.6,8.6,0,2.4  
    REAL    only in reference OBST STEEL SHEET XB 8.5,8.5,6.8,8.6,0,2.4  
    REAL    only in reference OBST STEEL SHEET XB 9.7,9.7,6.8,8.6,0,2.4  
    REAL    only in reference OBST STEEL SHEET XB 8.5,9.7,6.8,8.6,2.4,2.4 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,2.8,3.4,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 2.8,3.4,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 8.9,9.5,8.9,9.5,4.6,4.6 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.9,6.1 
    REAL    only in reference OBST WALL BOARD XB 15,15.6,8.9,9.5,4.6,4.6 
    REAL    only in reference VENT OPEN XB 0,0.6,5.2,7,6.1,6.1           
    REAL    only in reference SLCF PBY=6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC SECTOR3 CH11                          
    REAL    only in reference DEVC SECTOR3 CH12                          
    REAL    only in reference DEVC SECTOR3 CH13                          
    REAL    only in reference DEVC SECTOR3 CH14                          
    REAL    only in reference DEVC SECTOR3 CH15                          
    REAL    only in reference DEVC SECTOR2 CH6                           
    REAL    only in reference DEVC SECTOR2 CH7                           
    REAL    only in reference DEVC SECTOR2 CH8                           
    REAL    only in reference DEVC SECTOR2 CH9                           
    REAL    only in reference DEVC SECTOR2 CH10                          
    REAL    only in reference DEVC SECTOR1 CH1                           
    REAL    only in reference DEVC SECTOR1 CH2                           
    REAL    only in reference DEVC SECTOR1 CH3                           
    REAL    only in reference DEVC SECTOR1 CH4                           
    REAL    only in reference DEVC SECTOR1 CH5                           
    REAL    only in reference DEVC STATION1 CH16                         
    REAL    only in reference DEVC STATION1 CH41                         
    REAL    only in reference DEVC STATION1 CH42                         
    REAL    only in reference DEVC STATION1 CH43                         
    REAL    only in reference DEVC STATION1 CH44                         
    REAL    only in reference DEVC STATION2 CH17                         
    REAL    only in reference DEVC STATION2 CH45                         
    REAL    only in reference DEVC STATION2 CH46                         
    REAL    only in reference DEVC STATION2 CH47                         
    REAL    only in reference DEVC STATION2 CH48                         
    REAL    only in reference DEVC STATION3 CH18                         
    REAL    only in reference DEVC STATION3 CH49                         
    REAL    only in reference DEVC STATION3 CH50                         
    REAL    only in reference DEVC STATION3 CH51                         
    REAL    only in reference DEVC STATION3 CH52                         
    REAL    only in reference DEVC STATION4 CH19                         
    REAL    only in reference DEVC STATION4 CH53                         
    REAL    only in reference DEVC STATION4 CH54                         
    REAL    only in reference DEVC STATION4 CH55                         
    REAL    only in reference DEVC STATION4 CH56                         
    REAL    only in reference DEVC STATION5 CH20                         
    REAL    only in reference DEVC STATION5 CH57                         
    REAL    only in reference DEVC STATION5 CH58                         
    REAL    only in reference DEVC STATION5 CH59                         
    REAL    only in reference DEVC STATION5 CH60                         
    REAL    only in reference DEVC STATION6 CH21                         
    REAL    only in reference DEVC STATION6 CH61                         
    REAL    only in reference DEVC STATION6 CH62                         
    REAL    only in reference DEVC STATION6 CH63                         
    REAL    only in reference DEVC STATION6 CH64                         
    REAL    only in reference DEVC STATION7 CH22                         
    REAL    only in reference DEVC STATION7 CH65                         
    REAL    only in reference DEVC STATION7 CH66                         
    REAL    only in reference DEVC STATION7 CH67                         
    REAL    only in reference DEVC STATION7 CH68                         
    REAL    only in reference DEVC STATION8 CH23                         
    REAL    only in reference DEVC STATION8 CH69                         
    REAL    only in reference DEVC STATION8 CH70                         
    REAL    only in reference DEVC STATION8 CH71                         
    REAL    only in reference DEVC STATION8 CH72                         
    REAL    only in reference DEVC STATION9 CH24                         
    REAL    only in reference DEVC STATION9 CH73                         
    REAL    only in reference DEVC STATION9 CH74                         
    REAL    only in reference DEVC STATION9 CH75                         
    REAL    only in reference DEVC STATION9 CH76                         
    REAL    only in reference DEVC STATION10 CH25                        
    REAL    only in reference DEVC STATION10 CH77                        
    REAL    only in reference DEVC STATION10 CH78                        
    REAL    only in reference DEVC STATION10 CH79                        
    REAL    only in reference DEVC STATION10 CH80                        
    REAL    only in reference DEVC STATION11 CH26                        
    REAL    only in reference DEVC STATION12 CH27                        
    REAL    only in reference DEVC STATION13 CH28                        
    REAL    only in reference DEVC STATION14 CH29                        
    REAL    only in reference DEVC STATION15 CH30                        
    REAL    only in reference DEVC STATION16 CH31                        
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF SUPPLY                                
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 11.735,12.645,5.645,6.555,0,0.3 
    REAL    only in ours      OBST WALL XB 2.45,3.05,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,2.45,3.05,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,2.45,3.05,4.9,6.1 
    REAL    only in ours      OBST WALL XB 2.45,3.05,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 8.54,9.14,8.54,9.14,4.9,6.1   
    REAL    only in ours      OBST WALL XB 14.63,15.23,8.54,9.14,4.9,6.1 
    REAL    only in ours      VENT BURNER XB 11.735,12.645,5.645,6.555,0.3,0.3 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,2.45,3.05,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 2.45,3.05,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 8.54,9.14,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT SUPPLY XB 14.63,15.23,8.54,9.14,4.9,4.9 
    REAL    only in ours      VENT EXHAUST XB 0.2,1,5.2,7,6.1,6.1        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_1_11                               
    REAL    only in ours      DEVC TC_1_12                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_2_11                               
    REAL    only in ours      DEVC TC_2_12                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      DEVC TC_3_11                               
    REAL    only in ours      DEVC TC_3_12                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 PROPYLENE                           CO_YIELD=0
    benign  ours only         REAC#1 PROPYLENE                           EPUMO2=13100
    benign  ours only         REAC#1 PROPYLENE                           ID=PROPYLENE
    benign  ours only         REAC#1 PROPYLENE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       
