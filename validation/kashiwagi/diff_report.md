# Kashiwagi_Gasification: FireTwins-generated vs firemodels/fds Validation input files

## pine_10p5O2_25.fds  -  125 real, 8 benign

    REAL    differs           HEAD                                       CHID: ref=PINE_10P5O2_25_1C ours=PINE_10P5O2_25
    REAL    differs           MESH#1                                     XB: ref=-0.028,0.048,-0.038,0.038,-0.038,0.038 ours=0,0.076,0,0.076,0,0.076
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    reference only    MISC                                       TEST_NEW_CHAR_MODEL=True
    REAL    reference only    RADI                                       ANGLE_INCREMENT=1
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=1
    REAL    only in reference VENT INFLOW MB ZMIN                        
    REAL    only in reference SURF INFLOW                                
    REAL    only in reference SURF SAMPLE                                
    REAL    only in reference SURF EXPOSED SAMPLE                        
    REAL    only in reference SURF DEFAULT WALL                          
    REAL    only in reference OBST EXPOSED SAMPLE XB 0,0.038,-0.019,0.019,-0.019,0.019 
    REAL    only in reference SPEC NITROGEN                              
    REAL    reference only    SPEC OXYGEN                                MASS_FRACTION_0=0.115
    REAL    only in reference SPEC CARBON MONOXIDE                       
    REAL    only in reference SPEC FUEL VAPOR                            
    REAL    ours only         MATL MOISTURE                              EMISSIVITY=1
    REAL    reference only    MATL MOISTURE                              N_T=0
    REAL    reference only    MATL PINE                                  ADJUST_H=False
    REAL    differs           MATL PINE                                  CONDUCTIVITY_RAMP: ref=K DRY WOOD ours=K_PINE
    REAL    ours only         MATL PINE                                  EMISSIVITY=1
    REAL    reference only    MATL PINE                                  MATL_ID(1,2)=CHAR
    REAL    ours only         MATL PINE                                  MATL_ID(2,1)=CHAR
    REAL    reference only    MATL PINE                                  NU_MATL(1,2)=0.3
    REAL    ours only         MATL PINE                                  NU_MATL(2,1)=0.3
    REAL    reference only    MATL PINE                                  NU_SPEC(1:2,2)=-0.5,1.2
    REAL    ours only         MATL PINE                                  NU_SPEC(2,1)=1.2
    REAL    ours only         MATL PINE                                  NU_SPEC(2,2)=-0.5
    REAL    reference only    MATL PINE                                  N_O2=0,0.7
    REAL    ours only         MATL PINE                                  N_O2(2)=0.7
    REAL    reference only    MATL PINE                                  N_T=0,0
    REAL    ours only         MATL PINE                                  SPECIFIC_HEAT=2.5
    REAL    reference only    MATL PINE                                  SPECIFIC_HEAT_RAMP=C_V DRY WOOD
    REAL    reference only    MATL PINE                                  SPEC_ID(1:2,2)=OXYGEN,FUEL VAPOR
    REAL    ours only         MATL PINE                                  SPEC_ID(2,1)=FUEL VAPOR
    REAL    ours only         MATL PINE                                  SPEC_ID(2,2)=OXYGEN
    REAL    reference only    MATL CHAR                                  ADJUST_H=False
    REAL    differs           MATL CHAR                                  CONDUCTIVITY_RAMP: ref=K + K_R CHAR ours=K_CHAR
    REAL    ours only         MATL CHAR                                  EMISSIVITY=1
    REAL    reference only    MATL CHAR                                  GAS_DIFFUSION_DEPTH=0.001
    REAL    ours only         MATL CHAR                                  NU_SPEC=3.66
    REAL    ours only         MATL CHAR                                  NU_SPEC(1,2)=-2.67
    REAL    reference only    MATL CHAR                                  NU_SPEC(1:2,1)=-2.67,3.66
    REAL    ours only         MATL CHAR                                  SPECIFIC_HEAT=1.5
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=C_V CHAR
    REAL    ours only         MATL CHAR                                  SPEC_ID=CARBON DIOXIDE
    REAL    ours only         MATL CHAR                                  SPEC_ID(1,2)=OXYGEN
    REAL    reference only    MATL CHAR                                  SPEC_ID(1:2,1)=OXYGEN,CARBON DIOXIDE
    REAL    differs           MATL ASH                                   CONDUCTIVITY_RAMP: ref=K + K_R ASH ours=K_ASH
    REAL    ours only         MATL ASH                                   EMISSIVITY=1
    REAL    ours only         MATL ASH                                   SPECIFIC_HEAT=1.5
    REAL    reference only    MATL ASH                                   SPECIFIC_HEAT_RAMP=C_V ASH
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in reference BNDF#7                                     
    REAL    only in reference BNDF#8                                     
    REAL    only in reference BNDF#9                                     
    REAL    only in reference BNDF#10                                    
    REAL    only in reference BNDF#11                                    
    REAL    only in reference BNDF#12                                    
    REAL    only in reference BNDF#13                                    
    REAL    only in reference DEVC MF                                    
    REAL    only in reference DEVC NORM MF O2                            
    REAL    only in reference DEVC NORM MF CO2                           
    REAL    only in reference DEVC NORM MASS O2 CONSUMED                 
    REAL    only in reference DEVC NORM MASS CO2 PRODUCED                
    REAL    ours only         DEVC MASS                                  IOR=-1
    REAL    reference only    DEVC MASS                                  SMOOTHING_TIME=10
    REAL    reference only    DEVC MASS                                  SPATIAL_STATISTIC=SURFACE INTEGRAL
    REAL    reference only    DEVC MASS                                  SURF_ID=EXPOSED SAMPLE
    REAL    reference only    DEVC MASS                                  XB=-0.028,0.048,-0.038,0.038,-0.038,0.038
    REAL    ours only         DEVC MASS                                  XYZ=0.019,0.038,0.038
    REAL    only in reference DEVC NORM MASS ASH PRODUCED                
    REAL    only in reference CTRL PID WT LOSS                           
    REAL    only in reference DEVC WT LOSS MF                            
    REAL    only in reference DEVC T0MM                                  
    REAL    only in reference DEVC T5MM                                  
    REAL    only in reference DEVC T10MM                                 
    REAL    only in reference DEVC T15MM                                 
    REAL    only in reference DEVC T38MM                                 
    REAL    only in reference PROF TX                                    
    REAL    only in reference PROF MOISTUREX                             
    REAL    only in reference PROF PINEX                                 
    REAL    only in reference PROF CHARX                                 
    REAL    only in reference PROF ASHX                                  
    REAL    only in reference PROF O2X                                   
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference RAMP K DRY WOOD                            
    REAL    only in reference RAMP C_V DRY WOOD                          
    REAL    only in reference RAMP K + K_R CHAR                          
    REAL    only in reference RAMP C_V CHAR                              
    REAL    only in reference RAMP K + K_R ASH                           
    REAL    only in reference RAMP C_V ASH                               
    REAL    only in ours      REAC#1 FUEL VAPOR                          
    REAL    only in ours      SURF BLOCK                                 
    REAL    only in ours      SURF LATERAL                               
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      OBST BLOCK XB 0.019,0.057,0.019,0.057,0.019,0.057 
    REAL    only in ours      VENT LATERAL MB XMIN                       
    REAL    only in ours      VENT LATERAL MB XMAX                       
    REAL    only in ours      VENT LATERAL MB YMIN                       
    REAL    only in ours      VENT LATERAL MB YMAX                       
    REAL    only in ours      VENT COFLOW MB ZMIN                        
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      RAMP K_PINE                                
    REAL    only in ours      RAMP K_CHAR                                
    REAL    only in ours      RAMP K_ASH                                 
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=TOP

