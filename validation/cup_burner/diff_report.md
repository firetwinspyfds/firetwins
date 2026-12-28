# Cup_Burner: FireTwins-generated vs firemodels/fds Validation input files

## Cup_acetone_ar.fds  -  46 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    reference only    SPEC ARGON                                 MASS_FRACTION_0=0.3
    REAL    ours only         REAC#1 ACETONE                             C=3
    REAL    differs           REAC#1 ACETONE                             CO_YIELD: ref=0.003 ours=0
    REAL    ours only         REAC#1 ACETONE                             H=6
    REAL    ours only         REAC#1 ACETONE                             O=1
    REAL    differs           REAC#1 ACETONE                             SOOT_YIELD: ref=0.014 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.041
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=38 ours=28
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ARGON 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ACETONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ACETONE                             EPUMO2=13100
    benign  ours only         REAC#1 ACETONE                             ID=FUEL
    benign  ours only         REAC#1 ACETONE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_acetone_co2.fds  -  47 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    ours only         REAC#1 ACETONE                             C=3
    REAL    differs           REAC#1 ACETONE                             CO_YIELD: ref=0.003 ours=0
    REAL    ours only         REAC#1 ACETONE                             H=6
    REAL    ours only         REAC#1 ACETONE                             O=1
    REAL    differs           REAC#1 ACETONE                             SOOT_YIELD: ref=0.014 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.041
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=38 ours=28
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ACETONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ACETONE                             EPUMO2=13100
    benign  ours only         REAC#1 ACETONE                             ID=FUEL
    benign  ours only         REAC#1 ACETONE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_acetone_n2.fds  -  47 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    ours only         REAC#1 ACETONE                             C=3
    REAL    differs           REAC#1 ACETONE                             CO_YIELD: ref=0.003 ours=0
    REAL    ours only         REAC#1 ACETONE                             H=6
    REAL    ours only         REAC#1 ACETONE                             O=1
    REAL    differs           REAC#1 ACETONE                             SOOT_YIELD: ref=0.014 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.041
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=38 ours=28
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ACETONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ACETONE                             EPUMO2=13100
    benign  ours only         REAC#1 ACETONE                             ID=FUEL
    benign  ours only         REAC#1 ACETONE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_acetylene_co2.fds  -  44 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    ours only         REAC#1 ACETYLENE                           C=2
    REAL    differs           REAC#1 ACETYLENE                           CO_YIELD: ref=0.042 ours=0
    REAL    ours only         REAC#1 ACETYLENE                           H=2
    REAL    ours only         REAC#1 ACETYLENE                           O=0
    REAL    differs           REAC#1 ACETYLENE                           SOOT_YIELD: ref=0.096 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ACETYLENE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ACETYLENE                           EPUMO2=13100
    benign  ours only         REAC#1 ACETYLENE                           ID=FUEL
    benign  ours only         REAC#1 ACETYLENE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_acetylene_n2.fds  -  44 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    ours only         REAC#1 ACETYLENE                           C=2
    REAL    differs           REAC#1 ACETYLENE                           CO_YIELD: ref=0.042 ours=0
    REAL    ours only         REAC#1 ACETYLENE                           H=2
    REAL    ours only         REAC#1 ACETYLENE                           O=0
    REAL    differs           REAC#1 ACETYLENE                           SOOT_YIELD: ref=0.096 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ACETYLENE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ACETYLENE                           EPUMO2=13100
    benign  ours only         REAC#1 ACETYLENE                           ID=FUEL
    benign  ours only         REAC#1 ACETYLENE                           RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_benzene_co2.fds  -  47 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    ours only         REAC#1 BENZENE                             C=6
    REAL    differs           REAC#1 BENZENE                             CO_YIELD: ref=0.067 ours=0
    REAL    ours only         REAC#1 BENZENE                             H=6
    REAL    ours only         REAC#1 BENZENE                             O=0
    REAL    differs           REAC#1 BENZENE                             SOOT_YIELD: ref=0.181 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.048
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=50 ours=40
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=BENZENE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 BENZENE                             EPUMO2=13100
    benign  ours only         REAC#1 BENZENE                             ID=FUEL
    benign  ours only         REAC#1 BENZENE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_benzene_n2.fds  -  47 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    ours only         REAC#1 BENZENE                             C=6
    REAL    differs           REAC#1 BENZENE                             CO_YIELD: ref=0.067 ours=0
    REAL    ours only         REAC#1 BENZENE                             H=6
    REAL    ours only         REAC#1 BENZENE                             O=0
    REAL    differs           REAC#1 BENZENE                             SOOT_YIELD: ref=0.181 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.048
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=50 ours=40
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=BENZENE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 BENZENE                             EPUMO2=13100
    benign  ours only         REAC#1 BENZENE                             ID=FUEL
    benign  ours only         REAC#1 BENZENE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_butane_co2.fds  -  44 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    ours only         REAC#1 BUTANE                              C=4
    REAL    differs           REAC#1 BUTANE                              CO_YIELD: ref=0.007 ours=0
    REAL    ours only         REAC#1 BUTANE                              H=10
    REAL    ours only         REAC#1 BUTANE                              O=0
    REAL    differs           REAC#1 BUTANE                              SOOT_YIELD: ref=0.029 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=BUTANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 BUTANE                              EPUMO2=13100
    benign  ours only         REAC#1 BUTANE                              ID=FUEL
    benign  ours only         REAC#1 BUTANE                              RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_butane_n2.fds  -  44 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    ours only         REAC#1 BUTANE                              C=4
    REAL    differs           REAC#1 BUTANE                              CO_YIELD: ref=0.007 ours=0
    REAL    ours only         REAC#1 BUTANE                              H=10
    REAL    ours only         REAC#1 BUTANE                              O=0
    REAL    differs           REAC#1 BUTANE                              SOOT_YIELD: ref=0.029 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=BUTANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 BUTANE                              EPUMO2=13100
    benign  ours only         REAC#1 BUTANE                              ID=FUEL
    benign  ours only         REAC#1 BUTANE                              RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_dodecane_n2.fds  -  47 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    ours only         REAC#1 DODECANE                            C=12
    REAL    differs           REAC#1 DODECANE                            CO_YIELD: ref=0.012 ours=0
    REAL    ours only         REAC#1 DODECANE                            H=26
    REAL    ours only         REAC#1 DODECANE                            O=0
    REAL    differs           REAC#1 DODECANE                            SOOT_YIELD: ref=0.038 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.036
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=120 ours=108
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=DODECANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 DODECANE                            EPUMO2=13100
    benign  ours only         REAC#1 DODECANE                            ID=FUEL
    benign  ours only         REAC#1 DODECANE                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_ethanol_ar.fds  -  46 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    reference only    SPEC ARGON                                 MASS_FRACTION_0=0.35
    REAL    ours only         REAC#1 ETHANOL                             C=2
    REAL    differs           REAC#1 ETHANOL                             CO_YIELD: ref=0.001 ours=0
    REAL    ours only         REAC#1 ETHANOL                             H=6
    REAL    ours only         REAC#1 ETHANOL                             O=1
    REAL    differs           REAC#1 ETHANOL                             SOOT_YIELD: ref=0.008 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.015
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=38 ours=39
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ARGON 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ETHANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ETHANOL                             EPUMO2=13100
    benign  ours only         REAC#1 ETHANOL                             ID=FUEL
    benign  ours only         REAC#1 ETHANOL                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_ethanol_co2.fds  -  47 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    ours only         REAC#1 ETHANOL                             C=2
    REAL    differs           REAC#1 ETHANOL                             CO_YIELD: ref=0.001 ours=0
    REAL    ours only         REAC#1 ETHANOL                             H=6
    REAL    ours only         REAC#1 ETHANOL                             O=1
    REAL    differs           REAC#1 ETHANOL                             SOOT_YIELD: ref=0.008 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.015
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=38 ours=39
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ETHANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ETHANOL                             EPUMO2=13100
    benign  ours only         REAC#1 ETHANOL                             ID=FUEL
    benign  ours only         REAC#1 ETHANOL                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_ethanol_n2.fds  -  47 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    ours only         REAC#1 ETHANOL                             C=2
    REAL    differs           REAC#1 ETHANOL                             CO_YIELD: ref=0.001 ours=0
    REAL    ours only         REAC#1 ETHANOL                             H=6
    REAL    ours only         REAC#1 ETHANOL                             O=1
    REAL    differs           REAC#1 ETHANOL                             SOOT_YIELD: ref=0.008 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.015
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=38 ours=39
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ETHANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ETHANOL                             EPUMO2=13100
    benign  ours only         REAC#1 ETHANOL                             ID=FUEL
    benign  ours only         REAC#1 ETHANOL                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_ethylene_co2.fds  -  44 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    ours only         REAC#1 ETHYLENE                            C=2
    REAL    differs           REAC#1 ETHYLENE                            CO_YIELD: ref=0.013 ours=0
    REAL    ours only         REAC#1 ETHYLENE                            H=4
    REAL    ours only         REAC#1 ETHYLENE                            O=0
    REAL    differs           REAC#1 ETHYLENE                            SOOT_YIELD: ref=0.043 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ETHYLENE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ETHYLENE                            EPUMO2=13100
    benign  ours only         REAC#1 ETHYLENE                            ID=FUEL
    benign  ours only         REAC#1 ETHYLENE                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_ethylene_n2.fds  -  45 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    ours only         REAC#1 ETHYLENE                            C=2
    REAL    differs           REAC#1 ETHYLENE                            CO_YIELD: ref=0.013 ours=0
    REAL    differs           REAC#1 ETHYLENE                            CRITICAL_FLAME_TEMPERATURE: ref=1338 ours=1441
    REAL    ours only         REAC#1 ETHYLENE                            H=4
    REAL    ours only         REAC#1 ETHYLENE                            O=0
    REAL    differs           REAC#1 ETHYLENE                            SOOT_YIELD: ref=0.043 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ETHYLENE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ETHYLENE                            EPUMO2=13100
    benign  ours only         REAC#1 ETHYLENE                            ID=FUEL
    benign  ours only         REAC#1 ETHYLENE                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_heptane_ar.fds  -  44 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    reference only    SPEC ARGON                                 MASS_FRACTION_0=0.4
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.101
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    differs           SURF BURNER                                SPEC_ID: ref=N-HEPTANE ours=HEPTANE
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=59 ours=49
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ARGON 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      REAC#1 HEPTANE                             
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_heptane_co2.fds  -  45 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.101
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    differs           SURF BURNER                                SPEC_ID: ref=N-HEPTANE ours=HEPTANE
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=59 ours=49
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      REAC#1 HEPTANE                             
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_heptane_he.fds  -  43 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.101
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    differs           SURF BURNER                                SPEC_ID: ref=N-HEPTANE ours=HEPTANE
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=59 ours=49
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=HELIUM 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      REAC#1 HEPTANE                             
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_heptane_n2.fds  -  45 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.101
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    differs           SURF BURNER                                SPEC_ID: ref=N-HEPTANE ours=HEPTANE
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=59 ours=49
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      REAC#1 HEPTANE                             
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_heptane_sf6.fds  -  42 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    reference only    SPEC SULFUR HEXAFLUORIDE                   MASS_FRACTION_0=0.3
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                HRRPUA=3100
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.101
    REAL    ours only         SURF BURNER                                SPEC_ID=HEPTANE
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=59 ours=49
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=SULFUR HEXAFLUORIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      REAC#1 HEPTANE                             
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_hexane_ar.fds  -  44 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    reference only    SPEC ARGON                                 MASS_FRACTION_0=0.3
    REAL    only in reference REAC#1 N-HEXANE                            
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.077
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    differs           SURF BURNER                                SPEC_ID: ref=N-HEXANE ours=HEXANE
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=45 ours=34.5
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ARGON 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      REAC#1 HEXANE                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_hexane_co2.fds  -  45 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    only in reference REAC#1 N-HEXANE                            
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.077
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    differs           SURF BURNER                                SPEC_ID: ref=N-HEXANE ours=HEXANE
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=45 ours=34.5
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      REAC#1 HEXANE                              
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_hexane_n2.fds  -  45 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    only in reference REAC#1 N-HEXANE                            
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.077
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    differs           SURF BURNER                                SPEC_ID: ref=N-HEXANE ours=HEXANE
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=45 ours=34.5
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEXANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      REAC#1 HEXANE                              
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_hydrogen_co2.fds  -  42 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    ours only         REAC#1 HYDROGEN                            C=0
    REAL    ours only         REAC#1 HYDROGEN                            H=2
    REAL    ours only         REAC#1 HYDROGEN                            O=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=HYDROGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 HYDROGEN                            CO_YIELD=0
    benign  ours only         REAC#1 HYDROGEN                            EPUMO2=13100
    benign  ours only         REAC#1 HYDROGEN                            ID=FUEL
    benign  ours only         REAC#1 HYDROGEN                            RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 HYDROGEN                            SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_hydrogen_n2.fds  -  42 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    ours only         REAC#1 HYDROGEN                            C=0
    REAL    ours only         REAC#1 HYDROGEN                            H=2
    REAL    ours only         REAC#1 HYDROGEN                            O=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=HYDROGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 HYDROGEN                            CO_YIELD=0
    benign  ours only         REAC#1 HYDROGEN                            EPUMO2=13100
    benign  ours only         REAC#1 HYDROGEN                            ID=FUEL
    benign  ours only         REAC#1 HYDROGEN                            RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 HYDROGEN                            SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_isopropanol_ar.fds  -  46 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    reference only    SPEC ARGON                                 MASS_FRACTION_0=0.25
    REAL    ours only         REAC#1 ISOPROPANOL                         C=3
    REAL    differs           REAC#1 ISOPROPANOL                         CO_YIELD: ref=0.003 ours=0
    REAL    ours only         REAC#1 ISOPROPANOL                         H=8
    REAL    ours only         REAC#1 ISOPROPANOL                         O=1
    REAL    differs           REAC#1 ISOPROPANOL                         SOOT_YIELD: ref=0.015 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.021
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=59 ours=41
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ARGON 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ISOPROPANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ISOPROPANOL                         EPUMO2=13100
    benign  ours only         REAC#1 ISOPROPANOL                         ID=FUEL
    benign  ours only         REAC#1 ISOPROPANOL                         RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_isopropanol_co2.fds  -  47 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    ours only         REAC#1 ISOPROPANOL                         C=3
    REAL    differs           REAC#1 ISOPROPANOL                         CO_YIELD: ref=0.003 ours=0
    REAL    ours only         REAC#1 ISOPROPANOL                         H=8
    REAL    ours only         REAC#1 ISOPROPANOL                         O=1
    REAL    differs           REAC#1 ISOPROPANOL                         SOOT_YIELD: ref=0.015 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.021
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=59 ours=41
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ISOPROPANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ISOPROPANOL                         EPUMO2=13100
    benign  ours only         REAC#1 ISOPROPANOL                         ID=FUEL
    benign  ours only         REAC#1 ISOPROPANOL                         RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_isopropanol_he.fds  -  45 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    ours only         REAC#1 ISOPROPANOL                         C=3
    REAL    differs           REAC#1 ISOPROPANOL                         CO_YIELD: ref=0.003 ours=0
    REAL    ours only         REAC#1 ISOPROPANOL                         H=8
    REAL    ours only         REAC#1 ISOPROPANOL                         O=1
    REAL    differs           REAC#1 ISOPROPANOL                         SOOT_YIELD: ref=0.015 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.021
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=59 ours=41
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=HELIUM 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ISOPROPANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ISOPROPANOL                         EPUMO2=13100
    benign  ours only         REAC#1 ISOPROPANOL                         ID=FUEL
    benign  ours only         REAC#1 ISOPROPANOL                         RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_isopropanol_n2.fds  -  47 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    ours only         REAC#1 ISOPROPANOL                         C=3
    REAL    differs           REAC#1 ISOPROPANOL                         CO_YIELD: ref=0.003 ours=0
    REAL    ours only         REAC#1 ISOPROPANOL                         H=8
    REAL    ours only         REAC#1 ISOPROPANOL                         O=1
    REAL    differs           REAC#1 ISOPROPANOL                         SOOT_YIELD: ref=0.015 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.021
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=59 ours=41
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ISOPROPANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ISOPROPANOL                         EPUMO2=13100
    benign  ours only         REAC#1 ISOPROPANOL                         ID=FUEL
    benign  ours only         REAC#1 ISOPROPANOL                         RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_isopropanol_sf6.fds  -  46 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    reference only    SPEC SULFUR HEXAFLUORIDE                   MASS_FRACTION_0=0.3
    REAL    ours only         REAC#1 ISOPROPANOL                         C=3
    REAL    differs           REAC#1 ISOPROPANOL                         CO_YIELD: ref=0.003 ours=0
    REAL    ours only         REAC#1 ISOPROPANOL                         H=8
    REAL    ours only         REAC#1 ISOPROPANOL                         O=1
    REAL    differs           REAC#1 ISOPROPANOL                         SOOT_YIELD: ref=0.015 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.021
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=59 ours=41
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=SULFUR HEXAFLUORIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ISOPROPANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 ISOPROPANOL                         EPUMO2=13100
    benign  ours only         REAC#1 ISOPROPANOL                         ID=FUEL
    benign  ours only         REAC#1 ISOPROPANOL                         RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_methane_ar.fds  -  43 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    reference only    SPEC ARGON                                 MASS_FRACTION_0=0.3
    REAL    ours only         REAC#1 METHANE                             C=1
    REAL    differs           REAC#1 METHANE                             CO_YIELD: ref=0.001 ours=0
    REAL    ours only         REAC#1 METHANE                             H=4
    REAL    ours only         REAC#1 METHANE                             O=0
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ARGON 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=FUEL
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_methane_co2.fds  -  44 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    ours only         REAC#1 METHANE                             C=1
    REAL    differs           REAC#1 METHANE                             CO_YIELD: ref=0.001 ours=0
    REAL    ours only         REAC#1 METHANE                             H=4
    REAL    ours only         REAC#1 METHANE                             O=0
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=FUEL
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_methane_he.fds  -  43 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    reference only    SPEC HELIUM                                MASS_FRACTION_0=0
    REAL    ours only         REAC#1 METHANE                             C=1
    REAL    differs           REAC#1 METHANE                             CO_YIELD: ref=0.001 ours=0
    REAL    ours only         REAC#1 METHANE                             H=4
    REAL    ours only         REAC#1 METHANE                             O=0
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=HELIUM 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=FUEL
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_methane_n2.fds  -  44 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    ours only         REAC#1 METHANE                             C=1
    REAL    differs           REAC#1 METHANE                             CO_YIELD: ref=0.001 ours=0
    REAL    ours only         REAC#1 METHANE                             H=4
    REAL    ours only         REAC#1 METHANE                             O=0
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=FUEL
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_methanol_ar.fds  -  46 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    reference only    SPEC ARGON                                 MASS_FRACTION_0=0.5
    REAL    ours only         REAC#1 METHANOL                            C=1
    REAL    differs           REAC#1 METHANOL                            CO_YIELD: ref=0.001 ours=0
    REAL    ours only         REAC#1 METHANOL                            H=4
    REAL    ours only         REAC#1 METHANOL                            O=1
    REAL    differs           REAC#1 METHANOL                            SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.017
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=42 ours=32.5
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ARGON 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=METHANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=FUEL
    benign  ours only         REAC#1 METHANOL                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_methanol_co2.fds  -  47 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    ours only         REAC#1 METHANOL                            C=1
    REAL    differs           REAC#1 METHANOL                            CO_YIELD: ref=0.001 ours=0
    REAL    ours only         REAC#1 METHANOL                            H=4
    REAL    ours only         REAC#1 METHANOL                            O=1
    REAL    differs           REAC#1 METHANOL                            SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.017
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=42 ours=32.5
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=METHANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=FUEL
    benign  ours only         REAC#1 METHANOL                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_methanol_n2.fds  -  47 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    ours only         REAC#1 METHANOL                            C=1
    REAL    differs           REAC#1 METHANOL                            CO_YIELD: ref=0.001 ours=0
    REAL    ours only         REAC#1 METHANOL                            H=4
    REAL    ours only         REAC#1 METHANOL                            O=1
    REAL    differs           REAC#1 METHANOL                            SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.017
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=42 ours=32.5
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=METHANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=FUEL
    benign  ours only         REAC#1 METHANOL                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_octane_ar.fds  -  44 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    reference only    SPEC ARGON                                 MASS_FRACTION_0=0.25
    REAL    only in reference REAC#1 N-OCTANE                            
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.074
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    differs           SURF BURNER                                SPEC_ID: ref=N-OCTANE ours=OCTANE
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=73 ours=63
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ARGON 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=N-OCTANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      REAC#1 OCTANE                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_octane_co2.fds  -  45 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    only in reference REAC#1 N-OCTANE                            
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.074
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    differs           SURF BURNER                                SPEC_ID: ref=N-OCTANE ours=OCTANE
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=73 ours=63
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=N-OCTANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      REAC#1 OCTANE                              
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_octane_n2.fds  -  45 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    only in reference REAC#1 N-OCTANE                            
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.074
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    differs           SURF BURNER                                SPEC_ID: ref=N-OCTANE ours=OCTANE
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=73 ours=63
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=N-OCTANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      REAC#1 OCTANE                              
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_propane_ar.fds  -  43 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    reference only    SPEC ARGON                                 MASS_FRACTION_0=0.35
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    ours only         REAC#1 PROPANE                             O=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ARGON 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=PROPANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=FUEL
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_propane_co2.fds  -  44 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    ours only         REAC#1 PROPANE                             O=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=PROPANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=FUEL
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_propane_n2.fds  -  44 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    ours only         REAC#1 PROPANE                             O=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    ours only         SURF BURNER                                TMP_FRONT=20
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=PROPANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=FUEL
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_toluene_ar.fds  -  46 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    reference only    SPEC ARGON                                 MASS_FRACTION_0=0.25
    REAL    ours only         REAC#1 TOLUENE                             C=7
    REAL    differs           REAC#1 TOLUENE                             CO_YIELD: ref=0.066 ours=0
    REAL    ours only         REAC#1 TOLUENE                             H=8
    REAL    ours only         REAC#1 TOLUENE                             O=0
    REAL    differs           REAC#1 TOLUENE                             SOOT_YIELD: ref=0.178 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.112
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=65 ours=55.5
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=ARGON 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=TOLUENE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 TOLUENE                             EPUMO2=13100
    benign  ours only         REAC#1 TOLUENE                             ID=FUEL
    benign  ours only         REAC#1 TOLUENE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_toluene_co2.fds  -  47 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC CARBON DIOXIDE2                       
    REAL    ours only         REAC#1 TOLUENE                             C=7
    REAL    differs           REAC#1 TOLUENE                             CO_YIELD: ref=0.066 ours=0
    REAL    ours only         REAC#1 TOLUENE                             H=8
    REAL    ours only         REAC#1 TOLUENE                             O=0
    REAL    differs           REAC#1 TOLUENE                             SOOT_YIELD: ref=0.178 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.112
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=65 ours=55.5
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=TOLUENE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC CARBON DIOXIDE                        
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 TOLUENE                             EPUMO2=13100
    benign  ours only         REAC#1 TOLUENE                             ID=FUEL
    benign  ours only         REAC#1 TOLUENE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       

