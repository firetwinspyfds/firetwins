# BGC_GRI_LNG_Fires: FireTwins-generated vs firemodels/fds Validation input files

## Croce_01.fds  -  70 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=77,96,55
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=-5,5,-5,5,0,10 ours=-10,24.8425,-21.765,21.675,0,24.8875
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH4                                 
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       HUMIDITY: ref=94 ours=40
    REAL    differs           MISC                                       TMPA: ref=4.5 ours=20
    REAL    differs           WIND#1                                     DIRECTION: ref=176.4 ours=270
    REAL    differs           WIND#1                                     SPEED: ref=3.6 ours=3.8
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference VENT LNG_SOURCE XB -11.765,11.765,-0.905,0.905,0,0 
    REAL    only in reference OBST GROUND XB -11.965,-11.765,-0.905,0.905,0,0.4 
    REAL    only in reference OBST GROUND XB 11.765,11.965,-0.905,0.905,0,0.4 
    REAL    only in reference OBST GROUND XB -11.965,11.965,-1.105,-0.905,0,0.4 
    REAL    only in reference OBST GROUND XB -11.965,11.965,0.905,1.105,0,0.4 
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=1.25 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=1
    REAL    only in reference DEVC P1                                    
    REAL    only in reference DEVC P2                                    
    REAL    only in reference DEVC P3                                    
    REAL    only in reference DEVC P4                                    
    REAL    only in reference DEVC P5                                    
    REAL    only in reference DEVC P6                                    
    REAL    only in reference DEVC P7                                    
    REAL    only in reference DEVC P8                                    
    REAL    only in reference DEVC P9                                    
    REAL    only in reference DEVC P10                                   
    REAL    only in reference DEVC P11B                                  
    REAL    only in reference DEVC P11L                                  
    REAL    only in reference DEVC UPWIND                                
    REAL    only in reference DEVC LATERAL                               
    REAL    only in reference DEVC DOWNWIND                              
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/7                                   
    REAL    only in reference CTRL THETA_RAD                             
    REAL    only in reference CTRL THETA_DEG                             
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L                                     
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC TILT                                  
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL Y                                     
    REAL    only in reference CTRL Y RATIO                               
    REAL    only in reference DEVC DRAG                                  
    REAL    only in reference DEVC L_F_MAX                               
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -0.905,0.905,-11.765,11.765,0,0 
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      DEVC HF5                                   
    REAL    only in ours      DEVC HF6                                   
    REAL    only in ours      SLCF CELL_CENTERED=True PBY=0 QUANTITY=HRRPUV 
    REAL    only in ours      SLCF CELL_CENTERED=True PBX=0 QUANTITY=HRRPUV 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=95700
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Croce_02.fds  -  69 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=77,78,55
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=-5,5,-5,5,0,10 ours=-10,24.8425,-17.76,17.535,0,24.8875
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH4                                 
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       HUMIDITY: ref=92 ours=40
    REAL    differs           MISC                                       TMPA: ref=2 ours=20
    REAL    differs           WIND#1                                     DIRECTION: ref=192.9 ours=270
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference VENT LNG_SOURCE XB -7.76,7.76,-0.905,0.905,0,0 
    REAL    only in reference OBST GROUND XB -7.96,-7.76,-0.905,0.905,0,0.4 
    REAL    only in reference OBST GROUND XB 7.76,7.96,-0.905,0.905,0,0.4 
    REAL    only in reference OBST GROUND XB -7.96,7.96,-1.105,-0.905,0,0.4 
    REAL    only in reference OBST GROUND XB -7.96,7.96,0.905,1.105,0,0.4 
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=1.25 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=1
    REAL    only in reference DEVC P1                                    
    REAL    only in reference DEVC P2                                    
    REAL    only in reference DEVC P3                                    
    REAL    only in reference DEVC P4                                    
    REAL    only in reference DEVC P5                                    
    REAL    only in reference DEVC P6                                    
    REAL    only in reference DEVC P7                                    
    REAL    only in reference DEVC P8                                    
    REAL    only in reference DEVC P9                                    
    REAL    only in reference DEVC P10                                   
    REAL    only in reference DEVC P11B                                  
    REAL    only in reference DEVC P11L                                  
    REAL    only in reference DEVC UPWIND                                
    REAL    only in reference DEVC LATERAL                               
    REAL    only in reference DEVC DOWNWIND                              
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/7                                   
    REAL    only in reference CTRL THETA_RAD                             
    REAL    only in reference CTRL THETA_DEG                             
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L                                     
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC TILT                                  
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL Y                                     
    REAL    only in reference CTRL Y RATIO                               
    REAL    only in reference DEVC DRAG                                  
    REAL    only in reference DEVC L_F_MAX                               
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -0.905,0.905,-7.76,7.76,0,0    
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      DEVC HF5                                   
    REAL    only in ours      DEVC HF6                                   
    REAL    only in ours      SLCF CELL_CENTERED=True PBY=0 QUANTITY=HRRPUV 
    REAL    only in ours      SLCF CELL_CENTERED=True PBX=0 QUANTITY=HRRPUV 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=95900
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Croce_03.fds  -  70 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=77,64,55
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=-5,5,-5,5,0,10 ours=-10,25.2275,-14.615,14.665,0,25.1625
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH4                                 
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       HUMIDITY: ref=91 ours=40
    REAL    differs           MISC                                       TMPA: ref=2.1 ours=20
    REAL    differs           WIND#1                                     DIRECTION: ref=227 ours=270
    REAL    differs           WIND#1                                     SPEED: ref=1.5 ours=1
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference VENT LNG_SOURCE XB -4.615,4.615,-0.905,0.905,0,0 
    REAL    only in reference OBST GROUND XB -4.815,-4.615,-0.905,0.905,0,0.4 
    REAL    only in reference OBST GROUND XB 4.615,4.815,-0.905,0.905,0,0.4 
    REAL    only in reference OBST GROUND XB -4.815,4.815,-1.105,-0.905,0,0.4 
    REAL    only in reference OBST GROUND XB -4.815,4.815,0.905,1.105,0,0.4 
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=1.25 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=1
    REAL    only in reference DEVC P1                                    
    REAL    only in reference DEVC P2                                    
    REAL    only in reference DEVC P3                                    
    REAL    only in reference DEVC P4                                    
    REAL    only in reference DEVC P5                                    
    REAL    only in reference DEVC P6                                    
    REAL    only in reference DEVC P7                                    
    REAL    only in reference DEVC P8                                    
    REAL    only in reference DEVC P9                                    
    REAL    only in reference DEVC P10                                   
    REAL    only in reference DEVC P11B                                  
    REAL    only in reference DEVC P11L                                  
    REAL    only in reference DEVC UPWIND                                
    REAL    only in reference DEVC LATERAL                               
    REAL    only in reference DEVC DOWNWIND                              
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/7                                   
    REAL    only in reference CTRL THETA_RAD                             
    REAL    only in reference CTRL THETA_DEG                             
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L                                     
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC TILT                                  
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL Y                                     
    REAL    only in reference CTRL Y RATIO                               
    REAL    only in reference DEVC DRAG                                  
    REAL    only in reference DEVC L_F_MAX                               
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -0.915,0.915,-4.615,4.615,0,0  
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      DEVC HF5                                   
    REAL    only in ours      DEVC HF6                                   
    REAL    only in ours      SLCF CELL_CENTERED=True PBY=0 QUANTITY=HRRPUV 
    REAL    only in ours      SLCF CELL_CENTERED=True PBX=0 QUANTITY=HRRPUV 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=95900
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Croce_04.fds  -  69 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=77,95,55
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=-5,5,-5,5,0,10 ours=-10,25.2275,-21.75,21.7125,0,25.1625
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH4                                 
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       HUMIDITY: ref=90 ours=40
    REAL    differs           MISC                                       TMPA: ref=6.6 ours=20
    REAL    differs           WIND#1                                     DIRECTION: ref=183 ours=270
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference VENT LNG_SOURCE XB -11.765,11.765,-0.905,0.905,0,0 
    REAL    only in reference OBST GROUND XB -11.965,-11.765,-0.905,0.905,0,0.4 
    REAL    only in reference OBST GROUND XB 11.765,11.965,-0.905,0.905,0,0.4 
    REAL    only in reference OBST GROUND XB -11.965,11.965,-1.105,-0.905,0,0.4 
    REAL    only in reference OBST GROUND XB -11.965,11.965,0.905,1.105,0,0.4 
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=1.25 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=1
    REAL    only in reference DEVC P1                                    
    REAL    only in reference DEVC P2                                    
    REAL    only in reference DEVC P3                                    
    REAL    only in reference DEVC P4                                    
    REAL    only in reference DEVC P5                                    
    REAL    only in reference DEVC P6                                    
    REAL    only in reference DEVC P7                                    
    REAL    only in reference DEVC P8                                    
    REAL    only in reference DEVC P9                                    
    REAL    only in reference DEVC P10                                   
    REAL    only in reference DEVC P11                                   
    REAL    only in reference DEVC P12                                   
    REAL    only in reference DEVC UPWIND                                
    REAL    only in reference DEVC LATERAL                               
    REAL    only in reference DEVC DOWNWIND                              
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/7                                   
    REAL    only in reference CTRL THETA_RAD                             
    REAL    only in reference CTRL THETA_DEG                             
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L                                     
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC TILT                                  
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL Y                                     
    REAL    only in reference CTRL Y RATIO                               
    REAL    only in reference DEVC DRAG                                  
    REAL    only in reference DEVC L_F_MAX                               
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -0.915,0.915,-11.75,11.75,0,0  
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      DEVC HF5                                   
    REAL    only in ours      DEVC HF6                                   
    REAL    only in ours      SLCF CELL_CENTERED=True PBY=0 QUANTITY=HRRPUV 
    REAL    only in ours      SLCF CELL_CENTERED=True PBX=0 QUANTITY=HRRPUV 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=99700
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Croce_05.fds  -  71 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=77,64,55
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=-5,5,-5,5,0,10 ours=-10,25.035,-14.525,14.595,0,25.025
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH4                                 
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       HUMIDITY: ref=94 ours=40
    REAL    differs           MISC                                       TMPA: ref=4.5 ours=20
    REAL    differs           WIND#1                                     DIRECTION: ref=176.4 ours=270
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference VENT LNG_SOURCE XB -4.525,4.525,-0.905,0.905,0,0 
    REAL    only in reference OBST GROUND XB -4.725,-4.525,-0.905,0.905,0,0.4 
    REAL    only in reference OBST GROUND XB 4.525,4.725,-0.905,0.905,0,0.4 
    REAL    only in reference OBST GROUND XB -4.725,4.725,-1.105,-0.905,0,0.4 
    REAL    only in reference OBST GROUND XB -4.725,4.725,0.905,1.105,0,0.4 
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=1.25 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=1
    REAL    only in reference DEVC P1                                    
    REAL    only in reference DEVC P2                                    
    REAL    only in reference DEVC P3                                    
    REAL    only in reference DEVC P4                                    
    REAL    only in reference DEVC P5                                    
    REAL    only in reference DEVC P6                                    
    REAL    only in reference DEVC P7                                    
    REAL    only in reference DEVC P8                                    
    REAL    only in reference DEVC P9                                    
    REAL    only in reference DEVC P10                                   
    REAL    only in reference DEVC P11B                                  
    REAL    only in reference DEVC P11L                                  
    REAL    only in reference DEVC P12                                   
    REAL    only in reference DEVC P13                                   
    REAL    only in reference DEVC UPWIND                                
    REAL    only in reference DEVC LATERAL                               
    REAL    only in reference DEVC DOWNWIND                              
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/7                                   
    REAL    only in reference CTRL THETA_RAD                             
    REAL    only in reference CTRL THETA_DEG                             
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L                                     
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC TILT                                  
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL Y                                     
    REAL    only in reference CTRL Y RATIO                               
    REAL    only in reference DEVC DRAG                                  
    REAL    only in reference DEVC L_F_MAX                               
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -0.91,0.91,-4.525,4.525,0,0    
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      DEVC HF5                                   
    REAL    only in ours      DEVC HF6                                   
    REAL    only in ours      SLCF CELL_CENTERED=True PBY=0 QUANTITY=HRRPUV 
    REAL    only in ours      SLCF CELL_CENTERED=True PBX=0 QUANTITY=HRRPUV 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=95700
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Croce_06.fds  -  69 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=36,44,25
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=-5,5,-5,5,0,10 ours=-10,25.46,-21.725,21.615,0,24.625
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH4                                 
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       HUMIDITY: ref=68 ours=40
    REAL    differs           MISC                                       TMPA: ref=15.8 ours=20
    REAL    differs           WIND#1                                     DIRECTION: ref=3 ours=270
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference VENT LNG_SOURCE XB -11.725,11.725,-1.97,1.97,0,0 
    REAL    only in reference OBST GROUND XB -11.925,-11.725,-1.97,1.97,0,0.4 
    REAL    only in reference OBST GROUND XB 11.725,11.925,-1.97,1.97,0,0.4 
    REAL    only in reference OBST GROUND XB -11.925,11.925,-2.17,-1.97,0,0.4 
    REAL    only in reference OBST GROUND XB -11.925,11.925,1.97,2.17,0,0.4 
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=1.25 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=1
    REAL    only in reference DEVC P1                                    
    REAL    only in reference DEVC P2                                    
    REAL    only in reference DEVC P3                                    
    REAL    only in reference DEVC P4                                    
    REAL    only in reference DEVC P5                                    
    REAL    only in reference DEVC P6                                    
    REAL    only in reference DEVC P7                                    
    REAL    only in reference DEVC P8                                    
    REAL    only in reference DEVC P9                                    
    REAL    only in reference DEVC P10                                   
    REAL    only in reference DEVC P11                                   
    REAL    only in reference DEVC P12                                   
    REAL    only in reference DEVC DOWNWIND                              
    REAL    only in reference DEVC LATERAL                               
    REAL    only in reference DEVC UPWIND                                
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/7                                   
    REAL    only in reference CTRL THETA_RAD                             
    REAL    only in reference CTRL THETA_DEG                             
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L                                     
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC TILT                                  
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL Y                                     
    REAL    only in reference CTRL Y RATIO                               
    REAL    only in reference DEVC DRAG                                  
    REAL    only in reference DEVC L_F_MAX                               
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -1.97,1.97,-11.725,11.725,0,0  
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      DEVC HF5                                   
    REAL    only in ours      DEVC HF6                                   
    REAL    only in ours      SLCF CELL_CENTERED=True PBY=0 QUANTITY=HRRPUV 
    REAL    only in ours      SLCF CELL_CENTERED=True PBX=0 QUANTITY=HRRPUV 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=98600
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Croce_07.fds  -  69 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=171,212,122
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=-5,5,-5,5,0,10 ours=-10,25.055,-21.725,21.735,0,25.01
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH4                                 
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       HUMIDITY: ref=69 ours=40
    REAL    differs           MISC                                       TMPA: ref=21.8 ours=20
    REAL    differs           WIND#1                                     DIRECTION: ref=181 ours=270
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference VENT LNG_SOURCE XB -11.725,11.725,-0.41,0.41,0,0 
    REAL    only in reference OBST GROUND XB -11.925,-11.725,-0.41,0.41,0,0.4 
    REAL    only in reference OBST GROUND XB 11.725,11.925,-0.41,0.41,0,0.4 
    REAL    only in reference OBST GROUND XB -11.925,11.925,-0.61,-0.41,0,0.4 
    REAL    only in reference OBST GROUND XB -11.925,11.925,0.41,0.61,0,0.4 
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=1.25 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=1
    REAL    only in reference DEVC P1                                    
    REAL    only in reference DEVC P2                                    
    REAL    only in reference DEVC P3                                    
    REAL    only in reference DEVC P4                                    
    REAL    only in reference DEVC P5                                    
    REAL    only in reference DEVC P6                                    
    REAL    only in reference DEVC P7                                    
    REAL    only in reference DEVC P8                                    
    REAL    only in reference DEVC P9                                    
    REAL    only in reference DEVC P10                                   
    REAL    only in reference DEVC P11                                   
    REAL    only in reference DEVC P12                                   
    REAL    only in reference DEVC UPWIND                                
    REAL    only in reference DEVC LATERAL                               
    REAL    only in reference DEVC DOWNWIND                              
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/7                                   
    REAL    only in reference CTRL THETA_RAD                             
    REAL    only in reference CTRL THETA_DEG                             
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L                                     
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC TILT                                  
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL Y                                     
    REAL    only in reference CTRL Y RATIO                               
    REAL    only in reference DEVC DRAG                                  
    REAL    only in reference DEVC L_F_MAX                               
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -0.41,0.41,-11.725,11.725,0,0  
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      DEVC HF5                                   
    REAL    only in ours      DEVC HF6                                   
    REAL    only in ours      SLCF CELL_CENTERED=True PBY=0 QUANTITY=HRRPUV 
    REAL    only in ours      SLCF CELL_CENTERED=True PBX=0 QUANTITY=HRRPUV 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=98300
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Croce_08.fds  -  68 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=171,155,122
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=-5,5,-5,5,0,10 ours=-10,25.055,-15.91,15.865,0,25.01
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH4                                 
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       HUMIDITY: ref=85 ours=40
    REAL    differs           WIND#1                                     DIRECTION: ref=189 ours=270
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference VENT LNG_SOURCE XB -5.91,5.91,-0.41,0.41,0,0 
    REAL    only in reference OBST GROUND XB -6.11,-5.91,-0.41,0.41,0,0.4 
    REAL    only in reference OBST GROUND XB 5.91,6.11,-0.41,0.41,0,0.4  
    REAL    only in reference OBST GROUND XB -6.11,6.11,-0.61,-0.41,0,0.4 
    REAL    only in reference OBST GROUND XB -6.11,6.11,0.41,0.61,0,0.4  
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=1.25 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=1
    REAL    only in reference DEVC P1                                    
    REAL    only in reference DEVC P2                                    
    REAL    only in reference DEVC P3                                    
    REAL    only in reference DEVC P4                                    
    REAL    only in reference DEVC P5                                    
    REAL    only in reference DEVC P6                                    
    REAL    only in reference DEVC P7                                    
    REAL    only in reference DEVC P8                                    
    REAL    only in reference DEVC P9                                    
    REAL    only in reference DEVC P10                                   
    REAL    only in reference DEVC P11                                   
    REAL    only in reference DEVC P12                                   
    REAL    only in reference DEVC UPWIND                                
    REAL    only in reference DEVC LATERAL                               
    REAL    only in reference DEVC DOWNWIND                              
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/7                                   
    REAL    only in reference CTRL THETA_RAD                             
    REAL    only in reference CTRL THETA_DEG                             
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L                                     
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC TILT                                  
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL Y                                     
    REAL    only in reference CTRL Y RATIO                               
    REAL    only in reference DEVC DRAG                                  
    REAL    only in reference DEVC L_F_MAX                               
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -0.41,0.41,-5.91,5.91,0,0      
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      DEVC HF5                                   
    REAL    only in ours      DEVC HF6                                   
    REAL    only in ours      SLCF CELL_CENTERED=True PBY=0 QUANTITY=HRRPUV 
    REAL    only in ours      SLCF CELL_CENTERED=True PBX=0 QUANTITY=HRRPUV 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=98200
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Croce_09.fds  -  69 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=171,142,122
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=-5,5,-5,5,0,10 ours=-10,25.055,-14.55,14.56,0,25.01
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH4                                 
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       HUMIDITY: ref=83 ours=40
    REAL    differs           MISC                                       TMPA: ref=13 ours=20
    REAL    differs           WIND#1                                     DIRECTION: ref=337.7 ours=270
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference VENT LNG_SOURCE XB -4.55,4.55,-0.41,0.41,0,0 
    REAL    only in reference OBST GROUND XB -4.75,-4.55,-0.41,0.41,0,0.4 
    REAL    only in reference OBST GROUND XB 4.55,4.75,-0.41,0.41,0,0.4  
    REAL    only in reference OBST GROUND XB -4.75,4.75,-0.61,-0.41,0,0.4 
    REAL    only in reference OBST GROUND XB -4.75,4.75,0.41,0.61,0,0.4  
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=1.25 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=1
    REAL    only in reference DEVC P1                                    
    REAL    only in reference DEVC P2                                    
    REAL    only in reference DEVC P3                                    
    REAL    only in reference DEVC P4                                    
    REAL    only in reference DEVC P5                                    
    REAL    only in reference DEVC P6                                    
    REAL    only in reference DEVC P7                                    
    REAL    only in reference DEVC P8                                    
    REAL    only in reference DEVC P9                                    
    REAL    only in reference DEVC P10                                   
    REAL    only in reference DEVC P11                                   
    REAL    only in reference DEVC P12                                   
    REAL    only in reference DEVC DOWNWIND                              
    REAL    only in reference DEVC LATERAL                               
    REAL    only in reference DEVC UPWIND                                
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/7                                   
    REAL    only in reference CTRL THETA_RAD                             
    REAL    only in reference CTRL THETA_DEG                             
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L                                     
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC TILT                                  
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL Y                                     
    REAL    only in reference CTRL Y RATIO                               
    REAL    only in reference DEVC DRAG                                  
    REAL    only in reference DEVC L_F_MAX                               
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -0.41,0.41,-4.55,4.55,0,0      
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      DEVC HF5                                   
    REAL    only in ours      DEVC HF6                                   
    REAL    only in ours      SLCF CELL_CENTERED=True PBY=0 QUANTITY=HRRPUV 
    REAL    only in ours      SLCF CELL_CENTERED=True PBX=0 QUANTITY=HRRPUV 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=98100
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Croce_10.fds  -  70 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=36,74,26
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=-5,5,-5,5,0,10 ours=-10,25.01,-36.025,35.94,0,25.285
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH4                                 
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       HUMIDITY: ref=88 ours=40
    REAL    differs           MISC                                       TMPA: ref=16.1 ours=20
    REAL    differs           WIND#1                                     DIRECTION: ref=185.6 ours=270
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference VENT LNG_SOURCE XB -26.025,26.025,-1.945,1.945,0,0 
    REAL    only in reference OBST GROUND XB -26.225,-26.025,-1.945,1.945,0,0.4 
    REAL    only in reference OBST GROUND XB 26.025,26.225,-1.945,1.945,0,0.4 
    REAL    only in reference OBST GROUND XB -26.225,26.225,-2.145,-1.945,0,0.4 
    REAL    only in reference OBST GROUND XB -26.225,26.225,1.945,2.145,0,0.4 
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=1.25 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=1
    REAL    only in reference DEVC P1                                    
    REAL    only in reference DEVC P2                                    
    REAL    only in reference DEVC P3                                    
    REAL    only in reference DEVC P4                                    
    REAL    only in reference DEVC P5                                    
    REAL    only in reference DEVC P6                                    
    REAL    only in reference DEVC P7                                    
    REAL    only in reference DEVC P8                                    
    REAL    only in reference DEVC P9                                    
    REAL    only in reference DEVC P10                                   
    REAL    only in reference DEVC P11                                   
    REAL    only in reference DEVC P12                                   
    REAL    only in reference DEVC P13                                   
    REAL    only in reference DEVC UPWIND                                
    REAL    only in reference DEVC LATERAL                               
    REAL    only in reference DEVC DOWNWIND                              
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/7                                   
    REAL    only in reference CTRL THETA_RAD                             
    REAL    only in reference CTRL THETA_DEG                             
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L                                     
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC TILT                                  
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL Y                                     
    REAL    only in reference CTRL Y RATIO                               
    REAL    only in reference DEVC DRAG                                  
    REAL    only in reference DEVC L_F_MAX                               
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -1.945,1.945,-26.025,26.025,0,0 
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      DEVC HF5                                   
    REAL    only in ours      DEVC HF6                                   
    REAL    only in ours      SLCF CELL_CENTERED=True PBY=0 QUANTITY=HRRPUV 
    REAL    only in ours      SLCF CELL_CENTERED=True PBX=0 QUANTITY=HRRPUV 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=99530
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Croce_11.fds  -  68 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=173,120,123
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=-5,5,-5,5,0,10 ours=-10,25.0325,-12.185,12.115,0,24.9075
    REAL    only in reference MULT MESH1                                 
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       HUMIDITY: ref=73 ours=40
    REAL    differs           MISC                                       TMPA: ref=17.9 ours=20
    REAL    differs           WIND#1                                     DIRECTION: ref=353 ours=270
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference VENT LNG_SOURCE XB -2.185,2.185,-0.405,0.405,0,0 
    REAL    only in reference OBST GROUND XB -2.385,-2.185,-0.405,0.405,0,0.4 
    REAL    only in reference OBST GROUND XB 2.185,2.385,-0.405,0.405,0,0.4 
    REAL    only in reference OBST GROUND XB -2.385,2.385,-0.605,-0.405,0,0.4 
    REAL    only in reference OBST GROUND XB -2.385,2.385,0.405,0.605,0,0.4 
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=1.25 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=1
    REAL    only in reference DEVC P1                                    
    REAL    only in reference DEVC P2                                    
    REAL    only in reference DEVC P3                                    
    REAL    only in reference DEVC P4                                    
    REAL    only in reference DEVC P5                                    
    REAL    only in reference DEVC P6                                    
    REAL    only in reference DEVC P7                                    
    REAL    only in reference DEVC P8                                    
    REAL    only in reference DEVC P9                                    
    REAL    only in reference DEVC P10                                   
    REAL    only in reference DEVC P11                                   
    REAL    only in reference DEVC P12                                   
    REAL    only in reference DEVC P13                                   
    REAL    only in reference DEVC UPWIND                                
    REAL    only in reference DEVC LATERAL                               
    REAL    only in reference DEVC DOWNWIND                              
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/7                                   
    REAL    only in reference CTRL THETA_RAD                             
    REAL    only in reference CTRL THETA_DEG                             
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L                                     
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC TILT                                  
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL Y                                     
    REAL    only in reference CTRL Y RATIO                               
    REAL    only in reference DEVC DRAG                                  
    REAL    only in reference DEVC L_F_MAX                               
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -0.405,0.405,-2.185,2.185,0,0  
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      DEVC HF5                                   
    REAL    only in ours      DEVC HF6                                   
    REAL    only in ours      SLCF CELL_CENTERED=True PBY=0 QUANTITY=HRRPUV 
    REAL    only in ours      SLCF CELL_CENTERED=True PBX=0 QUANTITY=HRRPUV 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=98950
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Croce_12.fds  -  70 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=77,159,55
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=-5,5,-5,5,0,10 ours=-10,25.035,-36.075,36.27,0,25.025
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH4                                 
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       HUMIDITY: ref=72 ours=40
    REAL    differs           MISC                                       TMPA: ref=13.9 ours=20
    REAL    differs           WIND#1                                     DIRECTION: ref=169.5 ours=270
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference VENT LNG_SOURCE XB -26.075,26.075,-0.905,0.905,0,0 
    REAL    only in reference OBST GROUND XB -26.275,-26.075,-0.905,0.905,0,0.4 
    REAL    only in reference OBST GROUND XB 26.075,26.275,-0.905,0.905,0,0.4 
    REAL    only in reference OBST GROUND XB -26.275,26.275,-1.105,-0.905,0,0.4 
    REAL    only in reference OBST GROUND XB -26.275,26.275,0.905,1.105,0,0.4 
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=1.25 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=1
    REAL    only in reference DEVC P1                                    
    REAL    only in reference DEVC P2                                    
    REAL    only in reference DEVC P3                                    
    REAL    only in reference DEVC P4                                    
    REAL    only in reference DEVC P5                                    
    REAL    only in reference DEVC P6                                    
    REAL    only in reference DEVC P7                                    
    REAL    only in reference DEVC P8                                    
    REAL    only in reference DEVC P9                                    
    REAL    only in reference DEVC P10                                   
    REAL    only in reference DEVC P11                                   
    REAL    only in reference DEVC P12                                   
    REAL    only in reference DEVC P13                                   
    REAL    only in reference DEVC UPWIND                                
    REAL    only in reference DEVC LATERAL                               
    REAL    only in reference DEVC DOWNWIND                              
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/7                                   
    REAL    only in reference CTRL THETA_RAD                             
    REAL    only in reference CTRL THETA_DEG                             
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L                                     
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC TILT                                  
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL Y                                     
    REAL    only in reference CTRL Y RATIO                               
    REAL    only in reference DEVC DRAG                                  
    REAL    only in reference DEVC L_F_MAX                               
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -0.91,0.91,-26.075,26.075,0,0  
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      DEVC HF5                                   
    REAL    only in ours      DEVC HF6                                   
    REAL    only in ours      SLCF CELL_CENTERED=True PBY=0 QUANTITY=HRRPUV 
    REAL    only in ours      SLCF CELL_CENTERED=True PBX=0 QUANTITY=HRRPUV 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=97950
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Croce_13.fds  -  70 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=182,224,130
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=-5,5,-5,5,0,10 ours=-10,25.035,-21.55,21.57,0,25.025
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH4                                 
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       HUMIDITY: ref=85 ours=40
    REAL    differs           MISC                                       TMPA: ref=14.5 ours=20
    REAL    differs           WIND#1                                     DIRECTION: ref=165.5 ours=270
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference VENT LNG_SOURCE XB -11.765,11.765,-0.385,0.385,0,0 
    REAL    only in reference OBST GROUND XB -11.75,-11.55,-0.385,0.385,0,0.4 
    REAL    only in reference OBST GROUND XB 11.55,11.75,-0.385,0.385,0,0.4 
    REAL    only in reference OBST GROUND XB -11.75,11.75,-0.585,-0.385,0,0.4 
    REAL    only in reference OBST GROUND XB -11.75,11.75,0.385,0.585,0,0.4 
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=1.25 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.01 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.01 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=1
    REAL    only in reference DEVC P1                                    
    REAL    only in reference DEVC P2                                    
    REAL    only in reference DEVC P3                                    
    REAL    only in reference DEVC P4                                    
    REAL    only in reference DEVC P5                                    
    REAL    only in reference DEVC P6                                    
    REAL    only in reference DEVC P7                                    
    REAL    only in reference DEVC P8                                    
    REAL    only in reference DEVC P9                                    
    REAL    only in reference DEVC P10                                   
    REAL    only in reference DEVC P11                                   
    REAL    only in reference DEVC P12                                   
    REAL    only in reference DEVC P13                                   
    REAL    only in reference DEVC UPWIND                                
    REAL    only in reference DEVC LATERAL                               
    REAL    only in reference DEVC DOWNWIND                              
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/7                                   
    REAL    only in reference CTRL THETA_RAD                             
    REAL    only in reference CTRL THETA_DEG                             
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L                                     
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC TILT                                  
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL Y                                     
    REAL    only in reference CTRL Y RATIO                               
    REAL    only in reference DEVC DRAG                                  
    REAL    only in reference DEVC L_F_MAX                               
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -0.385,0.385,-11.55,11.55,0,0  
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      DEVC HF5                                   
    REAL    only in ours      DEVC HF6                                   
    REAL    only in ours      SLCF CELL_CENTERED=True PBY=0 QUANTITY=HRRPUV 
    REAL    only in ours      SLCF CELL_CENTERED=True PBX=0 QUANTITY=HRRPUV 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=98740
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True