## pine_10p5O2_40.fds  -  125 real, 8 benign

    REAL    differs           HEAD                                       CHID: ref=PINE_10P5O2_40_1C ours=PINE_10P5O2_40
    REAL    differs           MESH#1                                     XB: ref=-0.028,0.048,-0.038,0.038,-0.038,0.038 ours=0,0.076,0,0.076,0,0.076
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    reference only    MISC                                       TEST_NEW_CHAR_MODEL=True
    REAL    reference only    RADI                                       ANGLE_INCREMENT=1
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=1
    REAL    only in reference VENT INFLOW MB ZMIN                        
    REAL    only in reference SURF INFLOW                                
    REAL    only in reference SURF SAMPLE                                
    REAL    only in reference SURF EXPOSED SAMPLE                        
    REAL    only in reference SURF DEFAULT WALL                          
    REAL    only in reference OBST EXPOSED SAMPLE XB 0,0.038,-0.019,0.019,-0.019,0.019 
    REAL    only in reference SPEC NITROGEN                              
    REAL    reference only    SPEC OXYGEN                                MASS_FRACTION_0=0.115
    REAL    only in reference SPEC CARBON MONOXIDE                       
    REAL    only in reference SPEC FUEL VAPOR                            
    REAL    ours only         MATL MOISTURE                              EMISSIVITY=1
    REAL    reference only    MATL MOISTURE                              N_T=0
    REAL    reference only    MATL PINE                                  ADJUST_H=False
    REAL    differs           MATL PINE                                  CONDUCTIVITY_RAMP: ref=K DRY WOOD ours=K_PINE
    REAL    ours only         MATL PINE                                  EMISSIVITY=1
    REAL    reference only    MATL PINE                                  MATL_ID(1,2)=CHAR
    REAL    ours only         MATL PINE                                  MATL_ID(2,1)=CHAR
    REAL    reference only    MATL PINE                                  NU_MATL(1,2)=0.3
    REAL    ours only         MATL PINE                                  NU_MATL(2,1)=0.3
    REAL    reference only    MATL PINE                                  NU_SPEC(1:2,2)=-0.5,1.2
    REAL    ours only         MATL PINE                                  NU_SPEC(2,1)=1.2
    REAL    ours only         MATL PINE                                  NU_SPEC(2,2)=-0.5
    REAL    reference only    MATL PINE                                  N_O2=0,0.7
    REAL    ours only         MATL PINE                                  N_O2(2)=0.7
    REAL    reference only    MATL PINE                                  N_T=0,0
    REAL    ours only         MATL PINE                                  SPECIFIC_HEAT=2.5
    REAL    reference only    MATL PINE                                  SPECIFIC_HEAT_RAMP=C_V DRY WOOD
    REAL    reference only    MATL PINE                                  SPEC_ID(1:2,2)=OXYGEN,FUEL VAPOR
    REAL    ours only         MATL PINE                                  SPEC_ID(2,1)=FUEL VAPOR
    REAL    ours only         MATL PINE                                  SPEC_ID(2,2)=OXYGEN
    REAL    reference only    MATL CHAR                                  ADJUST_H=False
    REAL    differs           MATL CHAR                                  CONDUCTIVITY_RAMP: ref=K + K_R CHAR ours=K_CHAR
    REAL    ours only         MATL CHAR                                  EMISSIVITY=1
    REAL    reference only    MATL CHAR                                  GAS_DIFFUSION_DEPTH=0.001
    REAL    ours only         MATL CHAR                                  NU_SPEC=3.66
    REAL    ours only         MATL CHAR                                  NU_SPEC(1,2)=-2.67
    REAL    reference only    MATL CHAR                                  NU_SPEC(1:2,1)=-2.67,3.66
    REAL    ours only         MATL CHAR                                  SPECIFIC_HEAT=1.5
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=C_V CHAR
    REAL    ours only         MATL CHAR                                  SPEC_ID=CARBON DIOXIDE
    REAL    ours only         MATL CHAR                                  SPEC_ID(1,2)=OXYGEN
    REAL    reference only    MATL CHAR                                  SPEC_ID(1:2,1)=OXYGEN,CARBON DIOXIDE
    REAL    differs           MATL ASH                                   CONDUCTIVITY_RAMP: ref=K + K_R ASH ours=K_ASH
    REAL    ours only         MATL ASH                                   EMISSIVITY=1
    REAL    ours only         MATL ASH                                   SPECIFIC_HEAT=1.5
    REAL    reference only    MATL ASH                                   SPECIFIC_HEAT_RAMP=C_V ASH
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in reference BNDF#7                                     
    REAL    only in reference BNDF#8                                     
    REAL    only in reference BNDF#9                                     
    REAL    only in reference BNDF#10                                    
    REAL    only in reference BNDF#11                                    
    REAL    only in reference BNDF#12                                    
    REAL    only in reference BNDF#13                                    
    REAL    only in reference DEVC MF                                    
    REAL    only in reference DEVC NORM MF O2                            
    REAL    only in reference DEVC NORM MF CO2                           
    REAL    only in reference DEVC NORM MASS O2 CONSUMED                 
    REAL    only in reference DEVC NORM MASS CO2 PRODUCED                
    REAL    ours only         DEVC MASS                                  IOR=-1
    REAL    reference only    DEVC MASS                                  SMOOTHING_TIME=10
    REAL    reference only    DEVC MASS                                  SPATIAL_STATISTIC=SURFACE INTEGRAL
    REAL    reference only    DEVC MASS                                  SURF_ID=EXPOSED SAMPLE
    REAL    reference only    DEVC MASS                                  XB=-0.028,0.048,-0.038,0.038,-0.038,0.038
    REAL    ours only         DEVC MASS                                  XYZ=0.019,0.038,0.038
    REAL    only in reference DEVC NORM MASS ASH PRODUCED                
    REAL    only in reference CTRL PID WT LOSS                           
    REAL    only in reference DEVC WT LOSS MF                            
    REAL    only in reference DEVC T0MM                                  
    REAL    only in reference DEVC T5MM                                  
    REAL    only in reference DEVC T10MM                                 
    REAL    only in reference DEVC T15MM                                 
    REAL    only in reference DEVC T38MM                                 
    REAL    only in reference PROF TX                                    
    REAL    only in reference PROF MOISTUREX                             
    REAL    only in reference PROF PINEX                                 
    REAL    only in reference PROF CHARX                                 
    REAL    only in reference PROF ASHX                                  
    REAL    only in reference PROF O2X                                   
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference RAMP K DRY WOOD                            
    REAL    only in reference RAMP C_V DRY WOOD                          
    REAL    only in reference RAMP K + K_R CHAR                          
    REAL    only in reference RAMP C_V CHAR                              
    REAL    only in reference RAMP K + K_R ASH                           
    REAL    only in reference RAMP C_V ASH                               
    REAL    only in ours      REAC#1 FUEL VAPOR                          
    REAL    only in ours      SURF BLOCK                                 
    REAL    only in ours      SURF LATERAL                               
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      OBST BLOCK XB 0.019,0.057,0.019,0.057,0.019,0.057 
    REAL    only in ours      VENT LATERAL MB XMIN                       
    REAL    only in ours      VENT LATERAL MB XMAX                       
    REAL    only in ours      VENT LATERAL MB YMIN                       
    REAL    only in ours      VENT LATERAL MB YMAX                       
    REAL    only in ours      VENT COFLOW MB ZMIN                        
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      RAMP K_PINE                                
    REAL    only in ours      RAMP K_CHAR                                
    REAL    only in ours      RAMP K_ASH                                 
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=TOP

