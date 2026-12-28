# UMD_Line_Burner: FireTwins-generated vs firemodels/fds Validation input files

## methane_dx_1p25cm.fds  -  102 real, 13 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=34,24,24 ours=176,80,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.425,0,-0.3,0,-0.0125,0.2875 ours=-1.1,1.1,-0.5,0.5,-0.1,0.5
    REAL    only in reference MULT M2                                    
    REAL    only in reference MESH#2                                     
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    reference only    DUMP                                       DT_HRR=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=400 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=12
    REAL    reference only    REAC#1 METHANE                             AIT_EXCLUSION_ZONE=-0.3,0.3,-0.05,0.05,-0.05,0.15
    REAL    differs           REAC#1 METHANE                             AUTO_IGNITION_TEMPERATURE: ref=600 ours=540
    REAL    ours only         REAC#1 METHANE                             CRITICAL_FLAME_TEMPERATURE=1507
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0 ours=0.3
    REAL    only in reference SURF BURNER                                
    REAL    only in reference SURF COFLOW                                
    REAL    only in reference OBST BURNER XB -0.25,0.25,-0.025,0.025,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,0.425,-0.3,-0.25,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,0.425,0.25,0.3,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,-0.375,-0.25,0.25,-0.0125,0 
    REAL    only in reference OBST INERT XB 0.375,0.425,-0.25,0.25,-0.0125,0 
    REAL    only in reference MATL KAOWOOL                               
    REAL    only in reference SURF CERAMIC BOARD                         
    REAL    only in reference VENT CERAMIC BOARD XB -0.3,0.3,-0.075,0.075,-0.0124,-0.0124 
    REAL    only in reference VENT COFLOW XB -0.375,0.375,-0.25,0.25,-0.0125,-0.0125 
    REAL    only in reference SURF HEAT FLUX WALL                        
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT HEAT FLUX WALL MB YMAX                
    REAL    only in reference VENT HEAT FLUX WALL MB YMIN                
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference SLCF PBY=0.001 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=-0.99 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.99 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC XO2                                   
    REAL    only in reference DEVC QRAD1                                 
    REAL    only in reference DEVC QRAD2                                 
    REAL    only in reference DEVC LF                                    
    REAL    only in reference CTRL PCT                                   
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC T_125                                 
    REAL    only in reference DEVC TC_125                                
    REAL    only in reference DEVC TC_RMS_125                            
    REAL    only in reference DEVC XO2_125                               
    REAL    only in reference DEVC T_250                                 
    REAL    only in reference DEVC TC_250                                
    REAL    only in reference DEVC TC_RMS_250                            
    REAL    only in reference DEVC XO2_250                               
    REAL    only in reference DEVC T_500                                 
    REAL    only in reference DEVC TC_500                                
    REAL    only in reference DEVC TC_RMS_500                            
    REAL    only in reference DEVC XO2_500                               
    REAL    only in reference DEVC T_1000                                
    REAL    only in reference DEVC TC_1000                               
    REAL    only in reference DEVC TC_RMS_1000                           
    REAL    only in reference DEVC XO2_1000                              
    REAL    only in reference DEVC TCZ                                   
    REAL    only in reference DEVC TCZ_RMS                               
    REAL    only in reference RAMP O2 RAMP                               
    REAL    only in reference RAMP N2 RAMP                               
    REAL    only in ours      MATL BLOCK                                 
    REAL    only in ours      SPEC OXYGEN                                
    REAL    only in ours      SURF BLOCK                                 
    REAL    only in ours      SURF FUEL                                  
    REAL    only in ours      SURF OXIDIZER                              
    REAL    only in ours      OBST BLOCK XB -0.35,0.35,-0.475,0.475,-0.1,0 
    REAL    only in ours      OBST BLOCK XB -0.075,0.075,-0.3,0.3,0,0.005 
    REAL    only in ours      VENT OXIDIZER XB -0.25,0.25,-0.375,0.375,0,0 
    REAL    only in ours      VENT FUEL XB -0.025,0.025,-0.25,0.25,0.005,0.005 
    REAL    only in ours      VENT OPEN XB -1.1,-1.1,-0.5,0.5,0,0.5      
    REAL    only in ours      VENT OPEN XB 1.1,1.1,-0.5,0.5,0,0.5        
    REAL    only in ours      VENT OPEN XB -1.1,1.1,-0.5,-0.5,0,0.5      
    REAL    only in ours      VENT OPEN XB -1.1,1.1,0.5,0.5,0,0.5        
    REAL    only in ours      DEVC RADIOMETER                            
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC O2_125MM                              
    REAL    only in ours      DEVC O2_250MM                              
    REAL    only in ours      RAMP O2_RAMP                               
    REAL    only in ours      RAMP N2_RAMP                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP

