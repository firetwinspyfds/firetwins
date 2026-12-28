# LNG_Dispersion: FireTwins-generated vs firemodels/fds Validation input files

## Burro3.fds  -  90 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=100,100,32 ours=100,60,20
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-20,80,-50,50,0,32 ours=-100,300,-120,120,0,40
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    differs           TIME                                       T_BEGIN: ref=-200 ours=0
    REAL    differs           TIME                                       T_END: ref=300 ours=267
    REAL    ours only         MISC                                       TMPA=34.5
    REAL    differs           WIND#1                                     Z_REF: ref=1 ours=10
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference VENT LNG_SOURCE XB -16,16,-16,16,0,0       
    REAL    only in reference VENT GROUND MB ZMIN                        
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY               
    REAL    only in reference SLCF PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF PBZ=1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC G9A01                                 
    REAL    only in reference DEVC G9A03                                 
    REAL    only in reference DEVC G9A08                                 
    REAL    only in reference DEVC G2A01                                 
    REAL    only in reference DEVC G2A03                                 
    REAL    only in reference DEVC G2A08                                 
    REAL    only in reference DEVC G5A01                                 
    REAL    only in reference DEVC G5A03                                 
    REAL    only in reference DEVC G5A08                                 
    REAL    only in reference DEVC G4A01                                 
    REAL    only in reference DEVC G4A03                                 
    REAL    only in reference DEVC G4A08                                 
    REAL    only in reference DEVC G1A01                                 
    REAL    only in reference DEVC G1A03                                 
    REAL    only in reference DEVC G1A08                                 
    REAL    only in reference DEVC G8A01                                 
    REAL    only in reference DEVC G8A03                                 
    REAL    only in reference DEVC G8A08                                 
    REAL    only in reference DEVC G11A01                                
    REAL    only in reference DEVC G11A03                                
    REAL    only in reference DEVC G11A08                                
    REAL    only in reference DEVC G7A01                                 
    REAL    only in reference DEVC G7A03                                 
    REAL    only in reference DEVC G7A08                                 
    REAL    only in reference DEVC G6A01                                 
    REAL    only in reference DEVC G6A03                                 
    REAL    only in reference DEVC G6A08                                 
    REAL    only in reference DEVC G12A01                                
    REAL    only in reference DEVC G12A03                                
    REAL    only in reference DEVC G12A08                                
    REAL    only in reference DEVC G17A01                                
    REAL    only in reference DEVC G17A03                                
    REAL    only in reference DEVC G17A08                                
    REAL    only in reference DEVC G16A01                                
    REAL    only in reference DEVC G16A03                                
    REAL    only in reference DEVC G16A08                                
    REAL    only in reference DEVC G15A01                                
    REAL    only in reference DEVC G15A03                                
    REAL    only in reference DEVC G15A08                                
    REAL    only in reference DEVC G14A01                                
    REAL    only in reference DEVC G14A03                                
    REAL    only in reference DEVC G14A08                                
    REAL    only in reference DEVC G13A01                                
    REAL    only in reference DEVC G13A03                                
    REAL    only in reference DEVC G13A08                                
    REAL    only in reference DEVC G21A01                                
    REAL    only in reference DEVC G21A03                                
    REAL    only in reference DEVC G21A08                                
    REAL    only in reference DEVC G20A01                                
    REAL    only in reference DEVC G20A03                                
    REAL    only in reference DEVC G20A08                                
    REAL    only in reference DEVC U                                     
    REAL    only in reference DEVC True                                  
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -12.95,12.95,-12.95,12.95,0,0  
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC CH4_1                                 
    REAL    only in ours      DEVC CH4_2                                 
    REAL    only in ours      DEVC CH4_3                                 
    REAL    only in ours      DEVC CH4_4                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         WIND#1                                     DIRECTION=270
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Burro7.fds  -  105 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=100,100,32 ours=100,60,20
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-20,80,-50,50,0,32 ours=-100,300,-120,120,0,40
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    differs           TIME                                       T_BEGIN: ref=-200 ours=0
    REAL    differs           TIME                                       T_END: ref=300 ours=274
    REAL    ours only         MISC                                       TMPA=33.8
    REAL    differs           WIND#1                                     Z_REF: ref=1 ours=10
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference VENT LNG_SOURCE XB -16,16,-16,16,0,0       
    REAL    only in reference VENT GROUND MB ZMIN                        
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY               
    REAL    only in reference SLCF PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF PBZ=1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC G9A01                                 
    REAL    only in reference DEVC G9A03                                 
    REAL    only in reference DEVC G9A08                                 
    REAL    only in reference DEVC G2A01                                 
    REAL    only in reference DEVC G2A03                                 
    REAL    only in reference DEVC G2A08                                 
    REAL    only in reference DEVC T2A01                                 
    REAL    only in reference DEVC T2A03                                 
    REAL    only in reference DEVC T2A08                                 
    REAL    only in reference DEVC G4A01                                 
    REAL    only in reference DEVC G4A03                                 
    REAL    only in reference DEVC G4A08                                 
    REAL    only in reference DEVC G1A01                                 
    REAL    only in reference DEVC G1A03                                 
    REAL    only in reference DEVC G1A08                                 
    REAL    only in reference DEVC G8A01                                 
    REAL    only in reference DEVC G8A03                                 
    REAL    only in reference DEVC G8A08                                 
    REAL    only in reference DEVC G11A01                                
    REAL    only in reference DEVC G11A03                                
    REAL    only in reference DEVC G11A08                                
    REAL    only in reference DEVC G7A01                                 
    REAL    only in reference DEVC G7A03                                 
    REAL    only in reference DEVC G7A08                                 
    REAL    only in reference DEVC T4A01                                 
    REAL    only in reference DEVC T4A03                                 
    REAL    only in reference DEVC T4A08                                 
    REAL    only in reference DEVC G6A01                                 
    REAL    only in reference DEVC G6A03                                 
    REAL    only in reference DEVC G6A08                                 
    REAL    only in reference DEVC T3A01                                 
    REAL    only in reference DEVC T3A03                                 
    REAL    only in reference DEVC T3A08                                 
    REAL    only in reference DEVC G3A01                                 
    REAL    only in reference DEVC G3A03                                 
    REAL    only in reference DEVC G3A08                                 
    REAL    only in reference DEVC G12A01                                
    REAL    only in reference DEVC G12A03                                
    REAL    only in reference DEVC G12A08                                
    REAL    only in reference DEVC G16A01                                
    REAL    only in reference DEVC G16A03                                
    REAL    only in reference DEVC G16A08                                
    REAL    only in reference DEVC G15A01                                
    REAL    only in reference DEVC G15A03                                
    REAL    only in reference DEVC G15A08                                
    REAL    only in reference DEVC T5A01                                 
    REAL    only in reference DEVC T5A03                                 
    REAL    only in reference DEVC T5A08                                 
    REAL    only in reference DEVC G14A01                                
    REAL    only in reference DEVC G14A03                                
    REAL    only in reference DEVC G14A08                                
    REAL    only in reference DEVC G13A01                                
    REAL    only in reference DEVC G13A03                                
    REAL    only in reference DEVC G13A08                                
    REAL    only in reference DEVC G22A01                                
    REAL    only in reference DEVC G22A03                                
    REAL    only in reference DEVC G22A08                                
    REAL    only in reference DEVC T6A01                                 
    REAL    only in reference DEVC T6A03                                 
    REAL    only in reference DEVC T6A08                                 
    REAL    only in reference DEVC G21A01                                
    REAL    only in reference DEVC G21A03                                
    REAL    only in reference DEVC G21A08                                
    REAL    only in reference DEVC G20A01                                
    REAL    only in reference DEVC G20A03                                
    REAL    only in reference DEVC G20A08                                
    REAL    only in reference DEVC U                                     
    REAL    only in reference DEVC True                                  
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -13.75,13.75,-13.75,13.75,0,0  
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC CH4_1                                 
    REAL    only in ours      DEVC CH4_2                                 
    REAL    only in ours      DEVC CH4_3                                 
    REAL    only in ours      DEVC CH4_4                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         WIND#1                                     DIRECTION=270
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Burro8.fds  -  114 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=100,100,32 ours=100,60,20
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-20,80,-50,50,0,32 ours=-100,300,-120,120,0,40
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    differs           TIME                                       T_BEGIN: ref=-500 ours=0
    REAL    differs           TIME                                       T_END: ref=750 ours=207
    REAL    ours only         MISC                                       TMPA=32.9
    REAL    differs           WIND#1                                     Z_REF: ref=1 ours=10
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference VENT LNG_SOURCE XB -16,16,-16,16,0,0       
    REAL    only in reference VENT GROUND MB ZMIN                        
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY               
    REAL    only in reference SLCF PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF PBZ=1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC G9A01                                 
    REAL    only in reference DEVC G9A03                                 
    REAL    only in reference DEVC G9A08                                 
    REAL    only in reference DEVC G2A01                                 
    REAL    only in reference DEVC G2A03                                 
    REAL    only in reference DEVC G2A08                                 
    REAL    only in reference DEVC T2A01                                 
    REAL    only in reference DEVC T2A03                                 
    REAL    only in reference DEVC T2A08                                 
    REAL    only in reference DEVC G4A01                                 
    REAL    only in reference DEVC G4A03                                 
    REAL    only in reference DEVC G4A08                                 
    REAL    only in reference DEVC G1A01                                 
    REAL    only in reference DEVC G1A03                                 
    REAL    only in reference DEVC G1A08                                 
    REAL    only in reference DEVC G8A01                                 
    REAL    only in reference DEVC G8A03                                 
    REAL    only in reference DEVC G8A08                                 
    REAL    only in reference DEVC G11A01                                
    REAL    only in reference DEVC G11A03                                
    REAL    only in reference DEVC G11A08                                
    REAL    only in reference DEVC G7A01                                 
    REAL    only in reference DEVC G7A03                                 
    REAL    only in reference DEVC G7A08                                 
    REAL    only in reference DEVC T4A01                                 
    REAL    only in reference DEVC T4A03                                 
    REAL    only in reference DEVC T4A08                                 
    REAL    only in reference DEVC G6A01                                 
    REAL    only in reference DEVC G6A03                                 
    REAL    only in reference DEVC G6A08                                 
    REAL    only in reference DEVC T3A01                                 
    REAL    only in reference DEVC T3A03                                 
    REAL    only in reference DEVC T3A08                                 
    REAL    only in reference DEVC G3A01                                 
    REAL    only in reference DEVC G3A03                                 
    REAL    only in reference DEVC G3A08                                 
    REAL    only in reference DEVC G12A01                                
    REAL    only in reference DEVC G12A03                                
    REAL    only in reference DEVC G12A08                                
    REAL    only in reference DEVC G17A01                                
    REAL    only in reference DEVC G17A03                                
    REAL    only in reference DEVC G17A08                                
    REAL    only in reference DEVC G16A01                                
    REAL    only in reference DEVC G16A03                                
    REAL    only in reference DEVC G16A08                                
    REAL    only in reference DEVC G15A01                                
    REAL    only in reference DEVC G15A03                                
    REAL    only in reference DEVC G15A08                                
    REAL    only in reference DEVC T5A01                                 
    REAL    only in reference DEVC T5A03                                 
    REAL    only in reference DEVC T5A08                                 
    REAL    only in reference DEVC G10A01                                
    REAL    only in reference DEVC G10A03                                
    REAL    only in reference DEVC G10A08                                
    REAL    only in reference DEVC G14A01                                
    REAL    only in reference DEVC G14A03                                
    REAL    only in reference DEVC G14A08                                
    REAL    only in reference DEVC G13A01                                
    REAL    only in reference DEVC G13A03                                
    REAL    only in reference DEVC G13A08                                
    REAL    only in reference DEVC G23A01                                
    REAL    only in reference DEVC G23A03                                
    REAL    only in reference DEVC G23A08                                
    REAL    only in reference DEVC G22A01                                
    REAL    only in reference DEVC G22A03                                
    REAL    only in reference DEVC G22A08                                
    REAL    only in reference DEVC T6A01                                 
    REAL    only in reference DEVC T6A03                                 
    REAL    only in reference DEVC T6A08                                 
    REAL    only in reference DEVC G21A01                                
    REAL    only in reference DEVC G21A03                                
    REAL    only in reference DEVC G21A08                                
    REAL    only in reference DEVC G20A01                                
    REAL    only in reference DEVC G20A03                                
    REAL    only in reference DEVC G20A08                                
    REAL    only in reference DEVC U                                     
    REAL    only in reference DEVC True                                  
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -14.95,14.95,-14.95,14.95,0,0  
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC CH4_1                                 
    REAL    only in ours      DEVC CH4_2                                 
    REAL    only in ours      DEVC CH4_3                                 
    REAL    only in ours      DEVC CH4_4                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         WIND#1                                     DIRECTION=270
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Burro9.fds  -  87 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=100,100,32 ours=100,60,20
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-20,80,-50,50,0,32 ours=-100,300,-120,120,0,40
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    differs           TIME                                       T_BEGIN: ref=-200 ours=0
    REAL    differs           TIME                                       T_END: ref=300 ours=179
    REAL    ours only         MISC                                       TMPA=35.4
    REAL    differs           WIND#1                                     Z_REF: ref=1 ours=10
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference VENT LNG_SOURCE XB -16,16,-16,16,0,0       
    REAL    only in reference VENT GROUND MB ZMIN                        
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY               
    REAL    only in reference SLCF PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF PBZ=1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC G11A01                                
    REAL    only in reference DEVC G11A03                                
    REAL    only in reference DEVC G11A08                                
    REAL    only in reference DEVC G7A01                                 
    REAL    only in reference DEVC G7A03                                 
    REAL    only in reference DEVC G7A08                                 
    REAL    only in reference DEVC T4A01                                 
    REAL    only in reference DEVC T4A03                                 
    REAL    only in reference DEVC T4A08                                 
    REAL    only in reference DEVC G6A01                                 
    REAL    only in reference DEVC G6A03                                 
    REAL    only in reference DEVC G6A08                                 
    REAL    only in reference DEVC G3A01                                 
    REAL    only in reference DEVC G3A03                                 
    REAL    only in reference DEVC G3A08                                 
    REAL    only in reference DEVC G12A01                                
    REAL    only in reference DEVC G12A03                                
    REAL    only in reference DEVC G12A08                                
    REAL    only in reference DEVC G17A01                                
    REAL    only in reference DEVC G17A03                                
    REAL    only in reference DEVC G17A08                                
    REAL    only in reference DEVC G16A01                                
    REAL    only in reference DEVC G16A03                                
    REAL    only in reference DEVC G16A08                                
    REAL    only in reference DEVC G15A01                                
    REAL    only in reference DEVC G15A03                                
    REAL    only in reference DEVC G15A08                                
    REAL    only in reference DEVC T5A01                                 
    REAL    only in reference DEVC T5A03                                 
    REAL    only in reference DEVC T5A08                                 
    REAL    only in reference DEVC G14A01                                
    REAL    only in reference DEVC G14A03                                
    REAL    only in reference DEVC G14A08                                
    REAL    only in reference DEVC G23A01                                
    REAL    only in reference DEVC G23A03                                
    REAL    only in reference DEVC G23A08                                
    REAL    only in reference DEVC G22A01                                
    REAL    only in reference DEVC G22A03                                
    REAL    only in reference DEVC G22A08                                
    REAL    only in reference DEVC T6A01                                 
    REAL    only in reference DEVC T6A03                                 
    REAL    only in reference DEVC T6A08                                 
    REAL    only in reference DEVC G21A01                                
    REAL    only in reference DEVC G21A03                                
    REAL    only in reference DEVC G21A08                                
    REAL    only in reference DEVC G20A01                                
    REAL    only in reference DEVC G20A03                                
    REAL    only in reference DEVC G20A08                                
    REAL    only in reference DEVC U                                     
    REAL    only in reference DEVC True                                  
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -16.1,16.1,-16.1,16.1,0,0      
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC CH4_1                                 
    REAL    only in ours      DEVC CH4_2                                 
    REAL    only in ours      DEVC CH4_3                                 
    REAL    only in ours      DEVC CH4_4                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         WIND#1                                     DIRECTION=270
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Coyote3.fds  -  124 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=100,100,32 ours=100,60,20
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-20,80,-50,50,0,32 ours=-100,300,-120,120,0,40
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    differs           TIME                                       T_BEGIN: ref=-200 ours=0
    REAL    differs           TIME                                       T_END: ref=200 ours=165
    REAL    ours only         MISC                                       TMPA=39.6
    REAL    differs           WIND#1                                     TMP_REF: ref=39.55 ours=39.6
    REAL    differs           WIND#1                                     Z_REF: ref=0.5 ours=10
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference VENT LNG_SOURCE XB -16,16,-16,16,0,0       
    REAL    only in reference VENT GROUND MB ZMIN                        
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY               
    REAL    only in reference SLCF PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF PBZ=1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC G17A01                                
    REAL    only in reference DEVC G17A03                                
    REAL    only in reference DEVC G17A08                                
    REAL    only in reference DEVC G09A01                                
    REAL    only in reference DEVC G09A03                                
    REAL    only in reference DEVC G09A08                                
    REAL    only in reference DEVC G11A01                                
    REAL    only in reference DEVC G11A03                                
    REAL    only in reference DEVC G11A08                                
    REAL    only in reference DEVC T03A01                                
    REAL    only in reference DEVC T03A03                                
    REAL    only in reference DEVC T03A08                                
    REAL    only in reference DEVC G06A01                                
    REAL    only in reference DEVC G06A03                                
    REAL    only in reference DEVC G06A08                                
    REAL    only in reference DEVC T04A01                                
    REAL    only in reference DEVC T04A03                                
    REAL    only in reference DEVC T04A08                                
    REAL    only in reference DEVC G12A01                                
    REAL    only in reference DEVC G12A03                                
    REAL    only in reference DEVC G12A08                                
    REAL    only in reference DEVC G13A01                                
    REAL    only in reference DEVC G13A03                                
    REAL    only in reference DEVC G13A08                                
    REAL    only in reference DEVC G20A01                                
    REAL    only in reference DEVC G20A03                                
    REAL    only in reference DEVC G20A08                                
    REAL    only in reference DEVC G03A01                                
    REAL    only in reference DEVC G03A03                                
    REAL    only in reference DEVC G03A08                                
    REAL    only in reference DEVC G04A01                                
    REAL    only in reference DEVC G04A03                                
    REAL    only in reference DEVC G04A08                                
    REAL    only in reference DEVC T02A01                                
    REAL    only in reference DEVC T02A03                                
    REAL    only in reference DEVC T02A08                                
    REAL    only in reference DEVC G05A01                                
    REAL    only in reference DEVC G05A03                                
    REAL    only in reference DEVC G05A08                                
    REAL    only in reference DEVC G02A01                                
    REAL    only in reference DEVC G02A03                                
    REAL    only in reference DEVC G02A08                                
    REAL    only in reference DEVC T05A01                                
    REAL    only in reference DEVC T05A03                                
    REAL    only in reference DEVC T05A08                                
    REAL    only in reference DEVC G07A01                                
    REAL    only in reference DEVC G07A03                                
    REAL    only in reference DEVC G07A08                                
    REAL    only in reference DEVC T06A01                                
    REAL    only in reference DEVC T06A03                                
    REAL    only in reference DEVC T06A08                                
    REAL    only in reference DEVC G25A01                                
    REAL    only in reference DEVC G25A03                                
    REAL    only in reference DEVC G25A08                                
    REAL    only in reference DEVC G14A01                                
    REAL    only in reference DEVC G14A03                                
    REAL    only in reference DEVC G14A08                                
    REAL    only in reference DEVC G18A01                                
    REAL    only in reference DEVC G18A03                                
    REAL    only in reference DEVC G18A08                                
    REAL    only in reference DEVC G10A01                                
    REAL    only in reference DEVC G10A03                                
    REAL    only in reference DEVC G10A08                                
    REAL    only in reference DEVC G24A01                                
    REAL    only in reference DEVC G24A03                                
    REAL    only in reference DEVC G24A08                                
    REAL    only in reference DEVC G15A01                                
    REAL    only in reference DEVC G15A03                                
    REAL    only in reference DEVC G15A08                                
    REAL    only in reference DEVC G19A01                                
    REAL    only in reference DEVC G19A03                                
    REAL    only in reference DEVC G19A08                                
    REAL    only in reference DEVC G16A01                                
    REAL    only in reference DEVC G16A03                                
    REAL    only in reference DEVC G16A08                                
    REAL    only in reference DEVC G23A01                                
    REAL    only in reference DEVC G23A03                                
    REAL    only in reference DEVC G23A08                                
    REAL    only in reference DEVC G22A01                                
    REAL    only in reference DEVC G22A03                                
    REAL    only in reference DEVC G22A08                                
    REAL    only in reference DEVC G21A01                                
    REAL    only in reference DEVC G21A03                                
    REAL    only in reference DEVC G21A08                                
    REAL    only in reference DEVC U                                     
    REAL    only in reference DEVC True                                  
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -13.85,13.85,-13.85,13.85,0,0  
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC CH4_1                                 
    REAL    only in ours      DEVC CH4_2                                 
    REAL    only in ours      DEVC CH4_3                                 
    REAL    only in ours      DEVC CH4_4                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         WIND#1                                     DIRECTION=270
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Coyote5.fds  -  124 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=100,100,32 ours=100,60,20
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-20,80,-50,50,0,32 ours=-100,300,-120,120,0,40
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    differs           TIME                                       T_BEGIN: ref=-200 ours=0
    REAL    differs           TIME                                       T_END: ref=200 ours=198
    REAL    ours only         MISC                                       TMPA=29.3
    REAL    differs           WIND#1                                     TMP_REF: ref=29.27 ours=29.3
    REAL    differs           WIND#1                                     Z_REF: ref=0.5 ours=10
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference VENT LNG_SOURCE XB -16,16,-16,16,0,0       
    REAL    only in reference VENT GROUND MB ZMIN                        
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY               
    REAL    only in reference SLCF PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF PBZ=1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC G17A01                                
    REAL    only in reference DEVC G17A03                                
    REAL    only in reference DEVC G17A08                                
    REAL    only in reference DEVC G09A01                                
    REAL    only in reference DEVC G09A03                                
    REAL    only in reference DEVC G09A08                                
    REAL    only in reference DEVC G11A01                                
    REAL    only in reference DEVC G11A03                                
    REAL    only in reference DEVC G11A08                                
    REAL    only in reference DEVC T03A01                                
    REAL    only in reference DEVC T03A03                                
    REAL    only in reference DEVC T03A08                                
    REAL    only in reference DEVC G06A01                                
    REAL    only in reference DEVC G06A03                                
    REAL    only in reference DEVC G06A08                                
    REAL    only in reference DEVC T04A01                                
    REAL    only in reference DEVC T04A03                                
    REAL    only in reference DEVC T04A08                                
    REAL    only in reference DEVC G12A01                                
    REAL    only in reference DEVC G12A03                                
    REAL    only in reference DEVC G12A08                                
    REAL    only in reference DEVC G13A01                                
    REAL    only in reference DEVC G13A03                                
    REAL    only in reference DEVC G13A08                                
    REAL    only in reference DEVC G20A01                                
    REAL    only in reference DEVC G20A03                                
    REAL    only in reference DEVC G20A08                                
    REAL    only in reference DEVC G03A01                                
    REAL    only in reference DEVC G03A03                                
    REAL    only in reference DEVC G03A08                                
    REAL    only in reference DEVC G04A01                                
    REAL    only in reference DEVC G04A03                                
    REAL    only in reference DEVC G04A08                                
    REAL    only in reference DEVC T02A01                                
    REAL    only in reference DEVC T02A03                                
    REAL    only in reference DEVC T02A08                                
    REAL    only in reference DEVC G05A01                                
    REAL    only in reference DEVC G05A03                                
    REAL    only in reference DEVC G05A08                                
    REAL    only in reference DEVC G02A01                                
    REAL    only in reference DEVC G02A03                                
    REAL    only in reference DEVC G02A08                                
    REAL    only in reference DEVC T05A01                                
    REAL    only in reference DEVC T05A03                                
    REAL    only in reference DEVC T05A08                                
    REAL    only in reference DEVC G07A01                                
    REAL    only in reference DEVC G07A03                                
    REAL    only in reference DEVC G07A08                                
    REAL    only in reference DEVC T06A01                                
    REAL    only in reference DEVC T06A03                                
    REAL    only in reference DEVC T06A08                                
    REAL    only in reference DEVC G25A01                                
    REAL    only in reference DEVC G25A03                                
    REAL    only in reference DEVC G25A08                                
    REAL    only in reference DEVC G14A01                                
    REAL    only in reference DEVC G14A03                                
    REAL    only in reference DEVC G14A08                                
    REAL    only in reference DEVC G18A01                                
    REAL    only in reference DEVC G18A03                                
    REAL    only in reference DEVC G18A08                                
    REAL    only in reference DEVC G10A01                                
    REAL    only in reference DEVC G10A03                                
    REAL    only in reference DEVC G10A08                                
    REAL    only in reference DEVC G24A01                                
    REAL    only in reference DEVC G24A03                                
    REAL    only in reference DEVC G24A08                                
    REAL    only in reference DEVC G15A01                                
    REAL    only in reference DEVC G15A03                                
    REAL    only in reference DEVC G15A08                                
    REAL    only in reference DEVC G19A01                                
    REAL    only in reference DEVC G19A03                                
    REAL    only in reference DEVC G19A08                                
    REAL    only in reference DEVC G16A01                                
    REAL    only in reference DEVC G16A03                                
    REAL    only in reference DEVC G16A08                                
    REAL    only in reference DEVC G23A01                                
    REAL    only in reference DEVC G23A03                                
    REAL    only in reference DEVC G23A08                                
    REAL    only in reference DEVC G22A01                                
    REAL    only in reference DEVC G22A03                                
    REAL    only in reference DEVC G22A08                                
    REAL    only in reference DEVC G21A01                                
    REAL    only in reference DEVC G21A03                                
    REAL    only in reference DEVC G21A08                                
    REAL    only in reference DEVC U                                     
    REAL    only in reference DEVC True                                  
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -15.7,15.7,-15.7,15.7,0,0      
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC CH4_1                                 
    REAL    only in ours      DEVC CH4_2                                 
    REAL    only in ours      DEVC CH4_3                                 
    REAL    only in ours      DEVC CH4_4                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         WIND#1                                     DIRECTION=270
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Coyote6.fds  -  124 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=100,100,32 ours=100,60,20
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-20,80,-50,50,0,32 ours=-100,300,-120,120,0,40
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    differs           TIME                                       T_BEGIN: ref=-200 ours=0
    REAL    differs           TIME                                       T_END: ref=200 ours=182
    REAL    ours only         MISC                                       TMPA=24.1
    REAL    differs           WIND#1                                     TMP_REF: ref=24.13 ours=24.1
    REAL    differs           WIND#1                                     Z_REF: ref=0.5 ours=10
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference VENT LNG_SOURCE XB -16,16,-16,16,0,0       
    REAL    only in reference VENT GROUND MB ZMIN                        
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY               
    REAL    only in reference SLCF PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF PBZ=1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC G17A01                                
    REAL    only in reference DEVC G17A03                                
    REAL    only in reference DEVC G17A08                                
    REAL    only in reference DEVC G09A01                                
    REAL    only in reference DEVC G09A03                                
    REAL    only in reference DEVC G09A08                                
    REAL    only in reference DEVC G11A01                                
    REAL    only in reference DEVC G11A03                                
    REAL    only in reference DEVC G11A08                                
    REAL    only in reference DEVC T03A01                                
    REAL    only in reference DEVC T03A03                                
    REAL    only in reference DEVC T03A08                                
    REAL    only in reference DEVC G06A01                                
    REAL    only in reference DEVC G06A03                                
    REAL    only in reference DEVC G06A08                                
    REAL    only in reference DEVC T04A01                                
    REAL    only in reference DEVC T04A03                                
    REAL    only in reference DEVC T04A08                                
    REAL    only in reference DEVC G12A01                                
    REAL    only in reference DEVC G12A03                                
    REAL    only in reference DEVC G12A08                                
    REAL    only in reference DEVC G13A01                                
    REAL    only in reference DEVC G13A03                                
    REAL    only in reference DEVC G13A08                                
    REAL    only in reference DEVC G20A01                                
    REAL    only in reference DEVC G20A03                                
    REAL    only in reference DEVC G20A08                                
    REAL    only in reference DEVC G03A01                                
    REAL    only in reference DEVC G03A03                                
    REAL    only in reference DEVC G03A08                                
    REAL    only in reference DEVC G04A01                                
    REAL    only in reference DEVC G04A03                                
    REAL    only in reference DEVC G04A08                                
    REAL    only in reference DEVC T02A01                                
    REAL    only in reference DEVC T02A03                                
    REAL    only in reference DEVC T02A08                                
    REAL    only in reference DEVC G05A01                                
    REAL    only in reference DEVC G05A03                                
    REAL    only in reference DEVC G05A08                                
    REAL    only in reference DEVC G02A01                                
    REAL    only in reference DEVC G02A03                                
    REAL    only in reference DEVC G02A08                                
    REAL    only in reference DEVC T05A01                                
    REAL    only in reference DEVC T05A03                                
    REAL    only in reference DEVC T05A08                                
    REAL    only in reference DEVC G07A01                                
    REAL    only in reference DEVC G07A03                                
    REAL    only in reference DEVC G07A08                                
    REAL    only in reference DEVC T06A01                                
    REAL    only in reference DEVC T06A03                                
    REAL    only in reference DEVC T06A08                                
    REAL    only in reference DEVC G25A01                                
    REAL    only in reference DEVC G25A03                                
    REAL    only in reference DEVC G25A08                                
    REAL    only in reference DEVC G14A01                                
    REAL    only in reference DEVC G14A03                                
    REAL    only in reference DEVC G14A08                                
    REAL    only in reference DEVC G18A01                                
    REAL    only in reference DEVC G18A03                                
    REAL    only in reference DEVC G18A08                                
    REAL    only in reference DEVC G10A01                                
    REAL    only in reference DEVC G10A03                                
    REAL    only in reference DEVC G10A08                                
    REAL    only in reference DEVC G24A01                                
    REAL    only in reference DEVC G24A03                                
    REAL    only in reference DEVC G24A08                                
    REAL    only in reference DEVC G15A01                                
    REAL    only in reference DEVC G15A03                                
    REAL    only in reference DEVC G15A08                                
    REAL    only in reference DEVC G19A01                                
    REAL    only in reference DEVC G19A03                                
    REAL    only in reference DEVC G19A08                                
    REAL    only in reference DEVC G16A01                                
    REAL    only in reference DEVC G16A03                                
    REAL    only in reference DEVC G16A08                                
    REAL    only in reference DEVC G23A01                                
    REAL    only in reference DEVC G23A03                                
    REAL    only in reference DEVC G23A08                                
    REAL    only in reference DEVC G22A01                                
    REAL    only in reference DEVC G22A03                                
    REAL    only in reference DEVC G22A08                                
    REAL    only in reference DEVC G21A01                                
    REAL    only in reference DEVC G21A03                                
    REAL    only in reference DEVC G21A08                                
    REAL    only in reference DEVC U                                     
    REAL    only in reference DEVC True                                  
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -15.3,15.3,-15.3,15.3,0,0      
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC CH4_1                                 
    REAL    only in ours      DEVC CH4_2                                 
    REAL    only in ours      DEVC CH4_3                                 
    REAL    only in ours      DEVC CH4_4                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         WIND#1                                     DIRECTION=270
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Falcon1.fds  -  117 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=100,100,32 ours=100,60,20
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-20,80,-50,50,0,32 ours=-100,300,-120,120,0,40
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    differs           TIME                                       T_BEGIN: ref=-200 ours=0
    REAL    differs           TIME                                       T_END: ref=400 ours=231
    REAL    ours only         MISC                                       TMPA=32.2
    REAL    differs           WIND#1                                     DIRECTION: ref=279.4 ours=270
    REAL    differs           WIND#1                                     Z_REF: ref=1 ours=10
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference OBST INERT XB -88.01,-87.99,-22.01,22.01,0,8.7 
    REAL    only in reference OBST INERT XB -0.01,0.01,-22.01,22.01,0,8.7 
    REAL    only in reference OBST INERT XB -87.99,-0.01,-22.01,-21.99,0,8.7 
    REAL    only in reference OBST INERT XB -87.99,-0.01,21.99,22.01,0,8.7 
    REAL    only in reference OBST INERT XB -62.99,-63.01,-8.55,8.55,0,13.3 
    REAL    only in reference OBST POND XB -62,-2,-20,20,0,0.5           
    REAL    only in reference VENT LNG_SOURCE XB -32,-2,0,20,0.5,0.5     
    REAL    only in reference VENT LNG_SOURCE XB -62,-32,0,20,0.5,0.5    
    REAL    only in reference VENT LNG_SOURCE XB -62,-32,-20,0,0.5,0.5   
    REAL    only in reference VENT LNG_SOURCE XB -32,-2,-20,0,0.5,0.5    
    REAL    only in reference VENT GROUND MB ZMIN                        
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SURF POND                                  
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY               
    REAL    only in reference SLCF PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF PBZ=1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC C01A01                                
    REAL    only in reference DEVC C01A05                                
    REAL    only in reference DEVC C01A11                                
    REAL    only in reference DEVC C01A17                                
    REAL    only in reference DEVC C03A01                                
    REAL    only in reference DEVC C03A05                                
    REAL    only in reference DEVC C03A11                                
    REAL    only in reference DEVC C03A17                                
    REAL    only in reference DEVC C04A01                                
    REAL    only in reference DEVC C04A05                                
    REAL    only in reference DEVC C04A11                                
    REAL    only in reference DEVC C04A17                                
    REAL    only in reference DEVC C05A01                                
    REAL    only in reference DEVC C05A05                                
    REAL    only in reference DEVC C05A11                                
    REAL    only in reference DEVC C05A17                                
    REAL    only in reference DEVC C06A01                                
    REAL    only in reference DEVC C06A05                                
    REAL    only in reference DEVC C06A17                                
    REAL    only in reference DEVC C07A01                                
    REAL    only in reference DEVC C07A05                                
    REAL    only in reference DEVC C07A11                                
    REAL    only in reference DEVC C07A17                                
    REAL    only in reference DEVC C08A01                                
    REAL    only in reference DEVC C08A05                                
    REAL    only in reference DEVC C08A11                                
    REAL    only in reference DEVC C09A01                                
    REAL    only in reference DEVC C09A05                                
    REAL    only in reference DEVC C09A11                                
    REAL    only in reference DEVC C10A01                                
    REAL    only in reference DEVC C10A05                                
    REAL    only in reference DEVC C10A11                                
    REAL    only in reference DEVC C10A17                                
    REAL    only in reference DEVC C11A01                                
    REAL    only in reference DEVC C11A05                                
    REAL    only in reference DEVC C11A11                                
    REAL    only in reference DEVC C11A17                                
    REAL    only in reference DEVC C12A01                                
    REAL    only in reference DEVC C12A05                                
    REAL    only in reference DEVC C12A11                                
    REAL    only in reference DEVC C12A17                                
    REAL    only in reference DEVC C13A01                                
    REAL    only in reference DEVC C13A05                                
    REAL    only in reference DEVC C13A11                                
    REAL    only in reference DEVC C14A01                                
    REAL    only in reference DEVC C14A05                                
    REAL    only in reference DEVC C14A11                                
    REAL    only in reference DEVC C15A01                                
    REAL    only in reference DEVC C15A05                                
    REAL    only in reference DEVC C15A11                                
    REAL    only in reference DEVC C16A05                                
    REAL    only in reference DEVC C16A11                                
    REAL    only in reference DEVC C17A05                                
    REAL    only in reference DEVC C17A11                                
    REAL    only in reference DEVC C17A17                                
    REAL    only in reference DEVC C18A01                                
    REAL    only in reference DEVC C18A11                                
    REAL    only in reference DEVC C19A05                                
    REAL    only in reference DEVC C19A11                                
    REAL    only in reference DEVC C20A05                                
    REAL    only in reference DEVC C20A11                                
    REAL    only in reference DEVC C21A01                                
    REAL    only in reference DEVC C21A05                                
    REAL    only in reference DEVC C21A11                                
    REAL    only in reference DEVC U                                     
    REAL    only in reference DEVC True                                  
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -9.75,9.75,-48.75,-29.25,0,0   
    REAL    only in ours      VENT LNG XB -9.75,9.75,-23.4,-3.9,0,0      
    REAL    only in ours      VENT LNG XB -9.75,9.75,3.9,23.4,0,0        
    REAL    only in ours      VENT LNG XB -9.75,9.75,29.25,48.75,0,0     
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC CH4_1                                 
    REAL    only in ours      DEVC CH4_2                                 
    REAL    only in ours      DEVC CH4_3                                 
    REAL    only in ours      DEVC CH4_4                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Falcon3.fds  -  113 real, 7 benign

    REAL    differs           MESH#1                                     IJK: ref=100,100,32 ours=100,60,20
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-20,80,-50,50,0,32 ours=-100,300,-120,120,0,40
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    differs           TIME                                       T_BEGIN: ref=-200 ours=0
    REAL    differs           TIME                                       T_END: ref=400 ours=254
    REAL    ours only         MISC                                       TMPA=35
    REAL    differs           WIND#1                                     DIRECTION: ref=266.7 ours=270
    REAL    differs           WIND#1                                     Z_REF: ref=1 ours=10
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference OBST INERT XB -88.01,-87.99,-22.01,22.01,0,8.7 
    REAL    only in reference OBST INERT XB -0.01,0.01,-22.01,22.01,0,8.7 
    REAL    only in reference OBST INERT XB -87.99,-0.01,-22.01,-21.99,0,8.7 
    REAL    only in reference OBST INERT XB -87.99,-0.01,21.99,22.01,0,8.7 
    REAL    only in reference OBST INERT XB -62.99,-63.01,-8.55,8.55,0,13.3 
    REAL    only in reference OBST POND XB -62,-2,-20,20,0,0.5           
    REAL    only in reference VENT LNG_SOURCE XB -32,-16,1,17,0.5,0.5    
    REAL    only in reference VENT LNG_SOURCE XB -49,-33,1,17,0.5,0.5    
    REAL    only in reference VENT LNG_SOURCE XB -49,-33,-17,-1,0.5,0.5  
    REAL    only in reference VENT LNG_SOURCE XB -32,-16,-17,-1,0.5,0.5  
    REAL    only in reference VENT GROUND MB ZMIN                        
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SURF POND                                  
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY               
    REAL    only in reference SLCF PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF PBZ=1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC C01A01                                
    REAL    only in reference DEVC C01A05                                
    REAL    only in reference DEVC C01A11                                
    REAL    only in reference DEVC C01A17                                
    REAL    only in reference DEVC C02A01                                
    REAL    only in reference DEVC C02A05                                
    REAL    only in reference DEVC C02A11                                
    REAL    only in reference DEVC C02A17                                
    REAL    only in reference DEVC C03A01                                
    REAL    only in reference DEVC C03A05                                
    REAL    only in reference DEVC C03A11                                
    REAL    only in reference DEVC C05A01                                
    REAL    only in reference DEVC C05A05                                
    REAL    only in reference DEVC C05A11                                
    REAL    only in reference DEVC C05A17                                
    REAL    only in reference DEVC C06A01                                
    REAL    only in reference DEVC C06A11                                
    REAL    only in reference DEVC C06A17                                
    REAL    only in reference DEVC C07A17                                
    REAL    only in reference DEVC C08A01                                
    REAL    only in reference DEVC C08A05                                
    REAL    only in reference DEVC C09A01                                
    REAL    only in reference DEVC C09A05                                
    REAL    only in reference DEVC C09A11                                
    REAL    only in reference DEVC C10A01                                
    REAL    only in reference DEVC C10A05                                
    REAL    only in reference DEVC C10A11                                
    REAL    only in reference DEVC C10A17                                
    REAL    only in reference DEVC C11A01                                
    REAL    only in reference DEVC C11A05                                
    REAL    only in reference DEVC C11A11                                
    REAL    only in reference DEVC C11A17                                
    REAL    only in reference DEVC C12A01                                
    REAL    only in reference DEVC C12A05                                
    REAL    only in reference DEVC C12A11                                
    REAL    only in reference DEVC C12A17                                
    REAL    only in reference DEVC C13A01                                
    REAL    only in reference DEVC C13A05                                
    REAL    only in reference DEVC C13A11                                
    REAL    only in reference DEVC C14A01                                
    REAL    only in reference DEVC C14A05                                
    REAL    only in reference DEVC C14A11                                
    REAL    only in reference DEVC C15A01                                
    REAL    only in reference DEVC C15A05                                
    REAL    only in reference DEVC C16A01                                
    REAL    only in reference DEVC C16A05                                
    REAL    only in reference DEVC C16A11                                
    REAL    only in reference DEVC C17A01                                
    REAL    only in reference DEVC C17A05                                
    REAL    only in reference DEVC C18A01                                
    REAL    only in reference DEVC C18A05                                
    REAL    only in reference DEVC C18A11                                
    REAL    only in reference DEVC C19A01                                
    REAL    only in reference DEVC C19A05                                
    REAL    only in reference DEVC C20A01                                
    REAL    only in reference DEVC C20A05                                
    REAL    only in reference DEVC C20A11                                
    REAL    only in reference DEVC C21A01                                
    REAL    only in reference DEVC C21A05                                
    REAL    only in reference DEVC C21A11                                
    REAL    only in reference DEVC U                                     
    REAL    only in reference DEVC True                                  
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -8,8,-40,-24,0,0               
    REAL    only in ours      VENT LNG XB -8,8,-19.2,-3.2,0,0            
    REAL    only in ours      VENT LNG XB -8,8,3.2,19.2,0,0              
    REAL    only in ours      VENT LNG XB -8,8,24,40,0,0                 
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC CH4_1                                 
    REAL    only in ours      DEVC CH4_2                                 
    REAL    only in ours      DEVC CH4_3                                 
    REAL    only in ours      DEVC CH4_4                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## Falcon4.fds  -  119 real, 7 benign

    REAL    differs           MESH#1                                     IJK: ref=100,100,32 ours=100,60,20
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-20,80,-50,50,0,32 ours=-100,300,-120,120,0,40
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    differs           TIME                                       T_BEGIN: ref=-200 ours=0
    REAL    differs           TIME                                       T_END: ref=600 ours=401
    REAL    ours only         MISC                                       TMPA=30.8
    REAL    differs           WIND#1                                     DIRECTION: ref=275.8 ours=270
    REAL    differs           WIND#1                                     Z_REF: ref=1 ours=10
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference OBST INERT XB -88.01,-87.99,-22.01,22.01,0,8.7 
    REAL    only in reference OBST INERT XB -0.01,0.01,-22.01,22.01,0,8.7 
    REAL    only in reference OBST INERT XB -87.99,-0.01,-22.01,-21.99,0,8.7 
    REAL    only in reference OBST INERT XB -87.99,-0.01,21.99,22.01,0,8.7 
    REAL    only in reference OBST INERT XB -62.99,-63.01,-8.55,8.55,0,13.3 
    REAL    only in reference OBST POND XB -62,-2,-20,20,0,0.5           
    REAL    only in reference VENT LNG_SOURCE XB -32,-2,0,20,0.5,0.5     
    REAL    only in reference VENT LNG_SOURCE XB -62,-32,0,20,0.5,0.5    
    REAL    only in reference VENT LNG_SOURCE XB -62,-32,-20,0,0.5,0.5   
    REAL    only in reference VENT LNG_SOURCE XB -32,-2,-20,0,0.5,0.5    
    REAL    only in reference VENT GROUND MB ZMIN                        
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SURF POND                                  
    REAL    only in reference SURF GROUND                                
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY               
    REAL    only in reference SLCF PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF PBZ=1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC C01A01                                
    REAL    only in reference DEVC C01A05                                
    REAL    only in reference DEVC C01A11                                
    REAL    only in reference DEVC C01A17                                
    REAL    only in reference DEVC C02A01                                
    REAL    only in reference DEVC C02A05                                
    REAL    only in reference DEVC C02A11                                
    REAL    only in reference DEVC C02A17                                
    REAL    only in reference DEVC C03A01                                
    REAL    only in reference DEVC C03A05                                
    REAL    only in reference DEVC C03A11                                
    REAL    only in reference DEVC C03A17                                
    REAL    only in reference DEVC C04A01                                
    REAL    only in reference DEVC C04A05                                
    REAL    only in reference DEVC C04A11                                
    REAL    only in reference DEVC C04A17                                
    REAL    only in reference DEVC C05A01                                
    REAL    only in reference DEVC C05A05                                
    REAL    only in reference DEVC C05A11                                
    REAL    only in reference DEVC C07A01                                
    REAL    only in reference DEVC C07A05                                
    REAL    only in reference DEVC C07A11                                
    REAL    only in reference DEVC C08A01                                
    REAL    only in reference DEVC C08A05                                
    REAL    only in reference DEVC C08A11                                
    REAL    only in reference DEVC C09A01                                
    REAL    only in reference DEVC C09A05                                
    REAL    only in reference DEVC C09A11                                
    REAL    only in reference DEVC C09A17                                
    REAL    only in reference DEVC C10A01                                
    REAL    only in reference DEVC C10A05                                
    REAL    only in reference DEVC C10A11                                
    REAL    only in reference DEVC C10A17                                
    REAL    only in reference DEVC C11A01                                
    REAL    only in reference DEVC C11A05                                
    REAL    only in reference DEVC C11A11                                
    REAL    only in reference DEVC C11A17                                
    REAL    only in reference DEVC C12A01                                
    REAL    only in reference DEVC C12A05                                
    REAL    only in reference DEVC C12A11                                
    REAL    only in reference DEVC C12A17                                
    REAL    only in reference DEVC C13A01                                
    REAL    only in reference DEVC C13A05                                
    REAL    only in reference DEVC C13A11                                
    REAL    only in reference DEVC C13A17                                
    REAL    only in reference DEVC C14A01                                
    REAL    only in reference DEVC C14A05                                
    REAL    only in reference DEVC C14A11                                
    REAL    only in reference DEVC C15A01                                
    REAL    only in reference DEVC C15A05                                
    REAL    only in reference DEVC C15A11                                
    REAL    only in reference DEVC C16A01                                
    REAL    only in reference DEVC C16A05                                
    REAL    only in reference DEVC C17A01                                
    REAL    only in reference DEVC C17A05                                
    REAL    only in reference DEVC C17A11                                
    REAL    only in reference DEVC C18A01                                
    REAL    only in reference DEVC C18A05                                
    REAL    only in reference DEVC C19A01                                
    REAL    only in reference DEVC C19A05                                
    REAL    only in reference DEVC C19A11                                
    REAL    only in reference DEVC C20A01                                
    REAL    only in reference DEVC C20A05                                
    REAL    only in reference DEVC C21A01                                
    REAL    only in reference DEVC C21A05                                
    REAL    only in reference DEVC C21A11                                
    REAL    only in reference DEVC U                                     
    REAL    only in reference DEVC True                                  
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -5.4,5.4,-27,-16.2,0,0         
    REAL    only in ours      VENT LNG XB -5.4,5.4,-12.96,-2.16,0,0      
    REAL    only in ours      VENT LNG XB -5.4,5.4,2.16,12.96,0,0        
    REAL    only in ours      VENT LNG XB -5.4,5.4,16.2,27,0,0           
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC CH4_1                                 
    REAL    only in ours      DEVC CH4_2                                 
    REAL    only in ours      DEVC CH4_3                                 
    REAL    only in ours      DEVC CH4_4                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## MaplinSands27.fds  -  66 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=100,100,32 ours=100,60,20
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-20,80,-50,50,0,32 ours=-100,300,-120,120,0,40
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    differs           TIME                                       T_BEGIN: ref=-200 ours=0
    REAL    differs           TIME                                       T_END: ref=400 ours=260
    REAL    ours only         MISC                                       TMPA=14.9
    REAL    differs           WIND#1                                     Z_REF: ref=2 ours=10
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference VENT LNG_SOURCE XB -7,7,-7,7,0,0           
    REAL    only in reference VENT OCEAN MB ZMIN                         
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SURF OCEAN                                 
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY               
    REAL    only in reference SLCF PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF PBZ=1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=3 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC C1A00                                 
    REAL    only in reference DEVC C1A01                                 
    REAL    only in reference DEVC C1A02                                 
    REAL    only in reference DEVC C2A00                                 
    REAL    only in reference DEVC C2A01                                 
    REAL    only in reference DEVC C2A02                                 
    REAL    only in reference DEVC C3A02                                 
    REAL    only in reference DEVC C4A00                                 
    REAL    only in reference DEVC C4A01                                 
    REAL    only in reference DEVC C4A02                                 
    REAL    only in reference DEVC C5A01                                 
    REAL    only in reference DEVC C6A00                                 
    REAL    only in reference DEVC C6A01                                 
    REAL    only in reference DEVC C6A02                                 
    REAL    only in reference DEVC C7A00                                 
    REAL    only in reference DEVC C7A01                                 
    REAL    only in reference DEVC C7A02                                 
    REAL    only in reference DEVC C8A00                                 
    REAL    only in reference DEVC C8A01                                 
    REAL    only in reference DEVC C8A02                                 
    REAL    only in reference DEVC C9A00                                 
    REAL    only in reference DEVC C9A01                                 
    REAL    only in reference DEVC C9A02                                 
    REAL    only in reference DEVC C10A00                                
    REAL    only in reference DEVC C10A01                                
    REAL    only in reference DEVC C10A02                                
    REAL    only in reference DEVC U                                     
    REAL    only in reference DEVC True                                  
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -6.65,6.65,-6.65,6.65,0,0      
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC CH4_1                                 
    REAL    only in ours      DEVC CH4_2                                 
    REAL    only in ours      DEVC CH4_3                                 
    REAL    only in ours      DEVC CH4_4                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=101325
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         WIND#1                                     DIRECTION=270
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## MaplinSands34.fds  -  46 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=100,100,32 ours=100,60,20
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-20,80,-50,50,0,32 ours=-100,300,-120,120,0,40
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    differs           TIME                                       T_BEGIN: ref=-200 ours=0
    REAL    differs           TIME                                       T_END: ref=500 ours=195
    REAL    ours only         MISC                                       TMPA=15.2
    REAL    differs           WIND#1                                     Z_REF: ref=2 ours=10
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference VENT LNG_SOURCE XB -7,7,-7,7,0,0           
    REAL    only in reference VENT OCEAN MB ZMIN                         
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SURF OCEAN                                 
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY               
    REAL    only in reference SLCF PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF PBZ=1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=3 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC C1A00                                 
    REAL    only in reference DEVC C1A01                                 
    REAL    only in reference DEVC C1A02                                 
    REAL    only in reference DEVC C2A00                                 
    REAL    only in reference DEVC C2A01                                 
    REAL    only in reference DEVC C2A02                                 
    REAL    only in reference DEVC U                                     
    REAL    only in reference DEVC True                                  
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -6.4,6.4,-6.4,6.4,0,0          
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC CH4_1                                 
    REAL    only in ours      DEVC CH4_2                                 
    REAL    only in ours      DEVC CH4_3                                 
    REAL    only in ours      DEVC CH4_4                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=101325
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         WIND#1                                     DIRECTION=270
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True