## pine_21O2_25.fds  -  125 real, 8 benign

    REAL    differs           HEAD                                       CHID: ref=PINE_21O2_25_1C ours=PINE_21O2_25
    REAL    differs           MESH#1                                     XB: ref=-0.028,0.048,-0.038,0.038,-0.038,0.038 ours=0,0.076,0,0.076,0,0.076
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    reference only    MISC                                       TEST_NEW_CHAR_MODEL=True
    REAL    reference only    RADI                                       ANGLE_INCREMENT=1
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=1
    REAL    only in reference VENT INFLOW MB ZMIN                        
    REAL    only in reference SURF INFLOW                                
    REAL    only in reference SURF SAMPLE                                
    REAL    only in reference SURF EXPOSED SAMPLE                        
    REAL    only in reference SURF DEFAULT WALL                          
    REAL    only in reference OBST EXPOSED SAMPLE XB 0,0.038,-0.019,0.019,-0.019,0.019 
    REAL    only in reference SPEC NITROGEN                              
    REAL    reference only    SPEC OXYGEN                                MASS_FRACTION_0=0.232
    REAL    only in reference SPEC CARBON MONOXIDE                       
    REAL    only in reference SPEC FUEL VAPOR                            
    REAL    ours only         MATL MOISTURE                              EMISSIVITY=1
    REAL    reference only    MATL MOISTURE                              N_T=0
    REAL    reference only    MATL PINE                                  ADJUST_H=False
    REAL    differs           MATL PINE                                  CONDUCTIVITY_RAMP: ref=K DRY WOOD ours=K_PINE
    REAL    ours only         MATL PINE                                  EMISSIVITY=1
    REAL    reference only    MATL PINE                                  MATL_ID(1,2)=CHAR
    REAL    ours only         MATL PINE                                  MATL_ID(2,1)=CHAR
    REAL    reference only    MATL PINE                                  NU_MATL(1,2)=0.3
    REAL    ours only         MATL PINE                                  NU_MATL(2,1)=0.3
    REAL    reference only    MATL PINE                                  NU_SPEC(1:2,2)=-0.5,1.2
    REAL    ours only         MATL PINE                                  NU_SPEC(2,1)=1.2
    REAL    ours only         MATL PINE                                  NU_SPEC(2,2)=-0.5
    REAL    reference only    MATL PINE                                  N_O2=0,0.7
    REAL    ours only         MATL PINE                                  N_O2(2)=0.7
    REAL    reference only    MATL PINE                                  N_T=0,0
    REAL    ours only         MATL PINE                                  SPECIFIC_HEAT=2.5
    REAL    reference only    MATL PINE                                  SPECIFIC_HEAT_RAMP=C_V DRY WOOD
    REAL    reference only    MATL PINE                                  SPEC_ID(1:2,2)=OXYGEN,FUEL VAPOR
    REAL    ours only         MATL PINE                                  SPEC_ID(2,1)=FUEL VAPOR
    REAL    ours only         MATL PINE                                  SPEC_ID(2,2)=OXYGEN
    REAL    reference only    MATL CHAR                                  ADJUST_H=False
    REAL    differs           MATL CHAR                                  CONDUCTIVITY_RAMP: ref=K + K_R CHAR ours=K_CHAR
    REAL    ours only         MATL CHAR                                  EMISSIVITY=1
    REAL    reference only    MATL CHAR                                  GAS_DIFFUSION_DEPTH=0.001
    REAL    ours only         MATL CHAR                                  NU_SPEC=3.66
    REAL    ours only         MATL CHAR                                  NU_SPEC(1,2)=-2.67
    REAL    reference only    MATL CHAR                                  NU_SPEC(1:2,1)=-2.67,3.66
    REAL    ours only         MATL CHAR                                  SPECIFIC_HEAT=1.5
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=C_V CHAR
    REAL    ours only         MATL CHAR                                  SPEC_ID=CARBON DIOXIDE
    REAL    ours only         MATL CHAR                                  SPEC_ID(1,2)=OXYGEN
    REAL    reference only    MATL CHAR                                  SPEC_ID(1:2,1)=OXYGEN,CARBON DIOXIDE
    REAL    differs           MATL ASH                                   CONDUCTIVITY_RAMP: ref=K + K_R ASH ours=K_ASH
    REAL    ours only         MATL ASH                                   EMISSIVITY=1
    REAL    ours only         MATL ASH                                   SPECIFIC_HEAT=1.5
    REAL    reference only    MATL ASH                                   SPECIFIC_HEAT_RAMP=C_V ASH
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in reference BNDF#7                                     
    REAL    only in reference BNDF#8                                     
    REAL    only in reference BNDF#9                                     
    REAL    only in reference BNDF#10                                    
    REAL    only in reference BNDF#11                                    
    REAL    only in reference BNDF#12                                    
    REAL    only in reference BNDF#13                                    
    REAL    only in reference DEVC MF                                    
    REAL    only in reference DEVC NORM MF O2                            
    REAL    only in reference DEVC NORM MF CO2                           
    REAL    only in reference DEVC NORM MASS O2 CONSUMED                 
    REAL    only in reference DEVC NORM MASS CO2 PRODUCED                
    REAL    ours only         DEVC MASS                                  IOR=-1
    REAL    reference only    DEVC MASS                                  SMOOTHING_TIME=10
    REAL    reference only    DEVC MASS                                  SPATIAL_STATISTIC=SURFACE INTEGRAL
    REAL    reference only    DEVC MASS                                  SURF_ID=EXPOSED SAMPLE
    REAL    reference only    DEVC MASS                                  XB=-0.028,0.048,-0.038,0.038,-0.038,0.038
    REAL    ours only         DEVC MASS                                  XYZ=0.019,0.038,0.038
    REAL    only in reference DEVC NORM MASS ASH PRODUCED                
    REAL    only in reference CTRL PID WT LOSS                           
    REAL    only in reference DEVC WT LOSS MF                            
    REAL    only in reference DEVC T0MM                                  
    REAL    only in reference DEVC T5MM                                  
    REAL    only in reference DEVC T10MM                                 
    REAL    only in reference DEVC T15MM                                 
    REAL    only in reference DEVC T38MM                                 
    REAL    only in reference PROF TX                                    
    REAL    only in reference PROF MOISTUREX                             
    REAL    only in reference PROF PINEX                                 
    REAL    only in reference PROF CHARX                                 
    REAL    only in reference PROF ASHX                                  
    REAL    only in reference PROF O2X                                   
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference RAMP K DRY WOOD                            
    REAL    only in reference RAMP C_V DRY WOOD                          
    REAL    only in reference RAMP K + K_R CHAR                          
    REAL    only in reference RAMP C_V CHAR                              
    REAL    only in reference RAMP K + K_R ASH                           
    REAL    only in reference RAMP C_V ASH                               
    REAL    only in ours      REAC#1 FUEL VAPOR                          
    REAL    only in ours      SURF BLOCK                                 
    REAL    only in ours      SURF LATERAL                               
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      OBST BLOCK XB 0.019,0.057,0.019,0.057,0.019,0.057 
    REAL    only in ours      VENT LATERAL MB XMIN                       
    REAL    only in ours      VENT LATERAL MB XMAX                       
    REAL    only in ours      VENT LATERAL MB YMIN                       
    REAL    only in ours      VENT LATERAL MB YMAX                       
    REAL    only in ours      VENT COFLOW MB ZMIN                        
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      RAMP K_PINE                                
    REAL    only in ours      RAMP K_CHAR                                
    REAL    only in ours      RAMP K_ASH                                 
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=TOP

