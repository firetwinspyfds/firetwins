# Sippola_Aerosol_Deposition: FireTwins-generated vs firemodels/fds Validation input files

## Sippola_Test_01.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=45 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=22 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_02.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=45 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=22 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_03.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=38 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=21.8 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_04.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=46 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=22.2 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_05.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=46 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=22.4 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_06.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=43 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=24.1 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_07.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=44 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=23 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_08.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=43 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=23 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_09.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=42 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=22.9 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_10.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=46 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=23 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_11.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=44 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=23.1 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_12.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=27 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=26.9 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_13.fds  -  119 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=25.4 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_14.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=35 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=25.6 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_15.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=26 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=25.9 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_16.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=41 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=25.9 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_17.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=26 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=22 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_18.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=26 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=22 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_19.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=38 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=22.6 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_20.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=43 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=22.8 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_21.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=28 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=23.2 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_22.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=32 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=24.8 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_23.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=31 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=23.4 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_24.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=39 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=23.9 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_25.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=44 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=24.7 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_26.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=33 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=24.3 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_27.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=28 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=26.1 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_28.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=27 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=26.8 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_29.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=32 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=27 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_30.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=22 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=27.6 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## Sippola_Test_31.fds  -  120 real, 5 benign

    REAL    differs           MESH#1                                     IJK: ref=452,20,20 ours=133,10,10
    REAL    differs           MESH#1                                     XB: ref=-12.192,-8.74776,-0.0762,0.0762,-0.0762,0.0762 ours=0,2,0,0.15,0,0.15
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    differs           TIME                                       T_END: ref=35 ours=20
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    ours only         MISC                                       GRAVITATIONAL_DEPOSITION=True
    REAL    differs           MISC                                       HUMIDITY: ref=282 ours=40
    REAL    ours only         MISC                                       THERMOPHORETIC_DEPOSITION=False
    REAL    differs           MISC                                       TMPA: ref=27.2 ours=20
    REAL    ours only         MISC                                       TURBULENT_DEPOSITION=True
    REAL    reference only    SPEC AEROSOL                               MASS_FRACTION_0=1e-05
    REAL    only in reference WIND#1                                     
    REAL    only in reference VENT PERIODIC FLOW ONLY                    
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=U-VELOCITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=DENSITY SPEC_ID=AEROSOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SURF DEFAULT                               
    REAL    only in reference SURF TEST PANEL                            
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,-0.0762,-0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,-0.05334,0.05334,0.0762,0.0762 
    REAL    only in reference OBST TEST PANEL XB 0.20574,0.40386,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 0.51054,0.70866,0.0762,0.0762,-0.05334,0.0457 
    REAL    only in reference OBST TEST PANEL XB 0.81534,1.01346,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference OBST TEST PANEL XB 1.12014,1.31826,0.0762,0.0762,-0.05334,0.05334 
    REAL    only in reference DEVC B-NUM OUT                             
    REAL    only in reference DEVC T-NUM OUT                             
    REAL    only in reference DEVC S-NUM OUT                             
    REAL    only in reference DEVC DEN OUT                               
    REAL    only in reference DEVC VDEP B                                
    REAL    only in reference DEVC VDEP T                                
    REAL    only in reference DEVC VDEP S                                
    REAL    only in reference DEVC U-16                                  
    REAL    only in reference DEVC U_TAU B                               
    REAL    only in reference DEVC U_TAU T                               
    REAL    only in reference DEVC U_TAU S                               
    REAL    only in reference DEVC B1-TOTAL                              
    REAL    only in reference DEVC B2-TOTAL                              
    REAL    only in reference DEVC B3-TOTAL                              
    REAL    only in reference DEVC B4-TOTAL                              
    REAL    only in reference DEVC T1-TOTAL                              
    REAL    only in reference DEVC T2-TOTAL                              
    REAL    only in reference DEVC T3-TOTAL                              
    REAL    only in reference DEVC T4-TOTAL                              
    REAL    only in reference DEVC S1-TOTAL                              
    REAL    only in reference DEVC S2-TOTAL                              
    REAL    only in reference DEVC S3-TOTAL                              
    REAL    only in reference DEVC S4-TOTAL                              
    REAL    only in reference DEVC B1-TIMER                              
    REAL    only in reference DEVC B2-TIMER                              
    REAL    only in reference DEVC B3-TIMER                              
    REAL    only in reference DEVC B4-TIMER                              
    REAL    only in reference DEVC T1-TIMER                              
    REAL    only in reference DEVC T2-TIMER                              
    REAL    only in reference DEVC T3-TIMER                              
    REAL    only in reference DEVC T4-TIMER                              
    REAL    only in reference DEVC S1-TIMER                              
    REAL    only in reference DEVC S2-TIMER                              
    REAL    only in reference DEVC S3-TIMER                              
    REAL    only in reference DEVC S4-TIMER                              
    REAL    only in reference DEVC C_IN                                  
    REAL    only in reference DEVC C_OUT                                 
    REAL    only in reference DEVC START                                 
    REAL    only in reference DEVC TIMER                                 
    REAL    only in reference DEVC U1                                    
    REAL    only in reference DEVC U2                                    
    REAL    only in reference DEVC U3                                    
    REAL    only in reference DEVC U4                                    
    REAL    only in reference DEVC U5                                    
    REAL    only in reference DEVC U6                                    
    REAL    only in reference DEVC U7                                    
    REAL    only in reference DEVC U8                                    
    REAL    only in reference DEVC U9                                    
    REAL    only in reference DEVC U10                                   
    REAL    only in reference DEVC U11                                   
    REAL    only in reference DEVC U12                                   
    REAL    only in reference DEVC U13                                   
    REAL    only in reference DEVC U14                                   
    REAL    only in reference DEVC U15                                   
    REAL    only in reference DEVC U16                                   
    REAL    only in reference CTRL SUM                                   
    REAL    only in reference CTRL AVG                                   
    REAL    only in reference CTRL B-TOTAL                               
    REAL    only in reference CTRL T-TOTAL                               
    REAL    only in reference CTRL S-TOTAL                               
    REAL    only in reference CTRL B-TIMER                               
    REAL    only in reference CTRL T-TIMER                               
    REAL    only in reference CTRL S-TIMER                               
    REAL    only in reference CTRL B-NUM                                 
    REAL    only in reference CTRL T-NUM                                 
    REAL    only in reference CTRL S-NUM                                 
    REAL    only in reference CTRL DEN-A                                 
    REAL    only in reference CTRL DEN-B                                 
    REAL    only in reference CTRL DEN-C                                 
    REAL    only in reference CTRL DEN-D                                 
    REAL    only in reference CTRL DEN                                   
    REAL    only in reference CTRL B_CTRL                                
    REAL    only in reference CTRL T_CTRL                                
    REAL    only in reference CTRL S_CTRL                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF DUCT                                  
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT DUCT MB ZMAX                          
    REAL    only in ours      VENT DUCT MB ZMIN                          
    REAL    only in ours      VENT DUCT MB YMIN                          
    REAL    only in ours      VENT DUCT MB YMAX                          
    REAL    only in ours      DEVC DEP_CEILING                           
    REAL    only in ours      DEVC DEP_WALL                              
    REAL    only in ours      DEVC DEP_FLOOR                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       