## methane_dx_p3125cm.fds  -  105 real, 13 benign

    REAL    only in reference MULT M1                                    
    REAL    reference only    MESH#1                                     COLOR=BLUE
    REAL    differs           MESH#1                                     IJK: ref=32,32,32 ours=704,320,192
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.425,-0.31875,-0.1,0,-0.0125,0.0875 ours=-1.1,1.1,-0.5,0.5,-0.1,0.5
    REAL    only in reference MULT M2                                    
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT M3                                    
    REAL    only in reference MESH#3                                     
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    reference only    DUMP                                       DT_HRR=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=400 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=12
    REAL    reference only    REAC#1 METHANE                             AIT_EXCLUSION_ZONE=-0.3,0.3,-0.05,0.05,-0.05,0.15
    REAL    differs           REAC#1 METHANE                             AUTO_IGNITION_TEMPERATURE: ref=600 ours=540
    REAL    ours only         REAC#1 METHANE                             CRITICAL_FLAME_TEMPERATURE=1507
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0 ours=0.3
    REAL    only in reference SURF BURNER                                
    REAL    only in reference SURF COFLOW                                
    REAL    only in reference OBST BURNER XB -0.25,0.25,-0.025,0.025,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,0.425,-0.3,-0.25,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,0.425,0.25,0.3,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,-0.375,-0.25,0.25,-0.0125,0 
    REAL    only in reference OBST INERT XB 0.375,0.425,-0.25,0.25,-0.0125,0 
    REAL    only in reference MATL KAOWOOL                               
    REAL    only in reference SURF CERAMIC BOARD                         
    REAL    only in reference VENT CERAMIC BOARD XB -0.3,0.3,-0.075,0.075,-0.0124,-0.0124 
    REAL    only in reference VENT COFLOW XB -0.375,0.375,-0.25,0.25,-0.0125,-0.0125 
    REAL    only in reference SURF HEAT FLUX WALL                        
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT HEAT FLUX WALL MB YMAX                
    REAL    only in reference VENT HEAT FLUX WALL MB YMIN                
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference SLCF PBY=0.001 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=-0.99 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.99 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC XO2                                   
    REAL    only in reference DEVC QRAD1                                 
    REAL    only in reference DEVC QRAD2                                 
    REAL    only in reference DEVC LF                                    
    REAL    only in reference CTRL PCT                                   
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC T_125                                 
    REAL    only in reference DEVC TC_125                                
    REAL    only in reference DEVC TC_RMS_125                            
    REAL    only in reference DEVC XO2_125                               
    REAL    only in reference DEVC T_250                                 
    REAL    only in reference DEVC TC_250                                
    REAL    only in reference DEVC TC_RMS_250                            
    REAL    only in reference DEVC XO2_250                               
    REAL    only in reference DEVC T_500                                 
    REAL    only in reference DEVC TC_500                                
    REAL    only in reference DEVC TC_RMS_500                            
    REAL    only in reference DEVC XO2_500                               
    REAL    only in reference DEVC T_1000                                
    REAL    only in reference DEVC TC_1000                               
    REAL    only in reference DEVC TC_RMS_1000                           
    REAL    only in reference DEVC XO2_1000                              
    REAL    only in reference DEVC TCZ                                   
    REAL    only in reference DEVC TCZ_RMS                               
    REAL    only in reference RAMP O2 RAMP                               
    REAL    only in reference RAMP N2 RAMP                               
    REAL    only in ours      MATL BLOCK                                 
    REAL    only in ours      SPEC OXYGEN                                
    REAL    only in ours      SURF BLOCK                                 
    REAL    only in ours      SURF FUEL                                  
    REAL    only in ours      SURF OXIDIZER                              
    REAL    only in ours      OBST BLOCK XB -0.35,0.35,-0.475,0.475,-0.1,0 
    REAL    only in ours      OBST BLOCK XB -0.075,0.075,-0.3,0.3,0,0.005 
    REAL    only in ours      VENT OXIDIZER XB -0.25,0.25,-0.375,0.375,0,0 
    REAL    only in ours      VENT FUEL XB -0.025,0.025,-0.25,0.25,0.005,0.005 
    REAL    only in ours      VENT OPEN XB -1.1,-1.1,-0.5,0.5,0,0.5      
    REAL    only in ours      VENT OPEN XB 1.1,1.1,-0.5,0.5,0,0.5        
    REAL    only in ours      VENT OPEN XB -1.1,1.1,-0.5,-0.5,0,0.5      
    REAL    only in ours      VENT OPEN XB -1.1,1.1,0.5,0.5,0,0.5        
    REAL    only in ours      DEVC RADIOMETER                            
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC O2_125MM                              
    REAL    only in ours      DEVC O2_250MM                              
    REAL    only in ours      RAMP O2_RAMP                               
    REAL    only in ours      RAMP N2_RAMP                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP

## methane_dx_p625cm.fds  -  102 real, 13 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=32,24,24 ours=352,160,96
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.425,-0.2125,-0.3,-0.15,-0.0125,0.1375 ours=-1.1,1.1,-0.5,0.5,-0.1,0.5
    REAL    only in reference MULT M2                                    
    REAL    only in reference MESH#2                                     
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    reference only    DUMP                                       DT_HRR=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=400 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=12
    REAL    reference only    REAC#1 METHANE                             AIT_EXCLUSION_ZONE=-0.3,0.3,-0.05,0.05,-0.05,0.15
    REAL    differs           REAC#1 METHANE                             AUTO_IGNITION_TEMPERATURE: ref=600 ours=540
    REAL    ours only         REAC#1 METHANE                             CRITICAL_FLAME_TEMPERATURE=1507
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0 ours=0.3
    REAL    only in reference SURF BURNER                                
    REAL    only in reference SURF COFLOW                                
    REAL    only in reference OBST BURNER XB -0.25,0.25,-0.025,0.025,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,0.425,-0.3,-0.25,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,0.425,0.25,0.3,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,-0.375,-0.25,0.25,-0.0125,0 
    REAL    only in reference OBST INERT XB 0.375,0.425,-0.25,0.25,-0.0125,0 
    REAL    only in reference MATL KAOWOOL                               
    REAL    only in reference SURF CERAMIC BOARD                         
    REAL    only in reference VENT CERAMIC BOARD XB -0.3,0.3,-0.075,0.075,-0.0124,-0.0124 
    REAL    only in reference VENT COFLOW XB -0.375,0.375,-0.25,0.25,-0.0125,-0.0125 
    REAL    only in reference SURF HEAT FLUX WALL                        
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT HEAT FLUX WALL MB YMAX                
    REAL    only in reference VENT HEAT FLUX WALL MB YMIN                
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference SLCF PBY=0.001 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=-0.99 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.99 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC XO2                                   
    REAL    only in reference DEVC QRAD1                                 
    REAL    only in reference DEVC QRAD2                                 
    REAL    only in reference DEVC LF                                    
    REAL    only in reference CTRL PCT                                   
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC T_125                                 
    REAL    only in reference DEVC TC_125                                
    REAL    only in reference DEVC TC_RMS_125                            
    REAL    only in reference DEVC XO2_125                               
    REAL    only in reference DEVC T_250                                 
    REAL    only in reference DEVC TC_250                                
    REAL    only in reference DEVC TC_RMS_250                            
    REAL    only in reference DEVC XO2_250                               
    REAL    only in reference DEVC T_500                                 
    REAL    only in reference DEVC TC_500                                
    REAL    only in reference DEVC TC_RMS_500                            
    REAL    only in reference DEVC XO2_500                               
    REAL    only in reference DEVC T_1000                                
    REAL    only in reference DEVC TC_1000                               
    REAL    only in reference DEVC TC_RMS_1000                           
    REAL    only in reference DEVC XO2_1000                              
    REAL    only in reference DEVC TCZ                                   
    REAL    only in reference DEVC TCZ_RMS                               
    REAL    only in reference RAMP O2 RAMP                               
    REAL    only in reference RAMP N2 RAMP                               
    REAL    only in ours      MATL BLOCK                                 
    REAL    only in ours      SPEC OXYGEN                                
    REAL    only in ours      SURF BLOCK                                 
    REAL    only in ours      SURF FUEL                                  
    REAL    only in ours      SURF OXIDIZER                              
    REAL    only in ours      OBST BLOCK XB -0.35,0.35,-0.475,0.475,-0.1,0 
    REAL    only in ours      OBST BLOCK XB -0.075,0.075,-0.3,0.3,0,0.005 
    REAL    only in ours      VENT OXIDIZER XB -0.25,0.25,-0.375,0.375,0,0 
    REAL    only in ours      VENT FUEL XB -0.025,0.025,-0.25,0.25,0.005,0.005 
    REAL    only in ours      VENT OPEN XB -1.1,-1.1,-0.5,0.5,0,0.5      
    REAL    only in ours      VENT OPEN XB 1.1,1.1,-0.5,0.5,0,0.5        
    REAL    only in ours      VENT OPEN XB -1.1,1.1,-0.5,-0.5,0,0.5      
    REAL    only in ours      VENT OPEN XB -1.1,1.1,0.5,0.5,0,0.5        
    REAL    only in ours      DEVC RADIOMETER                            
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC O2_125MM                              
    REAL    only in ours      DEVC O2_250MM                              
    REAL    only in ours      RAMP O2_RAMP                               
    REAL    only in ours      RAMP N2_RAMP                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP

## propane_dx_1p25cm.fds  -  91 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=34,24,24 ours=176,80,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.425,0,-0.3,0,-0.0125,0.2875 ours=-1.1,1.1,-0.5,0.5,-0.1,0.5
    REAL    only in reference MULT M2                                    
    REAL    only in reference MESH#2                                     
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    reference only    DUMP                                       DT_HRR=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=400 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=12
    REAL    reference only    REAC#1 PROPANE                             AIT_EXCLUSION_ZONE=-0.3,0.3,-0.05,0.05,-0.05,0.15
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    ours only         REAC#1 PROPANE                             CRITICAL_FLAME_TEMPERATURE=1447
    REAL    differs           REAC#1 PROPANE                             RADIATIVE_FRACTION: ref=0 ours=0.3
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF BURNER                                
    REAL    only in reference SURF COFLOW                                
    REAL    only in reference OBST BURNER XB -0.25,0.25,-0.025,0.025,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,0.425,-0.3,-0.25,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,0.425,0.25,0.3,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,-0.375,-0.25,0.25,-0.0125,0 
    REAL    only in reference OBST INERT XB 0.375,0.425,-0.25,0.25,-0.0125,0 
    REAL    only in reference MATL KAOWOOL                               
    REAL    only in reference SURF CERAMIC BOARD                         
    REAL    only in reference VENT CERAMIC BOARD XB -0.3,0.3,-0.075,0.075,-0.0124,-0.0124 
    REAL    only in reference VENT COFLOW XB -0.375,0.375,-0.25,0.25,-0.0125,-0.0125 
    REAL    only in reference SURF HEAT FLUX WALL                        
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT HEAT FLUX WALL MB YMAX                
    REAL    only in reference VENT HEAT FLUX WALL MB YMIN                
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference SLCF PBY=0.001 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=-0.99 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.99 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=PROPANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC XO2                                   
    REAL    only in reference DEVC QRAD1                                 
    REAL    only in reference DEVC QRAD2                                 
    REAL    only in reference DEVC LF                                    
    REAL    only in reference CTRL PCT                                   
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC T_125                                 
    REAL    only in reference DEVC TC_125                                
    REAL    only in reference DEVC XO2_125                               
    REAL    only in reference DEVC T_250                                 
    REAL    only in reference DEVC TC_250                                
    REAL    only in reference DEVC XO2_250                               
    REAL    only in reference RAMP O2 RAMP                               
    REAL    only in reference RAMP N2 RAMP                               
    REAL    only in ours      MATL BLOCK                                 
    REAL    only in ours      SPEC OXYGEN                                
    REAL    only in ours      SURF BLOCK                                 
    REAL    only in ours      SURF FUEL                                  
    REAL    only in ours      SURF OXIDIZER                              
    REAL    only in ours      OBST BLOCK XB -0.35,0.35,-0.475,0.475,-0.1,0 
    REAL    only in ours      OBST BLOCK XB -0.075,0.075,-0.3,0.3,0,0.005 
    REAL    only in ours      VENT OXIDIZER XB -0.25,0.25,-0.375,0.375,0,0 
    REAL    only in ours      VENT FUEL XB -0.025,0.025,-0.25,0.25,0.005,0.005 
    REAL    only in ours      VENT OPEN XB -1.1,-1.1,-0.5,0.5,0,0.5      
    REAL    only in ours      VENT OPEN XB 1.1,1.1,-0.5,0.5,0,0.5        
    REAL    only in ours      VENT OPEN XB -1.1,1.1,-0.5,-0.5,0,0.5      
    REAL    only in ours      VENT OPEN XB -1.1,1.1,0.5,0.5,0,0.5        
    REAL    only in ours      DEVC RADIOMETER                            
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC O2_125MM                              
    REAL    only in ours      DEVC O2_250MM                              
    REAL    only in ours      RAMP O2_RAMP                               
    REAL    only in ours      RAMP N2_RAMP                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP

## propane_dx_p3125cm.fds  -  94 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    reference only    MESH#1                                     COLOR=BLUE
    REAL    differs           MESH#1                                     IJK: ref=32,32,32 ours=704,320,192
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.425,-0.31875,-0.1,0,-0.0125,0.0875 ours=-1.1,1.1,-0.5,0.5,-0.1,0.5
    REAL    only in reference MULT M2                                    
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT M3                                    
    REAL    only in reference MESH#3                                     
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    reference only    DUMP                                       DT_HRR=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=400 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=12
    REAL    reference only    REAC#1 PROPANE                             AIT_EXCLUSION_ZONE=-0.3,0.3,-0.05,0.05,-0.05,0.15
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    ours only         REAC#1 PROPANE                             CRITICAL_FLAME_TEMPERATURE=1447
    REAL    differs           REAC#1 PROPANE                             RADIATIVE_FRACTION: ref=0 ours=0.3
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF BURNER                                
    REAL    only in reference SURF COFLOW                                
    REAL    only in reference OBST BURNER XB -0.25,0.25,-0.025,0.025,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,0.425,-0.3,-0.25,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,0.425,0.25,0.3,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,-0.375,-0.25,0.25,-0.0125,0 
    REAL    only in reference OBST INERT XB 0.375,0.425,-0.25,0.25,-0.0125,0 
    REAL    only in reference MATL KAOWOOL                               
    REAL    only in reference SURF CERAMIC BOARD                         
    REAL    only in reference VENT CERAMIC BOARD XB -0.3,0.3,-0.075,0.075,-0.0124,-0.0124 
    REAL    only in reference VENT COFLOW XB -0.375,0.375,-0.25,0.25,-0.0125,-0.0125 
    REAL    only in reference SURF HEAT FLUX WALL                        
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT HEAT FLUX WALL MB YMAX                
    REAL    only in reference VENT HEAT FLUX WALL MB YMIN                
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference SLCF PBY=0.001 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=-0.99 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.99 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=PROPANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC XO2                                   
    REAL    only in reference DEVC QRAD1                                 
    REAL    only in reference DEVC QRAD2                                 
    REAL    only in reference DEVC LF                                    
    REAL    only in reference CTRL PCT                                   
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC T_125                                 
    REAL    only in reference DEVC TC_125                                
    REAL    only in reference DEVC XO2_125                               
    REAL    only in reference DEVC T_250                                 
    REAL    only in reference DEVC TC_250                                
    REAL    only in reference DEVC XO2_250                               
    REAL    only in reference RAMP O2 RAMP                               
    REAL    only in reference RAMP N2 RAMP                               
    REAL    only in ours      MATL BLOCK                                 
    REAL    only in ours      SPEC OXYGEN                                
    REAL    only in ours      SURF BLOCK                                 
    REAL    only in ours      SURF FUEL                                  
    REAL    only in ours      SURF OXIDIZER                              
    REAL    only in ours      OBST BLOCK XB -0.35,0.35,-0.475,0.475,-0.1,0 
    REAL    only in ours      OBST BLOCK XB -0.075,0.075,-0.3,0.3,0,0.005 
    REAL    only in ours      VENT OXIDIZER XB -0.25,0.25,-0.375,0.375,0,0 
    REAL    only in ours      VENT FUEL XB -0.025,0.025,-0.25,0.25,0.005,0.005 
    REAL    only in ours      VENT OPEN XB -1.1,-1.1,-0.5,0.5,0,0.5      
    REAL    only in ours      VENT OPEN XB 1.1,1.1,-0.5,0.5,0,0.5        
    REAL    only in ours      VENT OPEN XB -1.1,1.1,-0.5,-0.5,0,0.5      
    REAL    only in ours      VENT OPEN XB -1.1,1.1,0.5,0.5,0,0.5        
    REAL    only in ours      DEVC RADIOMETER                            
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC O2_125MM                              
    REAL    only in ours      DEVC O2_250MM                              
    REAL    only in ours      RAMP O2_RAMP                               
    REAL    only in ours      RAMP N2_RAMP                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP

## propane_dx_p625cm.fds  -  91 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=32,24,24 ours=352,160,96
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.425,-0.2125,-0.3,-0.15,-0.0125,0.1375 ours=-1.1,1.1,-0.5,0.5,-0.1,0.5
    REAL    only in reference MULT M2                                    
    REAL    only in reference MESH#2                                     
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    reference only    DUMP                                       DT_HRR=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=400 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=12
    REAL    reference only    REAC#1 PROPANE                             AIT_EXCLUSION_ZONE=-0.3,0.3,-0.05,0.05,-0.05,0.15
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    ours only         REAC#1 PROPANE                             CRITICAL_FLAME_TEMPERATURE=1447
    REAL    differs           REAC#1 PROPANE                             RADIATIVE_FRACTION: ref=0 ours=0.3
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF BURNER                                
    REAL    only in reference SURF COFLOW                                
    REAL    only in reference OBST BURNER XB -0.25,0.25,-0.025,0.025,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,0.425,-0.3,-0.25,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,0.425,0.25,0.3,-0.0125,0 
    REAL    only in reference OBST INERT XB -0.425,-0.375,-0.25,0.25,-0.0125,0 
    REAL    only in reference OBST INERT XB 0.375,0.425,-0.25,0.25,-0.0125,0 
    REAL    only in reference MATL KAOWOOL                               
    REAL    only in reference SURF CERAMIC BOARD                         
    REAL    only in reference VENT CERAMIC BOARD XB -0.3,0.3,-0.075,0.075,-0.0124,-0.0124 
    REAL    only in reference VENT COFLOW XB -0.375,0.375,-0.25,0.25,-0.0125,-0.0125 
    REAL    only in reference SURF HEAT FLUX WALL                        
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT HEAT FLUX WALL MB YMAX                
    REAL    only in reference VENT HEAT FLUX WALL MB YMIN                
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference SLCF PBY=0.001 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=-0.99 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.99 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=PROPANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC XO2                                   
    REAL    only in reference DEVC QRAD1                                 
    REAL    only in reference DEVC QRAD2                                 
    REAL    only in reference DEVC LF                                    
    REAL    only in reference CTRL PCT                                   
    REAL    only in reference DEVC L_F                                   
    REAL    only in reference DEVC T_125                                 
    REAL    only in reference DEVC TC_125                                
    REAL    only in reference DEVC XO2_125                               
    REAL    only in reference DEVC T_250                                 
    REAL    only in reference DEVC TC_250                                
    REAL    only in reference DEVC XO2_250                               
    REAL    only in reference RAMP O2 RAMP                               
    REAL    only in reference RAMP N2 RAMP                               
    REAL    only in ours      MATL BLOCK                                 
    REAL    only in ours      SPEC OXYGEN                                
    REAL    only in ours      SURF BLOCK                                 
    REAL    only in ours      SURF FUEL                                  
    REAL    only in ours      SURF OXIDIZER                              
    REAL    only in ours      OBST BLOCK XB -0.35,0.35,-0.475,0.475,-0.1,0 
    REAL    only in ours      OBST BLOCK XB -0.075,0.075,-0.3,0.3,0,0.005 
    REAL    only in ours      VENT OXIDIZER XB -0.25,0.25,-0.375,0.375,0,0 
    REAL    only in ours      VENT FUEL XB -0.025,0.025,-0.25,0.25,0.005,0.005 
    REAL    only in ours      VENT OPEN XB -1.1,-1.1,-0.5,0.5,0,0.5      
    REAL    only in ours      VENT OPEN XB 1.1,1.1,-0.5,0.5,0,0.5        
    REAL    only in ours      VENT OPEN XB -1.1,1.1,-0.5,-0.5,0,0.5      
    REAL    only in ours      VENT OPEN XB -1.1,1.1,0.5,0.5,0,0.5        
    REAL    only in ours      DEVC RADIOMETER                            
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC O2_125MM                              
    REAL    only in ours      DEVC O2_250MM                              
    REAL    only in ours      RAMP O2_RAMP                               
    REAL    only in ours      RAMP N2_RAMP                               
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