## pine_21O2_40.fds  -  125 real, 8 benign

    REAL    differs           HEAD                                       CHID: ref=PINE_21O2_40_1C ours=PINE_21O2_40
    REAL    differs           MESH#1                                     XB: ref=-0.028,0.048,-0.038,0.038,-0.038,0.038 ours=0,0.076,0,0.076,0,0.076
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    reference only    MISC                                       TEST_NEW_CHAR_MODEL=True
    REAL    reference only    RADI                                       ANGLE_INCREMENT=1
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=1
    REAL    only in reference VENT INFLOW MB ZMIN                        
    REAL    only in reference SURF INFLOW                                
    REAL    only in reference SURF SAMPLE                                
    REAL    only in reference SURF EXPOSED SAMPLE                        
    REAL    only in reference SURF DEFAULT WALL                          
    REAL    only in reference OBST EXPOSED SAMPLE XB 0,0.038,-0.019,0.019,-0.019,0.019 
    REAL    only in reference SPEC NITROGEN                              
    REAL    reference only    SPEC OXYGEN                                MASS_FRACTION_0=0.232
    REAL    only in reference SPEC CARBON MONOXIDE                       
    REAL    only in reference SPEC FUEL VAPOR                            
    REAL    ours only         MATL MOISTURE                              EMISSIVITY=1
    REAL    reference only    MATL MOISTURE                              N_T=0
    REAL    reference only    MATL PINE                                  ADJUST_H=False
    REAL    differs           MATL PINE                                  CONDUCTIVITY_RAMP: ref=K DRY WOOD ours=K_PINE
    REAL    ours only         MATL PINE                                  EMISSIVITY=1
    REAL    reference only    MATL PINE                                  MATL_ID(1,2)=CHAR
    REAL    ours only         MATL PINE                                  MATL_ID(2,1)=CHAR
    REAL    reference only    MATL PINE                                  NU_MATL(1,2)=0.3
    REAL    ours only         MATL PINE                                  NU_MATL(2,1)=0.3
    REAL    reference only    MATL PINE                                  NU_SPEC(1:2,2)=-0.5,1.2
    REAL    ours only         MATL PINE                                  NU_SPEC(2,1)=1.2
    REAL    ours only         MATL PINE                                  NU_SPEC(2,2)=-0.5
    REAL    reference only    MATL PINE                                  N_O2=0,0.7
    REAL    ours only         MATL PINE                                  N_O2(2)=0.7
    REAL    reference only    MATL PINE                                  N_T=0,0
    REAL    ours only         MATL PINE                                  SPECIFIC_HEAT=2.5
    REAL    reference only    MATL PINE                                  SPECIFIC_HEAT_RAMP=C_V DRY WOOD
    REAL    reference only    MATL PINE                                  SPEC_ID(1:2,2)=OXYGEN,FUEL VAPOR
    REAL    ours only         MATL PINE                                  SPEC_ID(2,1)=FUEL VAPOR
    REAL    ours only         MATL PINE                                  SPEC_ID(2,2)=OXYGEN
    REAL    reference only    MATL CHAR                                  ADJUST_H=False
    REAL    differs           MATL CHAR                                  CONDUCTIVITY_RAMP: ref=K + K_R CHAR ours=K_CHAR
    REAL    ours only         MATL CHAR                                  EMISSIVITY=1
    REAL    reference only    MATL CHAR                                  GAS_DIFFUSION_DEPTH=0.001
    REAL    ours only         MATL CHAR                                  NU_SPEC=3.66
    REAL    ours only         MATL CHAR                                  NU_SPEC(1,2)=-2.67
    REAL    reference only    MATL CHAR                                  NU_SPEC(1:2,1)=-2.67,3.66
    REAL    ours only         MATL CHAR                                  SPECIFIC_HEAT=1.5
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=C_V CHAR
    REAL    ours only         MATL CHAR                                  SPEC_ID=CARBON DIOXIDE
    REAL    ours only         MATL CHAR                                  SPEC_ID(1,2)=OXYGEN
    REAL    reference only    MATL CHAR                                  SPEC_ID(1:2,1)=OXYGEN,CARBON DIOXIDE
    REAL    differs           MATL ASH                                   CONDUCTIVITY_RAMP: ref=K + K_R ASH ours=K_ASH
    REAL    ours only         MATL ASH                                   EMISSIVITY=1
    REAL    ours only         MATL ASH                                   SPECIFIC_HEAT=1.5
    REAL    reference only    MATL ASH                                   SPECIFIC_HEAT_RAMP=C_V ASH
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in reference BNDF#7                                     
    REAL    only in reference BNDF#8                                     
    REAL    only in reference BNDF#9                                     
    REAL    only in reference BNDF#10                                    
    REAL    only in reference BNDF#11                                    
    REAL    only in reference BNDF#12                                    
    REAL    only in reference BNDF#13                                    
    REAL    only in reference DEVC MF                                    
    REAL    only in reference DEVC NORM MF O2                            
    REAL    only in reference DEVC NORM MF CO2                           
    REAL    only in reference DEVC NORM MASS O2 CONSUMED                 
    REAL    only in reference DEVC NORM MASS CO2 PRODUCED                
    REAL    ours only         DEVC MASS                                  IOR=-1
    REAL    reference only    DEVC MASS                                  SMOOTHING_TIME=10
    REAL    reference only    DEVC MASS                                  SPATIAL_STATISTIC=SURFACE INTEGRAL
    REAL    reference only    DEVC MASS                                  SURF_ID=EXPOSED SAMPLE
    REAL    reference only    DEVC MASS                                  XB=-0.028,0.048,-0.038,0.038,-0.038,0.038
    REAL    ours only         DEVC MASS                                  XYZ=0.019,0.038,0.038
    REAL    only in reference DEVC NORM MASS ASH PRODUCED                
    REAL    only in reference CTRL PID WT LOSS                           
    REAL    only in reference DEVC WT LOSS MF                            
    REAL    only in reference DEVC T0MM                                  
    REAL    only in reference DEVC T5MM                                  
    REAL    only in reference DEVC T10MM                                 
    REAL    only in reference DEVC T15MM                                 
    REAL    only in reference DEVC T38MM                                 
    REAL    only in reference PROF TX                                    
    REAL    only in reference PROF MOISTUREX                             
    REAL    only in reference PROF PINEX                                 
    REAL    only in reference PROF CHARX                                 
    REAL    only in reference PROF ASHX                                  
    REAL    only in reference PROF O2X                                   
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference RAMP K DRY WOOD                            
    REAL    only in reference RAMP C_V DRY WOOD                          
    REAL    only in reference RAMP K + K_R CHAR                          
    REAL    only in reference RAMP C_V CHAR                              
    REAL    only in reference RAMP K + K_R ASH                           
    REAL    only in reference RAMP C_V ASH                               
    REAL    only in ours      REAC#1 FUEL VAPOR                          
    REAL    only in ours      SURF BLOCK                                 
    REAL    only in ours      SURF LATERAL                               
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      OBST BLOCK XB 0.019,0.057,0.019,0.057,0.019,0.057 
    REAL    only in ours      VENT LATERAL MB XMIN                       
    REAL    only in ours      VENT LATERAL MB XMAX                       
    REAL    only in ours      VENT LATERAL MB YMIN                       
    REAL    only in ours      VENT LATERAL MB YMAX                       
    REAL    only in ours      VENT COFLOW MB ZMIN                        
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      RAMP K_PINE                                
    REAL    only in ours      RAMP K_CHAR                                
    REAL    only in ours      RAMP K_ASH                                 
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=TOP