## MaplinSands35.fds  -  51 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=100,100,32 ours=100,60,20
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-20,80,-50,50,0,32 ours=-100,300,-120,120,0,40
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    differs           TIME                                       T_BEGIN: ref=-200 ours=0
    REAL    differs           TIME                                       T_END: ref=400 ours=235
    REAL    ours only         MISC                                       TMPA=16.1
    REAL    reference only    WIND#1                                     RAMP_DIRECTION_T=THETA
    REAL    differs           WIND#1                                     Z_REF: ref=2 ours=10
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference VENT LNG_SOURCE XB -7,7,-7,7,0,0           
    REAL    only in reference VENT OCEAN MB ZMIN                         
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SURF OCEAN                                 
    REAL    only in reference SURF LNG_SOURCE                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY               
    REAL    only in reference SLCF PBY=0 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF PBZ=1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=3 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC C1A00                                 
    REAL    only in reference DEVC C1A01                                 
    REAL    only in reference DEVC C1A02                                 
    REAL    only in reference DEVC C2A00                                 
    REAL    only in reference DEVC C2A01                                 
    REAL    only in reference DEVC C2A02                                 
    REAL    only in reference DEVC C3A00                                 
    REAL    only in reference DEVC C3A01                                 
    REAL    only in reference DEVC C3A02                                 
    REAL    only in reference DEVC U                                     
    REAL    only in reference DEVC True                                  
    REAL    only in reference RAMP THETA                                 
    REAL    only in reference RAMP LNG_RAMP                              
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      VENT LNG XB -7.2,7.2,-7.2,7.2,0,0          
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC CH4_1                                 
    REAL    only in ours      DEVC CH4_2                                 
    REAL    only in ours      DEVC CH4_3                                 
    REAL    only in ours      DEVC CH4_4                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  reference only    MISC                                       P_INF=101325
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         WIND#1                                     DIRECTION=270
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         DUMP                                       SMOKE3D=True
