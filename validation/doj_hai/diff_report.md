# DoJ_HAI_Pool_Fires: FireTwins-generated vs firemodels/fds Validation input files

## DSF1.fds  -  96 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF1_3CM ours=DSF1
    REAL    differs           TIME                                       T_END: ref=120 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.001 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.051 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.051 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.051 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.051 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF10.fds  -  96 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF10_3CM ours=DSF10
    REAL    differs           TIME                                       T_END: ref=300 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.005 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.055 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.055 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.055 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.055 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF11.fds  -  95 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF11_3CM ours=DSF11
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.01 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.06 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.06 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.06 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.06 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF12.fds  -  96 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF12_3CM ours=DSF12
    REAL    differs           TIME                                       T_END: ref=900 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.02 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.07 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.07 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.07 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.07 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF13.fds  -  99 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF13_3CM ours=DSF13
    REAL    differs           TIME                                       T_END: ref=120 ours=600
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.001 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.051 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.051 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.051 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.051 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF14.fds  -  99 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF14_3CM ours=DSF14
    REAL    differs           TIME                                       T_END: ref=120 ours=600
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.005 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.055 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.055 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.055 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.055 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF15.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF15_3CM ours=DSF15
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.01 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.06 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.06 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.06 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.06 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF16.fds  -  99 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF16_3CM ours=DSF16
    REAL    differs           TIME                                       T_END: ref=900 ours=600
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.02 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.07 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.07 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.07 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.07 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF17.fds  -  96 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF17_3CM ours=DSF17
    REAL    differs           TIME                                       T_END: ref=120 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.6,0.6,-0.6,0.6,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.6,-0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.6,0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,-0.6,-0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,0.6,0.6,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=25,25,30 ours=88,88,140
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.75,0,-0.75,0,0,0.9 ours=-1.342,1.342,-1.342,1.342,0,4.16
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.61,0.61,-0.61,0.61,0,0.001 
    REAL    only in ours      OBST PAN XB -0.61,-0.61,-0.61,0.61,0,0.051 
    REAL    only in ours      OBST PAN XB 0.61,0.61,-0.61,0.61,0,0.051   
    REAL    only in ours      OBST PAN XB -0.61,0.61,-0.61,-0.61,0,0.051 
    REAL    only in ours      OBST PAN XB -0.61,0.61,0.61,0.61,0,0.051   
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF18.fds  -  96 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF18_3CM ours=DSF18
    REAL    differs           TIME                                       T_END: ref=300 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.6,0.6,-0.6,0.6,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.6,-0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.6,0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,-0.6,-0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,0.6,0.6,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=25,25,30 ours=88,88,140
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.75,0,-0.75,0,0,0.9 ours=-1.342,1.342,-1.342,1.342,0,4.16
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.61,0.61,-0.61,0.61,0,0.002 
    REAL    only in ours      OBST PAN XB -0.61,-0.61,-0.61,0.61,0,0.052 
    REAL    only in ours      OBST PAN XB 0.61,0.61,-0.61,0.61,0,0.052   
    REAL    only in ours      OBST PAN XB -0.61,0.61,-0.61,-0.61,0,0.052 
    REAL    only in ours      OBST PAN XB -0.61,0.61,0.61,0.61,0,0.052   
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF19.fds  -  96 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF19_3CM ours=DSF19
    REAL    differs           TIME                                       T_END: ref=300 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.6,0.6,-0.6,0.6,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.6,-0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.6,0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,-0.6,-0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,0.6,0.6,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=25,25,30 ours=88,88,140
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.75,0,-0.75,0,0,0.9 ours=-1.342,1.342,-1.342,1.342,0,4.16
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.61,0.61,-0.61,0.61,0,0.003 
    REAL    only in ours      OBST PAN XB -0.61,-0.61,-0.61,0.61,0,0.053 
    REAL    only in ours      OBST PAN XB 0.61,0.61,-0.61,0.61,0,0.053   
    REAL    only in ours      OBST PAN XB -0.61,0.61,-0.61,-0.61,0,0.053 
    REAL    only in ours      OBST PAN XB -0.61,0.61,0.61,0.61,0,0.053   
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF2.fds  -  96 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF2_3CM ours=DSF2
    REAL    differs           TIME                                       T_END: ref=300 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.005 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.055 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.055 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.055 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.055 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF20.fds  -  96 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF20_3CM ours=DSF20
    REAL    differs           TIME                                       T_END: ref=400 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.6,0.6,-0.6,0.6,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.6,-0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.6,0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,-0.6,-0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,0.6,0.6,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=25,25,30 ours=88,88,140
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.75,0,-0.75,0,0,0.9 ours=-1.342,1.342,-1.342,1.342,0,4.16
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.61,0.61,-0.61,0.61,0,0.004 
    REAL    only in ours      OBST PAN XB -0.61,-0.61,-0.61,0.61,0,0.054 
    REAL    only in ours      OBST PAN XB 0.61,0.61,-0.61,0.61,0,0.054   
    REAL    only in ours      OBST PAN XB -0.61,0.61,-0.61,-0.61,0,0.054 
    REAL    only in ours      OBST PAN XB -0.61,0.61,0.61,0.61,0,0.054   
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF21.fds  -  96 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF21_3CM ours=DSF21
    REAL    differs           TIME                                       T_END: ref=400 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.6,0.6,-0.6,0.6,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.6,-0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.6,0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,-0.6,-0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,0.6,0.6,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=25,25,30 ours=88,88,140
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.75,0,-0.75,0,0,0.9 ours=-1.342,1.342,-1.342,1.342,0,4.16
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.61,0.61,-0.61,0.61,0,0.005 
    REAL    only in ours      OBST PAN XB -0.61,-0.61,-0.61,0.61,0,0.055 
    REAL    only in ours      OBST PAN XB 0.61,0.61,-0.61,0.61,0,0.055   
    REAL    only in ours      OBST PAN XB -0.61,0.61,-0.61,-0.61,0,0.055 
    REAL    only in ours      OBST PAN XB -0.61,0.61,0.61,0.61,0,0.055   
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF22.fds  -  96 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF22_3CM ours=DSF22
    REAL    differs           TIME                                       T_END: ref=900 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.6,0.6,-0.6,0.6,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.6,-0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.6,0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,-0.6,-0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,0.6,0.6,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=25,25,30 ours=88,88,140
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.75,0,-0.75,0,0,0.9 ours=-1.342,1.342,-1.342,1.342,0,4.16
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.61,0.61,-0.61,0.61,0,0.02  
    REAL    only in ours      OBST PAN XB -0.61,-0.61,-0.61,0.61,0,0.07  
    REAL    only in ours      OBST PAN XB 0.61,0.61,-0.61,0.61,0,0.07    
    REAL    only in ours      OBST PAN XB -0.61,0.61,-0.61,-0.61,0,0.07  
    REAL    only in ours      OBST PAN XB -0.61,0.61,0.61,0.61,0,0.07    
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF25.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF25_3CM ours=DSF25
    REAL    differs           TIME                                       T_END: ref=120 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.001,0.05 ours=0.001,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.001 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.051 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.051 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.051 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.051 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF26.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF26_3CM ours=DSF26
    REAL    differs           TIME                                       T_END: ref=300 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.005,0.05 ours=0.005,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.005 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.055 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.055 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.055 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.055 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF27.fds  -  97 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF27_3CM ours=DSF27
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.01,0.05 ours=0.01,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.01 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.06 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.06 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.06 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.06 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF28.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF28_3CM ours=DSF28
    REAL    differs           TIME                                       T_END: ref=900 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.02,0.05 ours=0.02,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.02 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.07 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.07 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.07 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.07 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF29.fds  -  101 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF29_3CM ours=DSF29
    REAL    differs           TIME                                       T_END: ref=120 ours=600
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.001,0.05 ours=0.001,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.001 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.051 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.051 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.051 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.051 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF3.fds  -  95 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF3_3CM ours=DSF3
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.01 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.06 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.06 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.06 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.06 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF30.fds  -  101 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF30_3CM ours=DSF30
    REAL    differs           TIME                                       T_END: ref=300 ours=600
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.005,0.05 ours=0.005,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.005 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.055 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.055 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.055 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.055 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF31.fds  -  100 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF31_3CM ours=DSF31
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.01,0.05 ours=0.01,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.01 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.06 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.06 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.06 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.06 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF32.fds  -  101 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF32_3CM ours=DSF32
    REAL    differs           TIME                                       T_END: ref=900 ours=600
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.02,0.05 ours=0.02,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.02 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.07 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.07 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.07 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.07 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF33.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF33_3CM ours=DSF33
    REAL    differs           TIME                                       T_END: ref=120 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.001,0.05 ours=0.001,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.001 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.051 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.051 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.051 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.051 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF34.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF34_3CM ours=DSF34
    REAL    differs           TIME                                       T_END: ref=300 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.005,0.05 ours=0.005,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.005 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.055 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.055 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.055 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.055 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF35.fds  -  97 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF35_3CM ours=DSF35
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.01,0.05 ours=0.01,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.01 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.06 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.06 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.06 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.06 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF36.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF36_3CM ours=DSF36
    REAL    differs           TIME                                       T_END: ref=900 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.02,0.05 ours=0.02,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.02 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.07 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.07 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.07 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.07 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF37.fds  -  101 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF37_3CM ours=DSF37
    REAL    differs           TIME                                       T_END: ref=120 ours=600
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.001,0.05 ours=0.001,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.001 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.051 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.051 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.051 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.051 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF38.fds  -  101 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF38_3CM ours=DSF38
    REAL    differs           TIME                                       T_END: ref=300 ours=600
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.005,0.05 ours=0.005,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.005 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.055 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.055 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.055 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.055 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF39.fds  -  100 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF39_3CM ours=DSF39
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.01,0.05 ours=0.01,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.01 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.06 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.06 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.06 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.06 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF4.fds  -  96 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF4_3CM ours=DSF4
    REAL    differs           TIME                                       T_END: ref=900 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.02 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.07 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.07 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.07 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.07 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF40.fds  -  109 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF40_3CM ours=DSF40
    REAL    differs           TIME                                       T_END: ref=900 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=ISO-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=ISO-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,5): ref=BENZENE ours=ISO-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=TOLUENE ours=N-UNDECANE
    REAL    ours only         SURF POOL                                  MATL_ID(1,7)=CIS-DECALIN
    REAL    differs           SURF POOL                                  MATL_ID(2,1): ref=CONCRETE ours=VINYL
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    differs           SURF POOL                                  MATL_MASS_FRACTION(1,1): ref=0.521 ours=0.04
    REAL    differs           SURF POOL                                  MATL_MASS_FRACTION(1,2): ref=0.054 ours=0.19
    REAL    differs           SURF POOL                                  MATL_MASS_FRACTION(1,3): ref=0.063 ours=0.12
    REAL    differs           SURF POOL                                  MATL_MASS_FRACTION(1,4): ref=0.023 ours=0.15
    REAL    differs           SURF POOL                                  MATL_MASS_FRACTION(1,5): ref=0.2 ours=0.11
    REAL    differs           SURF POOL                                  MATL_MASS_FRACTION(1,6): ref=0.139 ours=0.09
    REAL    ours only         SURF POOL                                  MATL_MASS_FRACTION(1,7)=0.3
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.02,0.05 ours=0.02,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.02 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.07 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.07 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.07 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.07 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF41.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF41_3CM ours=DSF41
    REAL    differs           TIME                                       T_END: ref=120 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.001,0.05 ours=0.001,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.6,0.6,-0.6,0.6,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.6,-0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.6,0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,-0.6,-0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,0.6,0.6,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=25,25,30 ours=88,88,140
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.75,0,-0.75,0,0,0.9 ours=-1.342,1.342,-1.342,1.342,0,4.16
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.61,0.61,-0.61,0.61,0,0.001 
    REAL    only in ours      OBST PAN XB -0.61,-0.61,-0.61,0.61,0,0.051 
    REAL    only in ours      OBST PAN XB 0.61,0.61,-0.61,0.61,0,0.051   
    REAL    only in ours      OBST PAN XB -0.61,0.61,-0.61,-0.61,0,0.051 
    REAL    only in ours      OBST PAN XB -0.61,0.61,0.61,0.61,0,0.051   
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF42.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF42_3CM ours=DSF42
    REAL    differs           TIME                                       T_END: ref=180 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.002,0.05 ours=0.002,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.6,0.6,-0.6,0.6,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.6,-0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.6,0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,-0.6,-0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,0.6,0.6,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=25,25,30 ours=88,88,140
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.75,0,-0.75,0,0,0.9 ours=-1.342,1.342,-1.342,1.342,0,4.16
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.61,0.61,-0.61,0.61,0,0.002 
    REAL    only in ours      OBST PAN XB -0.61,-0.61,-0.61,0.61,0,0.052 
    REAL    only in ours      OBST PAN XB 0.61,0.61,-0.61,0.61,0,0.052   
    REAL    only in ours      OBST PAN XB -0.61,0.61,-0.61,-0.61,0,0.052 
    REAL    only in ours      OBST PAN XB -0.61,0.61,0.61,0.61,0,0.052   
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF43.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF43_3CM ours=DSF43
    REAL    differs           TIME                                       T_END: ref=250 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.003,0.05 ours=0.003,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.6,0.6,-0.6,0.6,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.6,-0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.6,0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,-0.6,-0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,0.6,0.6,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=25,25,30 ours=88,88,140
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.75,0,-0.75,0,0,0.9 ours=-1.342,1.342,-1.342,1.342,0,4.16
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.61,0.61,-0.61,0.61,0,0.003 
    REAL    only in ours      OBST PAN XB -0.61,-0.61,-0.61,0.61,0,0.053 
    REAL    only in ours      OBST PAN XB 0.61,0.61,-0.61,0.61,0,0.053   
    REAL    only in ours      OBST PAN XB -0.61,0.61,-0.61,-0.61,0,0.053 
    REAL    only in ours      OBST PAN XB -0.61,0.61,0.61,0.61,0,0.053   
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF44.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF44_3CM ours=DSF44
    REAL    differs           TIME                                       T_END: ref=300 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.004,0.05 ours=0.004,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.6,0.6,-0.6,0.6,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.6,-0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.6,0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,-0.6,-0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,0.6,0.6,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=25,25,30 ours=88,88,140
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.75,0,-0.75,0,0,0.9 ours=-1.342,1.342,-1.342,1.342,0,4.16
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.61,0.61,-0.61,0.61,0,0.004 
    REAL    only in ours      OBST PAN XB -0.61,-0.61,-0.61,0.61,0,0.054 
    REAL    only in ours      OBST PAN XB 0.61,0.61,-0.61,0.61,0,0.054   
    REAL    only in ours      OBST PAN XB -0.61,0.61,-0.61,-0.61,0,0.054 
    REAL    only in ours      OBST PAN XB -0.61,0.61,0.61,0.61,0,0.054   
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF45.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF45_3CM ours=DSF45
    REAL    differs           TIME                                       T_END: ref=300 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.005,0.05 ours=0.005,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.6,0.6,-0.6,0.6,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.6,-0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.6,0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,-0.6,-0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,0.6,0.6,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=25,25,30 ours=88,88,140
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.75,0,-0.75,0,0,0.9 ours=-1.342,1.342,-1.342,1.342,0,4.16
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.61,0.61,-0.61,0.61,0,0.005 
    REAL    only in ours      OBST PAN XB -0.61,-0.61,-0.61,0.61,0,0.055 
    REAL    only in ours      OBST PAN XB 0.61,0.61,-0.61,0.61,0,0.055   
    REAL    only in ours      OBST PAN XB -0.61,0.61,-0.61,-0.61,0,0.055 
    REAL    only in ours      OBST PAN XB -0.61,0.61,0.61,0.61,0,0.055   
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF46.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF46_3CM ours=DSF46
    REAL    differs           TIME                                       T_END: ref=500 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    ours only         SURF POOL                                  MATL_ID(3,1)=PLYWOOD
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.015,0.05 ours=0.015,0.0012,0.0147
    REAL    only in reference OBST POOL XB -0.6,0.6,-0.6,0.6,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.6,-0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.6,0.6,-0.6,0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,-0.6,-0.6,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.6,0.6,0.6,0.6,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=25,25,30 ours=88,88,140
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.75,0,-0.75,0,0,0.9 ours=-1.342,1.342,-1.342,1.342,0,4.16
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.61,0.61,-0.61,0.61,0,0.015 
    REAL    only in ours      OBST PAN XB -0.61,-0.61,-0.61,0.61,0,0.065 
    REAL    only in ours      OBST PAN XB 0.61,0.61,-0.61,0.61,0,0.065   
    REAL    only in ours      OBST PAN XB -0.61,0.61,-0.61,-0.61,0,0.065 
    REAL    only in ours      OBST PAN XB -0.61,0.61,0.61,0.61,0,0.065   
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF5.fds  -  99 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF5_3CM ours=DSF5
    REAL    differs           TIME                                       T_END: ref=120 ours=600
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.001 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.051 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.051 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.051 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.051 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF6.fds  -  99 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF6_3CM ours=DSF6
    REAL    differs           TIME                                       T_END: ref=300 ours=600
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.005 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.055 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.055 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.055 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.055 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF7.fds  -  98 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF7_3CM ours=DSF7
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.01 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.06 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.06 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.06 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.06 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF8.fds  -  99 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF8_3CM ours=DSF8
    REAL    differs           TIME                                       T_END: ref=900 ours=600
    REAL    differs           SURF POOL                                  EXTERNAL_FLUX: ref=40 ours=10
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=NONANE ours=N-NONANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,6): ref=UNDECANE ours=N-UNDECANE
    REAL    differs           SURF POOL                                  MATL_ID(1,7): ref=DECALIN ours=CIS-DECALIN
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.15,0.15,0,0.05  
    REAL    only in reference OBST STEEL SHEET XB -0.15,-0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.15,0.15,-0.15,0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,-0.15,-0.15,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.15,0.15,0.15,0.15,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=20,20,20 ours=52,52,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.3,0.3,-0.3,0.3,0,0.6 ours=-0.755,0.755,-0.755,0.755,0,1.43
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=40200
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_ISO-OCTANE                       
    REAL    only in reference DEVC MDOT_NONANE                           
    REAL    only in reference DEVC MDOT_ISO-NONANE                       
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_ISO-DECANE                       
    REAL    only in reference DEVC MDOT_UNDECANE                         
    REAL    only in reference DEVC MDOT_DECALIN                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference PROF#8                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    only in reference MATL BENZENE                               
    REAL    only in reference MATL OCTANE                                
    REAL    ours only         MATL ISO-OCTANE                            EMISSIVITY=1
    REAL    only in reference MATL NONANE                                
    REAL    ours only         MATL ISO-NONANE                            EMISSIVITY=1
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    ours only         MATL ISO-DECANE                            EMISSIVITY=1
    REAL    only in reference MATL DECALIN                               
    REAL    only in reference MATL TOLUENE                               
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-NONANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL N-UNDECANE                            
    REAL    only in ours      MATL CIS-DECALIN                           
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.155,0.155,-0.155,0.155,0,0.02 
    REAL    only in ours      OBST PAN XB -0.155,-0.155,-0.155,0.155,0,0.07 
    REAL    only in ours      OBST PAN XB 0.155,0.155,-0.155,0.155,0,0.07 
    REAL    only in ours      OBST PAN XB -0.155,0.155,-0.155,-0.155,0,0.07 
    REAL    only in ours      OBST PAN XB -0.155,0.155,0.155,0.155,0,0.07 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## DSF9.fds  -  96 real, 13 benign

    REAL    differs           HEAD                                       CHID: ref=DSF9_3CM ours=DSF9
    REAL    differs           TIME                                       T_END: ref=120 ours=600
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=HEXANE ours=N-HEXANE
    REAL    differs           SURF POOL                                  MATL_ID(1,2): ref=HEPTANE ours=N-HEPTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,3): ref=OCTANE ours=N-OCTANE
    REAL    differs           SURF POOL                                  MATL_ID(1,4): ref=DECANE ours=N-DECANE
    REAL    reference only    SURF POOL                                  RAMP_EF=FLUX
    REAL    only in reference OBST POOL XB -0.3,0.3,-0.3,0.3,0,0.05      
    REAL    only in reference OBST STEEL SHEET XB -0.3,-0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.3,0.3,-0.3,0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,-0.3,-0.3,0,0.1 
    REAL    only in reference OBST STEEL SHEET XB -0.3,0.3,0.3,0.3,0,0.1 
    REAL    differs           MESH#1                                     IJK: ref=30,30,30 ours=60,60,76
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.45,0.45,-0.45,0.45,0,0.9 ours=-0.905,0.905,-0.905,0.905,0,2.33
    REAL    only in reference MULT M1                                    
    REAL    ours only         REAC#1 N-HEXANE                            C=6
    REAL    ours only         REAC#1 N-HEXANE                            H=14
    REAL    reference only    REAC#1 N-HEXANE                            HEAT_OF_COMBUSTION=37600
    REAL    differs           REAC#1 N-HEXANE                            SOOT_YIELD: ref=0.038 ours=0.05
    REAL    only in reference DEVC MDOT_HEXANE                           
    REAL    only in reference DEVC MDOT_HEPTANE                          
    REAL    only in reference DEVC MDOT_OCTANE                           
    REAL    only in reference DEVC MDOT_DECANE                           
    REAL    only in reference DEVC MDOT_BENZENE                          
    REAL    only in reference DEVC MDOT_TOLUENE                          
    REAL    only in reference PROF#1                                     
    REAL    only in reference PROF#2                                     
    REAL    only in reference PROF#3                                     
    REAL    only in reference PROF#4                                     
    REAL    only in reference PROF#5                                     
    REAL    only in reference PROF#6                                     
    REAL    only in reference PROF#7                                     
    REAL    only in reference DEVC MDOT                                  
    REAL    only in reference DEVC TSURF                                 
    REAL    only in reference DEVC TSURF_MAX                             
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC DELTA                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL HEXANE                                
    REAL    only in reference MATL HEPTANE                               
    REAL    ours only         MATL BENZENE                               EMISSIVITY=1
    REAL    only in reference MATL OCTANE                                
    REAL    only in reference MATL ISO-OCTANE                            
    REAL    only in reference MATL NONANE                                
    REAL    only in reference MATL ISO-NONANE                            
    REAL    only in reference MATL DECANE                                
    REAL    only in reference MATL UNDECANE                              
    REAL    only in reference MATL ISO-DECANE                            
    REAL    only in reference MATL DECALIN                               
    REAL    ours only         MATL TOLUENE                               EMISSIVITY=1
    REAL    differs           MATL STEEL                                 EMISSIVITY: ref=1 ours=0.8
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1.4 ours=1.8
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.88 ours=0.9
    REAL    differs           MATL VINYL                                 CONDUCTIVITY: ref=0.19 ours=0.17
    REAL    differs           MATL VINYL                                 DENSITY: ref=1200 ours=1400
    REAL    differs           MATL VINYL                                 SPECIFIC_HEAT: ref=1.47 ours=1
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=ABSORPTION COEFFICIENT 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference RAMP FLUX                                  
    REAL    only in ours      MATL N-HEXANE                              
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      MATL N-OCTANE                              
    REAL    only in ours      MATL N-DECANE                              
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.305,0.305,-0.305,0.305,0,0.001 
    REAL    only in ours      OBST PAN XB -0.305,-0.305,-0.305,0.305,0,0.051 
    REAL    only in ours      OBST PAN XB 0.305,0.305,-0.305,0.305,0,0.051 
    REAL    only in ours      OBST PAN XB -0.305,0.305,-0.305,-0.305,0,0.051 
    REAL    only in ours      OBST PAN XB -0.305,0.305,0.305,0.305,0,0.051 
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 N-HEXANE                            CO_YIELD=0.01
    benign  ours only         REAC#1 N-HEXANE                            EPUMO2=13100
    benign  ours only         REAC#1 N-HEXANE                            ID=HEXANE
    benign  ours only         REAC#1 N-HEXANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MATL CONCRETE                              EMISSIVITY=0.9
    benign  ours only         MATL VINYL                                 EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       