## pine_N2_25.fds  -  125 real, 8 benign

    REAL    differs           HEAD                                       CHID: ref=PINE_N2_25_1C ours=PINE_N2_25
    REAL    differs           MESH#1                                     XB: ref=-0.028,0.048,-0.038,0.038,-0.038,0.038 ours=0,0.076,0,0.076,0,0.076
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    reference only    MISC                                       TEST_NEW_CHAR_MODEL=True
    REAL    reference only    RADI                                       ANGLE_INCREMENT=1
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=1
    REAL    only in reference VENT INFLOW MB ZMIN                        
    REAL    only in reference SURF INFLOW                                
    REAL    only in reference SURF SAMPLE                                
    REAL    only in reference SURF EXPOSED SAMPLE                        
    REAL    only in reference SURF DEFAULT WALL                          
    REAL    only in reference OBST EXPOSED SAMPLE XB 0,0.038,-0.019,0.019,-0.019,0.019 
    REAL    only in reference SPEC NITROGEN                              
    REAL    reference only    SPEC OXYGEN                                MASS_FRACTION_0=0
    REAL    only in reference SPEC CARBON MONOXIDE                       
    REAL    only in reference SPEC FUEL VAPOR                            
    REAL    ours only         MATL MOISTURE                              EMISSIVITY=1
    REAL    reference only    MATL MOISTURE                              N_T=0
    REAL    reference only    MATL PINE                                  ADJUST_H=False
    REAL    differs           MATL PINE                                  CONDUCTIVITY_RAMP: ref=K DRY WOOD ours=K_PINE
    REAL    ours only         MATL PINE                                  EMISSIVITY=1
    REAL    reference only    MATL PINE                                  MATL_ID(1,2)=CHAR
    REAL    ours only         MATL PINE                                  MATL_ID(2,1)=CHAR
    REAL    reference only    MATL PINE                                  NU_MATL(1,2)=0.3
    REAL    ours only         MATL PINE                                  NU_MATL(2,1)=0.3
    REAL    reference only    MATL PINE                                  NU_SPEC(1:2,2)=-0.5,1.2
    REAL    ours only         MATL PINE                                  NU_SPEC(2,1)=1.2
    REAL    ours only         MATL PINE                                  NU_SPEC(2,2)=-0.5
    REAL    reference only    MATL PINE                                  N_O2=0,0.7
    REAL    ours only         MATL PINE                                  N_O2(2)=0.7
    REAL    reference only    MATL PINE                                  N_T=0,0
    REAL    ours only         MATL PINE                                  SPECIFIC_HEAT=2.5
    REAL    reference only    MATL PINE                                  SPECIFIC_HEAT_RAMP=C_V DRY WOOD
    REAL    reference only    MATL PINE                                  SPEC_ID(1:2,2)=OXYGEN,FUEL VAPOR
    REAL    ours only         MATL PINE                                  SPEC_ID(2,1)=FUEL VAPOR
    REAL    ours only         MATL PINE                                  SPEC_ID(2,2)=OXYGEN
    REAL    reference only    MATL CHAR                                  ADJUST_H=False
    REAL    differs           MATL CHAR                                  CONDUCTIVITY_RAMP: ref=K + K_R CHAR ours=K_CHAR
    REAL    ours only         MATL CHAR                                  EMISSIVITY=1
    REAL    reference only    MATL CHAR                                  GAS_DIFFUSION_DEPTH=0.001
    REAL    ours only         MATL CHAR                                  NU_SPEC=3.66
    REAL    ours only         MATL CHAR                                  NU_SPEC(1,2)=-2.67
    REAL    reference only    MATL CHAR                                  NU_SPEC(1:2,1)=-2.67,3.66
    REAL    ours only         MATL CHAR                                  SPECIFIC_HEAT=1.5
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=C_V CHAR
    REAL    ours only         MATL CHAR                                  SPEC_ID=CARBON DIOXIDE
    REAL    ours only         MATL CHAR                                  SPEC_ID(1,2)=OXYGEN
    REAL    reference only    MATL CHAR                                  SPEC_ID(1:2,1)=OXYGEN,CARBON DIOXIDE
    REAL    differs           MATL ASH                                   CONDUCTIVITY_RAMP: ref=K + K_R ASH ours=K_ASH
    REAL    ours only         MATL ASH                                   EMISSIVITY=1
    REAL    ours only         MATL ASH                                   SPECIFIC_HEAT=1.5
    REAL    reference only    MATL ASH                                   SPECIFIC_HEAT_RAMP=C_V ASH
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in reference BNDF#7                                     
    REAL    only in reference BNDF#8                                     
    REAL    only in reference BNDF#9                                     
    REAL    only in reference BNDF#10                                    
    REAL    only in reference BNDF#11                                    
    REAL    only in reference BNDF#12                                    
    REAL    only in reference BNDF#13                                    
    REAL    only in reference DEVC MF                                    
    REAL    only in reference DEVC NORM MF O2                            
    REAL    only in reference DEVC NORM MF CO2                           
    REAL    only in reference DEVC NORM MASS O2 CONSUMED                 
    REAL    only in reference DEVC NORM MASS CO2 PRODUCED                
    REAL    ours only         DEVC MASS                                  IOR=-1
    REAL    reference only    DEVC MASS                                  SMOOTHING_TIME=10
    REAL    reference only    DEVC MASS                                  SPATIAL_STATISTIC=SURFACE INTEGRAL
    REAL    reference only    DEVC MASS                                  SURF_ID=EXPOSED SAMPLE
    REAL    reference only    DEVC MASS                                  XB=-0.028,0.048,-0.038,0.038,-0.038,0.038
    REAL    ours only         DEVC MASS                                  XYZ=0.019,0.038,0.038
    REAL    only in reference DEVC NORM MASS ASH PRODUCED                
    REAL    only in reference CTRL PID WT LOSS                           
    REAL    only in reference DEVC WT LOSS MF                            
    REAL    only in reference DEVC T0MM                                  
    REAL    only in reference DEVC T5MM                                  
    REAL    only in reference DEVC T10MM                                 
    REAL    only in reference DEVC T15MM                                 
    REAL    only in reference DEVC T38MM                                 
    REAL    only in reference PROF TX                                    
    REAL    only in reference PROF MOISTUREX                             
    REAL    only in reference PROF PINEX                                 
    REAL    only in reference PROF CHARX                                 
    REAL    only in reference PROF ASHX                                  
    REAL    only in reference PROF O2X                                   
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference RAMP K DRY WOOD                            
    REAL    only in reference RAMP C_V DRY WOOD                          
    REAL    only in reference RAMP K + K_R CHAR                          
    REAL    only in reference RAMP C_V CHAR                              
    REAL    only in reference RAMP K + K_R ASH                           
    REAL    only in reference RAMP C_V ASH                               
    REAL    only in ours      REAC#1 FUEL VAPOR                          
    REAL    only in ours      SURF BLOCK                                 
    REAL    only in ours      SURF LATERAL                               
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      OBST BLOCK XB 0.019,0.057,0.019,0.057,0.019,0.057 
    REAL    only in ours      VENT LATERAL MB XMIN                       
    REAL    only in ours      VENT LATERAL MB XMAX                       
    REAL    only in ours      VENT LATERAL MB YMIN                       
    REAL    only in ours      VENT LATERAL MB YMAX                       
    REAL    only in ours      VENT COFLOW MB ZMIN                        
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      RAMP K_PINE                                
    REAL    only in ours      RAMP K_CHAR                                
    REAL    only in ours      RAMP K_ASH                                 
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=TOP