## Cup_toluene_n2.fds  -  47 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=40,1,150 ours=40,1,120
    REAL    differs           MESH#1                                     XB: ref=0,0.04,0,0.001,0.05,0.2 ours=0,0.04,0,1,0,0.12
    REAL    differs           MISC                                       HUMIDITY: ref=0 ours=40
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    reference only    MISC                                       Y_CO2_INFTY=0
    REAL    differs           TIME                                       T_END: ref=42 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=840
    REAL    only in reference SPEC NITROGEN2                             
    REAL    ours only         REAC#1 TOLUENE                             C=7
    REAL    differs           REAC#1 TOLUENE                             CO_YIELD: ref=0.066 ours=0
    REAL    ours only         REAC#1 TOLUENE                             H=8
    REAL    ours only         REAC#1 TOLUENE                             O=0
    REAL    differs           REAC#1 TOLUENE                             SOOT_YIELD: ref=0.178 ours=0
    REAL    only in reference MATL PYREX                                 
    REAL    only in reference SURF PYREX                                 
    REAL    only in reference SURF INFLOW                                
    REAL    ours only         SURF BURNER                                MASS_FLUX=0.112
    REAL    reference only    SURF BURNER                                MASS_FRACTION=1
    REAL    reference only    SURF BURNER                                TAU_MF=0
    REAL    differs           SURF BURNER                                TMP_FRONT: ref=65 ours=55.5
    REAL    reference only    SURF BURNER                                VEL=-0.01
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=EXTINCTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=NITROGEN2 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=TOLUENE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.0005 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference OBST BURNER XB 0,0.01,0,0.001,0.085,0.1    
    REAL    only in reference OBST PYREX XB 0.01,0.011,0,0.001,0.085,0.103 
    REAL    only in reference VENT INFLOW                                
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference CTRL FIX_VF                                
    REAL    differs           RAMP AGENT                                 curve differs by up to 90666666666666.7 %
    REAL    only in ours      SPEC NITROGEN                              
    REAL    only in ours      SURF COFLOW                                
    REAL    only in ours      VENT BURNER XB 0,0.01,0,1,0,0              
    REAL    only in ours      VENT COFLOW XB 0.01,0.04,0,1,0,0           
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 TOLUENE                             EPUMO2=13100
    benign  ours only         REAC#1 TOLUENE                             ID=FUEL
    benign  ours only         REAC#1 TOLUENE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  only in ours      RADI                                       
