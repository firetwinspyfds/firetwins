# NIST_Douglas_Firs: FireTwins-generated vs firemodels/fds Validation input files

## tree_2_m_14_pc.fds  -  99 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,24 ours=50,50,60
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-1.2,1.2,-1.2,1.2,0,2.4 ours=-2.5,2.5,-2.5,2.5,0,6
    REAL    only in reference MULT MESH                                  
    REAL    differs           TIME                                       T_END: ref=30 ours=120
    REAL    only in reference VENT FOIL                                  
    REAL    only in reference SURF FOIL                                  
    REAL    only in reference MATL ALUMINUM                              
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FOLIAGE                               
    REAL    only in reference SURF SMALL ROUNDWOOD                       
    REAL    only in reference SURF MEDIUM ROUNDWOOD                      
    REAL    only in reference SURF LARGE ROUNDWOOD                       
    REAL    only in reference REAC#1 FUEL VAPOR                          
    REAL    only in reference MATL GENERIC VEGETATION                    
    REAL    reference only    MATL CHAR                                  A=465
    REAL    differs           MATL CHAR                                  CONDUCTIVITY: ref=0.052 ours=0.1
    REAL    differs           MATL CHAR                                  DENSITY: ref=300 ours=100
    REAL    reference only    MATL CHAR                                  E=68000
    REAL    reference only    MATL CHAR                                  HEAT_OF_REACTION=-25000
    REAL    reference only    MATL CHAR                                  MATL_ID(1,1)=ASH
    REAL    reference only    MATL CHAR                                  NU_MATL=0.04
    REAL    reference only    MATL CHAR                                  NU_SPEC=8.13,-7.17
    REAL    ours only         MATL CHAR                                  SPECIFIC_HEAT=1
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=C_V
    REAL    reference only    MATL CHAR                                  SPEC_ID=PRODUCTS,AIR
    REAL    reference only    MATL CHAR                                  SURFACE_OXIDATION_MODEL=True
    REAL    only in reference MATL ASH                                   
    REAL    only in reference PART FOLIAGE                               
    REAL    only in reference INIT#1                                     
    REAL    only in reference PART SMALL ROUNDWOOD                       
    REAL    only in reference INIT#2                                     
    REAL    only in reference PART MEDIUM ROUNDWOOD                      
    REAL    only in reference INIT#3                                     
    REAL    only in reference PART LARGE ROUNDWOOD                       
    REAL    only in reference INIT#4                                     
    REAL    only in reference PART IGNITOR                               
    REAL    reference only    SURF BURNER                                EMISSIVITY=1
    REAL    differs           SURF BURNER                                GEOMETRY: ref=SPHERICAL ours=CARTESIAN
    REAL    differs           SURF BURNER                                HRRPUA: ref=60 ours=59.6831
    REAL    reference only    SURF BURNER                                RADIUS=0.01
    REAL    differs           SURF BURNER                                RAMP_Q: ref=IGNITE ours=BURNER
    REAL    reference only    SURF BURNER                                RAMP_T=IGNITE
    REAL    reference only    SURF BURNER                                TMP_FRONT=1500
    REAL    only in reference INIT#5                                     
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    reference only    DUMP                                       DT_HRR=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC FOLIAGE                               
    REAL    only in reference DEVC SMALL ROUNDWOOD                       
    REAL    only in reference DEVC MEDIUM ROUNDWOOD                      
    REAL    only in reference DEVC LARGE ROUNDWOOD                       
    REAL    only in reference DEVC FOLIAGE MLR                           
    REAL    only in reference DEVC SMALL ROUNDWOOD MLR                   
    REAL    only in reference DEVC MEDIUM ROUNDWOOD MLR                  
    REAL    only in reference DEVC LARGE ROUNDWOOD MLR                   
    REAL    only in reference CTRL MLR SUM                               
    REAL    only in reference DEVC TOTAL MLR                             
    REAL    only in reference DEVC HF1                                   
    REAL    only in reference DEVC HF2                                   
    REAL    only in reference DEVC HF3                                   
    REAL    only in reference DEVC HF4                                   
    REAL    only in reference DEVC HF6                                   
    REAL    only in reference DEVC HF8                                   
    REAL    only in reference DEVC HF9                                   
    REAL    only in reference DEVC HF10                                  
    REAL    only in reference DEVC HF12                                  
    REAL    only in reference DEVC HF13                                  
    REAL    only in reference DEVC HF14                                  
    REAL    only in reference DEVC HF15                                  
    REAL    only in reference DEVC HF16                                  
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference RAMP C_V                                   
    REAL    only in reference RAMP IGNITE                                
    REAL    only in ours      MATL CELLULOSE                             
    REAL    only in ours      MATL WATER                                 
    REAL    only in ours      REAC#1 VEGETATION GAS                      
    REAL    only in ours      SURF S_FOLIAGE                             
    REAL    only in ours      SURF S_ROUND_0_3                           
    REAL    only in ours      SURF S_ROUND_3_6                           
    REAL    only in ours      SURF S_ROUND_6_10                          
    REAL    only in ours      VENT BURNER XB -0.4,0.4,-0.4,0.4,0,0       
    REAL    only in ours      INIT I_FOLIAGE                             
    REAL    only in ours      INIT I_ROUND_0_3                           
    REAL    only in ours      INIT I_ROUND_3_6                           
    REAL    only in ours      INIT I_ROUND_6_10                          
    REAL    only in ours      PART P_FOLIAGE                             
    REAL    only in ours      PART P_ROUND_0_3                           
    REAL    only in ours      PART P_ROUND_3_6                           
    REAL    only in ours      PART P_ROUND_6_10                          
    REAL    only in ours      DEVC HRR_DEVC                              
    REAL    only in ours      RAMP CP_VEG                                
    REAL    only in ours      RAMP BURNER                                
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         MATL CHAR                                  EMISSIVITY=0.9
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## tree_2_m_49_pc.fds  -  99 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,24,24 ours=50,50,60
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-1.2,1.2,-1.2,1.2,0,2.4 ours=-2.5,2.5,-2.5,2.5,0,6
    REAL    only in reference MULT MESH                                  
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    only in reference VENT FOIL                                  
    REAL    only in reference SURF FOIL                                  
    REAL    only in reference MATL ALUMINUM                              
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FOLIAGE                               
    REAL    only in reference SURF SMALL ROUNDWOOD                       
    REAL    only in reference SURF MEDIUM ROUNDWOOD                      
    REAL    only in reference SURF LARGE ROUNDWOOD                       
    REAL    only in reference REAC#1 FUEL VAPOR                          
    REAL    only in reference MATL GENERIC VEGETATION                    
    REAL    reference only    MATL CHAR                                  A=465
    REAL    differs           MATL CHAR                                  CONDUCTIVITY: ref=0.052 ours=0.1
    REAL    differs           MATL CHAR                                  DENSITY: ref=300 ours=100
    REAL    reference only    MATL CHAR                                  E=68000
    REAL    reference only    MATL CHAR                                  HEAT_OF_REACTION=-25000
    REAL    reference only    MATL CHAR                                  MATL_ID(1,1)=ASH
    REAL    reference only    MATL CHAR                                  NU_MATL=0.04
    REAL    reference only    MATL CHAR                                  NU_SPEC=8.13,-7.17
    REAL    ours only         MATL CHAR                                  SPECIFIC_HEAT=1
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=C_V
    REAL    reference only    MATL CHAR                                  SPEC_ID=PRODUCTS,AIR
    REAL    reference only    MATL CHAR                                  SURFACE_OXIDATION_MODEL=True
    REAL    only in reference MATL ASH                                   
    REAL    only in reference PART FOLIAGE                               
    REAL    only in reference INIT#1                                     
    REAL    only in reference PART SMALL ROUNDWOOD                       
    REAL    only in reference INIT#2                                     
    REAL    only in reference PART MEDIUM ROUNDWOOD                      
    REAL    only in reference INIT#3                                     
    REAL    only in reference PART LARGE ROUNDWOOD                       
    REAL    only in reference INIT#4                                     
    REAL    only in reference PART IGNITOR                               
    REAL    reference only    SURF BURNER                                EMISSIVITY=1
    REAL    differs           SURF BURNER                                GEOMETRY: ref=SPHERICAL ours=CARTESIAN
    REAL    differs           SURF BURNER                                HRRPUA: ref=60 ours=59.6831
    REAL    reference only    SURF BURNER                                RADIUS=0.01
    REAL    differs           SURF BURNER                                RAMP_Q: ref=IGNITE ours=BURNER
    REAL    reference only    SURF BURNER                                RAMP_T=IGNITE
    REAL    reference only    SURF BURNER                                TMP_FRONT=1500
    REAL    only in reference INIT#5                                     
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    reference only    DUMP                                       DT_HRR=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC FOLIAGE                               
    REAL    only in reference DEVC SMALL ROUNDWOOD                       
    REAL    only in reference DEVC MEDIUM ROUNDWOOD                      
    REAL    only in reference DEVC LARGE ROUNDWOOD                       
    REAL    only in reference DEVC FOLIAGE MLR                           
    REAL    only in reference DEVC SMALL ROUNDWOOD MLR                   
    REAL    only in reference DEVC MEDIUM ROUNDWOOD MLR                  
    REAL    only in reference DEVC LARGE ROUNDWOOD MLR                   
    REAL    only in reference CTRL MLR SUM                               
    REAL    only in reference DEVC TOTAL MLR                             
    REAL    only in reference DEVC HF1                                   
    REAL    only in reference DEVC HF2                                   
    REAL    only in reference DEVC HF3                                   
    REAL    only in reference DEVC HF4                                   
    REAL    only in reference DEVC HF6                                   
    REAL    only in reference DEVC HF8                                   
    REAL    only in reference DEVC HF9                                   
    REAL    only in reference DEVC HF10                                  
    REAL    only in reference DEVC HF12                                  
    REAL    only in reference DEVC HF13                                  
    REAL    only in reference DEVC HF14                                  
    REAL    only in reference DEVC HF15                                  
    REAL    only in reference DEVC HF16                                  
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference RAMP C_V                                   
    REAL    only in reference RAMP IGNITE                                
    REAL    only in ours      MATL CELLULOSE                             
    REAL    only in ours      MATL WATER                                 
    REAL    only in ours      REAC#1 VEGETATION GAS                      
    REAL    only in ours      SURF S_FOLIAGE                             
    REAL    only in ours      SURF S_ROUND_0_3                           
    REAL    only in ours      SURF S_ROUND_3_6                           
    REAL    only in ours      SURF S_ROUND_6_10                          
    REAL    only in ours      VENT BURNER XB -0.4,0.4,-0.4,0.4,0,0       
    REAL    only in ours      INIT I_FOLIAGE                             
    REAL    only in ours      INIT I_ROUND_0_3                           
    REAL    only in ours      INIT I_ROUND_3_6                           
    REAL    only in ours      INIT I_ROUND_6_10                          
    REAL    only in ours      PART P_FOLIAGE                             
    REAL    only in ours      PART P_ROUND_0_3                           
    REAL    only in ours      PART P_ROUND_3_6                           
    REAL    only in ours      PART P_ROUND_6_10                          
    REAL    only in ours      DEVC HRR_DEVC                              
    REAL    only in ours      RAMP CP_VEG                                
    REAL    only in ours      RAMP BURNER                                
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         MATL CHAR                                  EMISSIVITY=0.9
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## tree_5_m_26_pc.fds  -  100 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=32,32,32 ours=40,40,50
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-1.6,1.6,-1.6,1.6,0,3.2 ours=-4,4,-4,4,0,10
    REAL    only in reference MULT MESH                                  
    REAL    differs           TIME                                       T_END: ref=60 ours=120
    REAL    differs           MISC                                       TMPA: ref=28 ours=20
    REAL    only in reference VENT FOIL                                  
    REAL    only in reference SURF FOIL                                  
    REAL    only in reference MATL ALUMINUM                              
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FOLIAGE                               
    REAL    only in reference SURF SMALL ROUNDWOOD                       
    REAL    only in reference SURF MEDIUM ROUNDWOOD                      
    REAL    only in reference SURF LARGE ROUNDWOOD                       
    REAL    only in reference REAC#1 FUEL VAPOR                          
    REAL    only in reference MATL GENERIC VEGETATION                    
    REAL    reference only    MATL CHAR                                  A=465
    REAL    differs           MATL CHAR                                  CONDUCTIVITY: ref=0.052 ours=0.1
    REAL    differs           MATL CHAR                                  DENSITY: ref=300 ours=100
    REAL    reference only    MATL CHAR                                  E=68000
    REAL    reference only    MATL CHAR                                  HEAT_OF_REACTION=-25000
    REAL    reference only    MATL CHAR                                  MATL_ID(1,1)=ASH
    REAL    reference only    MATL CHAR                                  NU_MATL=0.04
    REAL    reference only    MATL CHAR                                  NU_SPEC=8.13,-7.17
    REAL    ours only         MATL CHAR                                  SPECIFIC_HEAT=1
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=C_V
    REAL    reference only    MATL CHAR                                  SPEC_ID=PRODUCTS,AIR
    REAL    reference only    MATL CHAR                                  SURFACE_OXIDATION_MODEL=True
    REAL    only in reference MATL ASH                                   
    REAL    only in reference PART FOLIAGE                               
    REAL    only in reference INIT#1                                     
    REAL    only in reference PART SMALL ROUNDWOOD                       
    REAL    only in reference INIT#2                                     
    REAL    only in reference PART MEDIUM ROUNDWOOD                      
    REAL    only in reference INIT#3                                     
    REAL    only in reference PART LARGE ROUNDWOOD                       
    REAL    only in reference INIT#4                                     
    REAL    only in reference PART IGNITOR                               
    REAL    reference only    SURF BURNER                                EMISSIVITY=1
    REAL    differs           SURF BURNER                                GEOMETRY: ref=SPHERICAL ours=CARTESIAN
    REAL    differs           SURF BURNER                                HRRPUA: ref=103 ours=134.476
    REAL    reference only    SURF BURNER                                RADIUS=0.01
    REAL    differs           SURF BURNER                                RAMP_Q: ref=IGNITE ours=BURNER
    REAL    reference only    SURF BURNER                                RAMP_T=IGNITE
    REAL    reference only    SURF BURNER                                TMP_FRONT=1500
    REAL    only in reference INIT#5                                     
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    reference only    DUMP                                       DT_HRR=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC SOLID MASS                            
    REAL    only in reference DEVC SMALL ROUNDWOOD                       
    REAL    only in reference DEVC MEDIUM ROUNDWOOD                      
    REAL    only in reference DEVC LARGE ROUNDWOOD                       
    REAL    only in reference DEVC FOLIAGE MLR                           
    REAL    only in reference DEVC SMALL ROUNDWOOD MLR                   
    REAL    only in reference DEVC MEDIUM ROUNDWOOD MLR                  
    REAL    only in reference DEVC LARGE ROUNDWOOD MLR                   
    REAL    only in reference CTRL MLR SUM                               
    REAL    only in reference DEVC TOTAL MLR                             
    REAL    only in reference DEVC HF1                                   
    REAL    only in reference DEVC HF2                                   
    REAL    only in reference DEVC HF3                                   
    REAL    only in reference DEVC HF4                                   
    REAL    only in reference DEVC HF6                                   
    REAL    only in reference DEVC HF8                                   
    REAL    only in reference DEVC HF9                                   
    REAL    only in reference DEVC HF10                                  
    REAL    only in reference DEVC HF12                                  
    REAL    only in reference DEVC HF13                                  
    REAL    only in reference DEVC HF14                                  
    REAL    only in reference DEVC HF15                                  
    REAL    only in reference DEVC HF16                                  
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=RADIATION LOSS 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference RAMP C_V                                   
    REAL    only in reference RAMP IGNITE                                
    REAL    only in ours      MATL CELLULOSE                             
    REAL    only in ours      MATL WATER                                 
    REAL    only in ours      REAC#1 VEGETATION GAS                      
    REAL    only in ours      SURF S_FOLIAGE                             
    REAL    only in ours      SURF S_ROUND_0_3                           
    REAL    only in ours      SURF S_ROUND_3_6                           
    REAL    only in ours      SURF S_ROUND_6_10                          
    REAL    only in ours      VENT BURNER XB -0.554721,0.554721,-0.554721,0.554721,0,0 
    REAL    only in ours      INIT I_FOLIAGE                             
    REAL    only in ours      INIT I_ROUND_0_3                           
    REAL    only in ours      INIT I_ROUND_3_6                           
    REAL    only in ours      INIT I_ROUND_6_10                          
    REAL    only in ours      PART P_FOLIAGE                             
    REAL    only in ours      PART P_ROUND_0_3                           
    REAL    only in ours      PART P_ROUND_3_6                           
    REAL    only in ours      PART P_ROUND_6_10                          
    REAL    only in ours      DEVC HRR_DEVC                              
    REAL    only in ours      RAMP CP_VEG                                
    REAL    only in ours      RAMP BURNER                                
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         MATL CHAR                                  EMISSIVITY=0.9
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       