## pine_N2_40.fds  -  125 real, 8 benign

    REAL    differs           HEAD                                       CHID: ref=PINE_N2_40_1C ours=PINE_N2_40
    REAL    differs           MESH#1                                     XB: ref=-0.028,0.048,-0.038,0.038,-0.038,0.038 ours=0,0.076,0,0.076,0,0.076
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_PROF=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    reference only    MISC                                       TEST_NEW_CHAR_MODEL=True
    REAL    reference only    RADI                                       ANGLE_INCREMENT=1
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=1
    REAL    only in reference VENT INFLOW MB ZMIN                        
    REAL    only in reference SURF INFLOW                                
    REAL    only in reference SURF SAMPLE                                
    REAL    only in reference SURF EXPOSED SAMPLE                        
    REAL    only in reference SURF DEFAULT WALL                          
    REAL    only in reference OBST EXPOSED SAMPLE XB 0,0.038,-0.019,0.019,-0.019,0.019 
    REAL    only in reference SPEC NITROGEN                              
    REAL    reference only    SPEC OXYGEN                                MASS_FRACTION_0=0
    REAL    only in reference SPEC CARBON MONOXIDE                       
    REAL    only in reference SPEC FUEL VAPOR                            
    REAL    ours only         MATL MOISTURE                              EMISSIVITY=1
    REAL    reference only    MATL MOISTURE                              N_T=0
    REAL    reference only    MATL PINE                                  ADJUST_H=False
    REAL    differs           MATL PINE                                  CONDUCTIVITY_RAMP: ref=K DRY WOOD ours=K_PINE
    REAL    ours only         MATL PINE                                  EMISSIVITY=1
    REAL    reference only    MATL PINE                                  MATL_ID(1,2)=CHAR
    REAL    ours only         MATL PINE                                  MATL_ID(2,1)=CHAR
    REAL    reference only    MATL PINE                                  NU_MATL(1,2)=0.3
    REAL    ours only         MATL PINE                                  NU_MATL(2,1)=0.3
    REAL    reference only    MATL PINE                                  NU_SPEC(1:2,2)=-0.5,1.2
    REAL    ours only         MATL PINE                                  NU_SPEC(2,1)=1.2
    REAL    ours only         MATL PINE                                  NU_SPEC(2,2)=-0.5
    REAL    reference only    MATL PINE                                  N_O2=0,0.7
    REAL    ours only         MATL PINE                                  N_O2(2)=0.7
    REAL    reference only    MATL PINE                                  N_T=0,0
    REAL    ours only         MATL PINE                                  SPECIFIC_HEAT=2.5
    REAL    reference only    MATL PINE                                  SPECIFIC_HEAT_RAMP=C_V DRY WOOD
    REAL    reference only    MATL PINE                                  SPEC_ID(1:2,2)=OXYGEN,FUEL VAPOR
    REAL    ours only         MATL PINE                                  SPEC_ID(2,1)=FUEL VAPOR
    REAL    ours only         MATL PINE                                  SPEC_ID(2,2)=OXYGEN
    REAL    reference only    MATL CHAR                                  ADJUST_H=False
    REAL    differs           MATL CHAR                                  CONDUCTIVITY_RAMP: ref=K + K_R CHAR ours=K_CHAR
    REAL    ours only         MATL CHAR                                  EMISSIVITY=1
    REAL    reference only    MATL CHAR                                  GAS_DIFFUSION_DEPTH=0.001
    REAL    ours only         MATL CHAR                                  NU_SPEC=3.66
    REAL    ours only         MATL CHAR                                  NU_SPEC(1,2)=-2.67
    REAL    reference only    MATL CHAR                                  NU_SPEC(1:2,1)=-2.67,3.66
    REAL    ours only         MATL CHAR                                  SPECIFIC_HEAT=1.5
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=C_V CHAR
    REAL    ours only         MATL CHAR                                  SPEC_ID=CARBON DIOXIDE
    REAL    ours only         MATL CHAR                                  SPEC_ID(1,2)=OXYGEN
    REAL    reference only    MATL CHAR                                  SPEC_ID(1:2,1)=OXYGEN,CARBON DIOXIDE
    REAL    differs           MATL ASH                                   CONDUCTIVITY_RAMP: ref=K + K_R ASH ours=K_ASH
    REAL    ours only         MATL ASH                                   EMISSIVITY=1
    REAL    ours only         MATL ASH                                   SPECIFIC_HEAT=1.5
    REAL    reference only    MATL ASH                                   SPECIFIC_HEAT_RAMP=C_V ASH
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in reference BNDF#7                                     
    REAL    only in reference BNDF#8                                     
    REAL    only in reference BNDF#9                                     
    REAL    only in reference BNDF#10                                    
    REAL    only in reference BNDF#11                                    
    REAL    only in reference BNDF#12                                    
    REAL    only in reference BNDF#13                                    
    REAL    only in reference DEVC MF                                    
    REAL    only in reference DEVC NORM MF O2                            
    REAL    only in reference DEVC NORM MF CO2                           
    REAL    only in reference DEVC NORM MASS O2 CONSUMED                 
    REAL    only in reference DEVC NORM MASS CO2 PRODUCED                
    REAL    ours only         DEVC MASS                                  IOR=-1
    REAL    reference only    DEVC MASS                                  SMOOTHING_TIME=10
    REAL    reference only    DEVC MASS                                  SPATIAL_STATISTIC=SURFACE INTEGRAL
    REAL    reference only    DEVC MASS                                  SURF_ID=EXPOSED SAMPLE
    REAL    reference only    DEVC MASS                                  XB=-0.028,0.048,-0.038,0.038,-0.038,0.038
    REAL    ours only         DEVC MASS                                  XYZ=0.019,0.038,0.038
    REAL    only in reference DEVC NORM MASS ASH PRODUCED                
    REAL    only in reference CTRL PID WT LOSS                           
    REAL    only in reference DEVC WT LOSS MF                            
    REAL    only in reference DEVC T0MM                                  
    REAL    only in reference DEVC T5MM                                  
    REAL    only in reference DEVC T10MM                                 
    REAL    only in reference DEVC T15MM                                 
    REAL    only in reference DEVC T38MM                                 
    REAL    only in reference PROF TX                                    
    REAL    only in reference PROF MOISTUREX                             
    REAL    only in reference PROF PINEX                                 
    REAL    only in reference PROF CHARX                                 
    REAL    only in reference PROF ASHX                                  
    REAL    only in reference PROF O2X                                   
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference RAMP K DRY WOOD                            
    REAL    only in reference RAMP C_V DRY WOOD                          
    REAL    only in reference RAMP K + K_R CHAR                          
    REAL    only in reference RAMP C_V CHAR                              
    REAL    only in reference RAMP K + K_R ASH                           
    REAL    only in reference RAMP C_V ASH                               
    REAL    only in ours      REAC#1 FUEL VAPOR                          
    REAL    only in ours      SURF BLOCK                                 
    REAL    only in ours      SURF LATERAL                               
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      OBST BLOCK XB 0.019,0.057,0.019,0.057,0.019,0.057 
    REAL    only in ours      VENT LATERAL MB XMIN                       
    REAL    only in ours      VENT LATERAL MB XMAX                       
    REAL    only in ours      VENT LATERAL MB YMIN                       
    REAL    only in ours      VENT LATERAL MB YMAX                       
    REAL    only in ours      VENT COFLOW MB ZMIN                        
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      RAMP K_PINE                                
    REAL    only in ours      RAMP K_CHAR                                
    REAL    only in ours      RAMP K_ASH                                 
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=TOP
