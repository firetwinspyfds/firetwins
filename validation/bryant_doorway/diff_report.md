# Bryant_Doorway: FireTwins-generated vs firemodels/fds Validation input files

## Bryant_034_kW.fds  -  72 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=100,48,54 ours=127,92,80
    REAL    differs           MESH#1                                     XB: ref=-1.25,3.75,-1.2,1.2,-0.3,2.4 ours=-0.3,6.05,-2.3,2.3,0,4
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=120
    REAL    differs           MISC                                       TMPA: ref=21.5 ours=20
    REAL    reference only    REAC#1 METHANE                             FYI=METHANE, C H_4
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=378 ours=353.798
    REAL    only in reference MATL GYPSUM                                
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference OBST BURNER XB 1.8,2.1,-0.15,0.15,0.2,0.3  
    REAL    only in reference OBST GYPSUM BOARD XB 0,0.15,-1.2,1.2,0,2.4 
    REAL    only in reference HOLE  XB -0.05,0.2,-0.4,0.4,0,1.95         
    REAL    only in reference OBST GYPSUM BOARD XB 0,3.75,-1.2,1.2,-0.3,0 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,-0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,0.4,0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,0,0  
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,1.95,1.95 
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,1.2,2.4,2.4      
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,-1.2,-0.3,2.4    
    REAL    only in reference VENT OPEN XB -1.25,0,1.2,1.2,-0.3,2.4      
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=30 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC ROOM_TC                               
    REAL    only in reference DEVC DOOR_TC                               
    REAL    only in reference DEVC DOOR_Q                                
    REAL    only in reference DEVC DOOR_U                                
    REAL    only in reference DEVC DOOR_V                                
    REAL    only in reference DEVC DOOR_W                                
    REAL    only in reference DEVC VOL_FLOW                              
    REAL    only in reference DEVC MASS_FLOW                             
    REAL    only in reference DEVC HEAT_FLOW                             
    REAL    only in reference DEVC VOL_FLOW_IN                           
    REAL    only in reference DEVC MASS_FLOW_IN                          
    REAL    only in reference DEVC HEAT_FLOW_IN                          
    REAL    only in reference DEVC VOL_FLOW_OUT                          
    REAL    only in reference DEVC MASS_FLOW_OUT                         
    REAL    only in reference DEVC HEAT_FLOW_OUT                         
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,0,0.3       
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,2.7,2.8     
    REAL    only in ours      OBST WALL XB -0.1,0,-1.3,1.3,0.3,2.7       
    REAL    only in ours      OBST WALL XB 0,3.6,1.2,1.3,0.3,2.7         
    REAL    only in ours      OBST WALL XB 0,3.6,-1.3,-1.2,0.3,2.7       
    REAL    only in ours      OBST WALL XB 3.6,3.7,0.395,1.3,0.3,2.7     
    REAL    only in ours      OBST WALL XB 3.6,3.7,-1.3,-0.395,0.3,2.7   
    REAL    only in ours      OBST WALL XB 3.6,3.7,-0.395,0.395,2.26,2.7 
    REAL    only in ours      OBST WALL XB 3.7,4.07,0.395,0.495,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,-0.395,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,0.495,2.26,2.36 
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT INERT MB ZMIN                         
    REAL    only in ours      VENT BURNER XB 1.645,1.955,-0.155,0.155,0.3,0.3 
    REAL    only in ours      DEVC U_L                                   
    REAL    only in ours      DEVC T_L                                   
    REAL    only in ours      DEVC U_C                                   
    REAL    only in ours      DEVC T_C                                   
    REAL    only in ours      DEVC U_R                                   
    REAL    only in ours      DEVC T_R                                   
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=GAS
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Bryant_065_kW.fds  -  72 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=100,48,54 ours=127,92,80
    REAL    differs           MESH#1                                     XB: ref=-1.25,3.75,-1.2,1.2,-0.3,2.4 ours=-0.3,6.05,-2.3,2.3,0,4
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=120
    REAL    differs           MISC                                       TMPA: ref=21.5 ours=20
    REAL    reference only    REAC#1 METHANE                             FYI=METHANE, C H_4
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=722 ours=676.379
    REAL    only in reference MATL GYPSUM                                
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference OBST BURNER XB 1.8,2.1,-0.15,0.15,0.2,0.3  
    REAL    only in reference OBST GYPSUM BOARD XB 0,0.15,-1.2,1.2,0,2.4 
    REAL    only in reference HOLE  XB -0.05,0.2,-0.4,0.4,0,1.95         
    REAL    only in reference OBST GYPSUM BOARD XB 0,3.75,-1.2,1.2,-0.3,0 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,-0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,0.4,0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,0,0  
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,1.95,1.95 
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,1.2,2.4,2.4      
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,-1.2,-0.3,2.4    
    REAL    only in reference VENT OPEN XB -1.25,0,1.2,1.2,-0.3,2.4      
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=30 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC ROOM_TC                               
    REAL    only in reference DEVC DOOR_TC                               
    REAL    only in reference DEVC DOOR_Q                                
    REAL    only in reference DEVC DOOR_U                                
    REAL    only in reference DEVC DOOR_V                                
    REAL    only in reference DEVC DOOR_W                                
    REAL    only in reference DEVC VOL_FLOW                              
    REAL    only in reference DEVC MASS_FLOW                             
    REAL    only in reference DEVC HEAT_FLOW                             
    REAL    only in reference DEVC VOL_FLOW_IN                           
    REAL    only in reference DEVC MASS_FLOW_IN                          
    REAL    only in reference DEVC HEAT_FLOW_IN                          
    REAL    only in reference DEVC VOL_FLOW_OUT                          
    REAL    only in reference DEVC MASS_FLOW_OUT                         
    REAL    only in reference DEVC HEAT_FLOW_OUT                         
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,0,0.3       
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,2.7,2.8     
    REAL    only in ours      OBST WALL XB -0.1,0,-1.3,1.3,0.3,2.7       
    REAL    only in ours      OBST WALL XB 0,3.6,1.2,1.3,0.3,2.7         
    REAL    only in ours      OBST WALL XB 0,3.6,-1.3,-1.2,0.3,2.7       
    REAL    only in ours      OBST WALL XB 3.6,3.7,0.395,1.3,0.3,2.7     
    REAL    only in ours      OBST WALL XB 3.6,3.7,-1.3,-0.395,0.3,2.7   
    REAL    only in ours      OBST WALL XB 3.6,3.7,-0.395,0.395,2.26,2.7 
    REAL    only in ours      OBST WALL XB 3.7,4.07,0.395,0.495,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,-0.395,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,0.495,2.26,2.36 
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT INERT MB ZMIN                         
    REAL    only in ours      VENT BURNER XB 1.645,1.955,-0.155,0.155,0.3,0.3 
    REAL    only in ours      DEVC U_L                                   
    REAL    only in ours      DEVC T_L                                   
    REAL    only in ours      DEVC U_C                                   
    REAL    only in ours      DEVC T_C                                   
    REAL    only in ours      DEVC U_R                                   
    REAL    only in ours      DEVC T_R                                   
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=GAS
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Bryant_096_kW.fds  -  72 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=100,48,54 ours=127,92,80
    REAL    differs           MESH#1                                     XB: ref=-1.25,3.75,-1.2,1.2,-0.3,2.4 ours=-0.3,6.05,-2.3,2.3,0,4
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=120
    REAL    differs           MISC                                       TMPA: ref=21.5 ours=20
    REAL    reference only    REAC#1 METHANE                             FYI=METHANE, C H_4
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=1067 ours=998.959
    REAL    only in reference MATL GYPSUM                                
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference OBST BURNER XB 1.8,2.1,-0.15,0.15,0.2,0.3  
    REAL    only in reference OBST GYPSUM BOARD XB 0,0.15,-1.2,1.2,0,2.4 
    REAL    only in reference HOLE  XB -0.05,0.2,-0.4,0.4,0,1.95         
    REAL    only in reference OBST GYPSUM BOARD XB 0,3.75,-1.2,1.2,-0.3,0 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,-0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,0.4,0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,0,0  
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,1.95,1.95 
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,1.2,2.4,2.4      
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,-1.2,-0.3,2.4    
    REAL    only in reference VENT OPEN XB -1.25,0,1.2,1.2,-0.3,2.4      
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=30 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC ROOM_TC                               
    REAL    only in reference DEVC DOOR_TC                               
    REAL    only in reference DEVC DOOR_Q                                
    REAL    only in reference DEVC DOOR_U                                
    REAL    only in reference DEVC DOOR_V                                
    REAL    only in reference DEVC DOOR_W                                
    REAL    only in reference DEVC VOL_FLOW                              
    REAL    only in reference DEVC MASS_FLOW                             
    REAL    only in reference DEVC HEAT_FLOW                             
    REAL    only in reference DEVC VOL_FLOW_IN                           
    REAL    only in reference DEVC MASS_FLOW_IN                          
    REAL    only in reference DEVC HEAT_FLOW_IN                          
    REAL    only in reference DEVC VOL_FLOW_OUT                          
    REAL    only in reference DEVC MASS_FLOW_OUT                         
    REAL    only in reference DEVC HEAT_FLOW_OUT                         
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,0,0.3       
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,2.7,2.8     
    REAL    only in ours      OBST WALL XB -0.1,0,-1.3,1.3,0.3,2.7       
    REAL    only in ours      OBST WALL XB 0,3.6,1.2,1.3,0.3,2.7         
    REAL    only in ours      OBST WALL XB 0,3.6,-1.3,-1.2,0.3,2.7       
    REAL    only in ours      OBST WALL XB 3.6,3.7,0.395,1.3,0.3,2.7     
    REAL    only in ours      OBST WALL XB 3.6,3.7,-1.3,-0.395,0.3,2.7   
    REAL    only in ours      OBST WALL XB 3.6,3.7,-0.395,0.395,2.26,2.7 
    REAL    only in ours      OBST WALL XB 3.7,4.07,0.395,0.495,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,-0.395,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,0.495,2.26,2.36 
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT INERT MB ZMIN                         
    REAL    only in ours      VENT BURNER XB 1.645,1.955,-0.155,0.155,0.3,0.3 
    REAL    only in ours      DEVC U_L                                   
    REAL    only in ours      DEVC T_L                                   
    REAL    only in ours      DEVC U_C                                   
    REAL    only in ours      DEVC T_C                                   
    REAL    only in ours      DEVC U_R                                   
    REAL    only in ours      DEVC T_R                                   
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=GAS
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Bryant_128_kW.fds  -  72 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=100,48,54 ours=127,92,80
    REAL    differs           MESH#1                                     XB: ref=-1.25,3.75,-1.2,1.2,-0.3,2.4 ours=-0.3,6.05,-2.3,2.3,0,4
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=120
    REAL    differs           MISC                                       TMPA: ref=21.5 ours=20
    REAL    reference only    REAC#1 METHANE                             FYI=METHANE, C H_4
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=1422 ours=1331.95
    REAL    only in reference MATL GYPSUM                                
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference OBST BURNER XB 1.8,2.1,-0.15,0.15,0.2,0.3  
    REAL    only in reference OBST GYPSUM BOARD XB 0,0.15,-1.2,1.2,0,2.4 
    REAL    only in reference HOLE  XB -0.05,0.2,-0.4,0.4,0,1.95         
    REAL    only in reference OBST GYPSUM BOARD XB 0,3.75,-1.2,1.2,-0.3,0 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,-0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,0.4,0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,0,0  
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,1.95,1.95 
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,1.2,2.4,2.4      
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,-1.2,-0.3,2.4    
    REAL    only in reference VENT OPEN XB -1.25,0,1.2,1.2,-0.3,2.4      
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=30 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC ROOM_TC                               
    REAL    only in reference DEVC DOOR_TC                               
    REAL    only in reference DEVC DOOR_Q                                
    REAL    only in reference DEVC DOOR_U                                
    REAL    only in reference DEVC DOOR_V                                
    REAL    only in reference DEVC DOOR_W                                
    REAL    only in reference DEVC VOL_FLOW                              
    REAL    only in reference DEVC MASS_FLOW                             
    REAL    only in reference DEVC HEAT_FLOW                             
    REAL    only in reference DEVC VOL_FLOW_IN                           
    REAL    only in reference DEVC MASS_FLOW_IN                          
    REAL    only in reference DEVC HEAT_FLOW_IN                          
    REAL    only in reference DEVC VOL_FLOW_OUT                          
    REAL    only in reference DEVC MASS_FLOW_OUT                         
    REAL    only in reference DEVC HEAT_FLOW_OUT                         
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,0,0.3       
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,2.7,2.8     
    REAL    only in ours      OBST WALL XB -0.1,0,-1.3,1.3,0.3,2.7       
    REAL    only in ours      OBST WALL XB 0,3.6,1.2,1.3,0.3,2.7         
    REAL    only in ours      OBST WALL XB 0,3.6,-1.3,-1.2,0.3,2.7       
    REAL    only in ours      OBST WALL XB 3.6,3.7,0.395,1.3,0.3,2.7     
    REAL    only in ours      OBST WALL XB 3.6,3.7,-1.3,-0.395,0.3,2.7   
    REAL    only in ours      OBST WALL XB 3.6,3.7,-0.395,0.395,2.26,2.7 
    REAL    only in ours      OBST WALL XB 3.7,4.07,0.395,0.495,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,-0.395,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,0.495,2.26,2.36 
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT INERT MB ZMIN                         
    REAL    only in ours      VENT BURNER XB 1.645,1.955,-0.155,0.155,0.3,0.3 
    REAL    only in ours      DEVC U_L                                   
    REAL    only in ours      DEVC T_L                                   
    REAL    only in ours      DEVC U_C                                   
    REAL    only in ours      DEVC T_C                                   
    REAL    only in ours      DEVC U_R                                   
    REAL    only in ours      DEVC T_R                                   
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=GAS
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Bryant_160_kW.fds  -  72 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=100,48,54 ours=127,92,80
    REAL    differs           MESH#1                                     XB: ref=-1.25,3.75,-1.2,1.2,-0.3,2.4 ours=-0.3,6.05,-2.3,2.3,0,4
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=120
    REAL    differs           MISC                                       TMPA: ref=21.5 ours=20
    REAL    reference only    REAC#1 METHANE                             FYI=METHANE, C H_4
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=1778 ours=1664.93
    REAL    only in reference MATL GYPSUM                                
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference OBST BURNER XB 1.8,2.1,-0.15,0.15,0.2,0.3  
    REAL    only in reference OBST GYPSUM BOARD XB 0,0.15,-1.2,1.2,0,2.4 
    REAL    only in reference HOLE  XB -0.05,0.2,-0.4,0.4,0,1.95         
    REAL    only in reference OBST GYPSUM BOARD XB 0,3.75,-1.2,1.2,-0.3,0 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,-0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,0.4,0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,0,0  
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,1.95,1.95 
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,1.2,2.4,2.4      
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,-1.2,-0.3,2.4    
    REAL    only in reference VENT OPEN XB -1.25,0,1.2,1.2,-0.3,2.4      
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=30 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC ROOM_TC                               
    REAL    only in reference DEVC DOOR_TC                               
    REAL    only in reference DEVC DOOR_Q                                
    REAL    only in reference DEVC DOOR_U                                
    REAL    only in reference DEVC DOOR_V                                
    REAL    only in reference DEVC DOOR_W                                
    REAL    only in reference DEVC VOL_FLOW                              
    REAL    only in reference DEVC MASS_FLOW                             
    REAL    only in reference DEVC HEAT_FLOW                             
    REAL    only in reference DEVC VOL_FLOW_IN                           
    REAL    only in reference DEVC MASS_FLOW_IN                          
    REAL    only in reference DEVC HEAT_FLOW_IN                          
    REAL    only in reference DEVC VOL_FLOW_OUT                          
    REAL    only in reference DEVC MASS_FLOW_OUT                         
    REAL    only in reference DEVC HEAT_FLOW_OUT                         
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,0,0.3       
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,2.7,2.8     
    REAL    only in ours      OBST WALL XB -0.1,0,-1.3,1.3,0.3,2.7       
    REAL    only in ours      OBST WALL XB 0,3.6,1.2,1.3,0.3,2.7         
    REAL    only in ours      OBST WALL XB 0,3.6,-1.3,-1.2,0.3,2.7       
    REAL    only in ours      OBST WALL XB 3.6,3.7,0.395,1.3,0.3,2.7     
    REAL    only in ours      OBST WALL XB 3.6,3.7,-1.3,-0.395,0.3,2.7   
    REAL    only in ours      OBST WALL XB 3.6,3.7,-0.395,0.395,2.26,2.7 
    REAL    only in ours      OBST WALL XB 3.7,4.07,0.395,0.495,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,-0.395,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,0.495,2.26,2.36 
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT INERT MB ZMIN                         
    REAL    only in ours      VENT BURNER XB 1.645,1.955,-0.155,0.155,0.3,0.3 
    REAL    only in ours      DEVC U_L                                   
    REAL    only in ours      DEVC T_L                                   
    REAL    only in ours      DEVC U_C                                   
    REAL    only in ours      DEVC T_C                                   
    REAL    only in ours      DEVC U_R                                   
    REAL    only in ours      DEVC T_R                                   
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=GAS
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Bryant_320_kW.fds  -  72 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=100,48,54 ours=127,92,80
    REAL    differs           MESH#1                                     XB: ref=-1.25,3.75,-1.2,1.2,-0.3,2.4 ours=-0.3,6.05,-2.3,2.3,0,4
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=120
    REAL    differs           MISC                                       TMPA: ref=21.5 ours=20
    REAL    reference only    REAC#1 METHANE                             FYI=METHANE, C H_4
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=3556 ours=3329.86
    REAL    only in reference MATL GYPSUM                                
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference OBST BURNER XB 1.8,2.1,-0.15,0.15,0.2,0.3  
    REAL    only in reference OBST GYPSUM BOARD XB 0,0.15,-1.2,1.2,0,2.4 
    REAL    only in reference HOLE  XB -0.05,0.2,-0.4,0.4,0,1.95         
    REAL    only in reference OBST GYPSUM BOARD XB 0,3.75,-1.2,1.2,-0.3,0 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,-0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,0.4,0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,0,0  
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,1.95,1.95 
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,1.2,2.4,2.4      
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,-1.2,-0.3,2.4    
    REAL    only in reference VENT OPEN XB -1.25,0,1.2,1.2,-0.3,2.4      
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=30 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC ROOM_TC                               
    REAL    only in reference DEVC DOOR_TC                               
    REAL    only in reference DEVC DOOR_Q                                
    REAL    only in reference DEVC DOOR_U                                
    REAL    only in reference DEVC DOOR_V                                
    REAL    only in reference DEVC DOOR_W                                
    REAL    only in reference DEVC VOL_FLOW                              
    REAL    only in reference DEVC MASS_FLOW                             
    REAL    only in reference DEVC HEAT_FLOW                             
    REAL    only in reference DEVC VOL_FLOW_IN                           
    REAL    only in reference DEVC MASS_FLOW_IN                          
    REAL    only in reference DEVC HEAT_FLOW_IN                          
    REAL    only in reference DEVC VOL_FLOW_OUT                          
    REAL    only in reference DEVC MASS_FLOW_OUT                         
    REAL    only in reference DEVC HEAT_FLOW_OUT                         
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,0,0.3       
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,2.7,2.8     
    REAL    only in ours      OBST WALL XB -0.1,0,-1.3,1.3,0.3,2.7       
    REAL    only in ours      OBST WALL XB 0,3.6,1.2,1.3,0.3,2.7         
    REAL    only in ours      OBST WALL XB 0,3.6,-1.3,-1.2,0.3,2.7       
    REAL    only in ours      OBST WALL XB 3.6,3.7,0.395,1.3,0.3,2.7     
    REAL    only in ours      OBST WALL XB 3.6,3.7,-1.3,-0.395,0.3,2.7   
    REAL    only in ours      OBST WALL XB 3.6,3.7,-0.395,0.395,2.26,2.7 
    REAL    only in ours      OBST WALL XB 3.7,4.07,0.395,0.495,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,-0.395,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,0.495,2.26,2.36 
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT INERT MB ZMIN                         
    REAL    only in ours      VENT BURNER XB 1.645,1.955,-0.155,0.155,0.3,0.3 
    REAL    only in ours      DEVC U_L                                   
    REAL    only in ours      DEVC T_L                                   
    REAL    only in ours      DEVC U_C                                   
    REAL    only in ours      DEVC T_C                                   
    REAL    only in ours      DEVC U_R                                   
    REAL    only in ours      DEVC T_R                                   
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=GAS
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Bryant_511_kW.fds  -  72 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=100,48,54 ours=127,92,80
    REAL    differs           MESH#1                                     XB: ref=-1.25,3.75,-1.2,1.2,-0.3,2.4 ours=-0.3,6.05,-2.3,2.3,0,4
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=120
    REAL    differs           MISC                                       TMPA: ref=21.5 ours=20
    REAL    reference only    REAC#1 METHANE                             FYI=METHANE, C H_4
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    differs           SURF BURNER                                HRRPUA: ref=5678 ours=5317.38
    REAL    only in reference MATL GYPSUM                                
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference OBST BURNER XB 1.8,2.1,-0.15,0.15,0.2,0.3  
    REAL    only in reference OBST GYPSUM BOARD XB 0,0.15,-1.2,1.2,0,2.4 
    REAL    only in reference HOLE  XB -0.05,0.2,-0.4,0.4,0,1.95         
    REAL    only in reference OBST GYPSUM BOARD XB 0,3.75,-1.2,1.2,-0.3,0 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,-0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,0.4,0.4,0,1.95 
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,0,0  
    REAL    only in reference OBST GYPSUM BOARD XB -0.15,0,-0.4,0.4,1.95,1.95 
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,1.2,2.4,2.4      
    REAL    only in reference VENT OPEN XB -1.25,0,-1.2,-1.2,-0.3,2.4    
    REAL    only in reference VENT OPEN XB -1.25,0,1.2,1.2,-0.3,2.4      
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=30 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC ROOM_TC                               
    REAL    only in reference DEVC DOOR_TC                               
    REAL    only in reference DEVC DOOR_Q                                
    REAL    only in reference DEVC DOOR_U                                
    REAL    only in reference DEVC DOOR_V                                
    REAL    only in reference DEVC DOOR_W                                
    REAL    only in reference DEVC VOL_FLOW                              
    REAL    only in reference DEVC MASS_FLOW                             
    REAL    only in reference DEVC HEAT_FLOW                             
    REAL    only in reference DEVC VOL_FLOW_IN                           
    REAL    only in reference DEVC MASS_FLOW_IN                          
    REAL    only in reference DEVC HEAT_FLOW_IN                          
    REAL    only in reference DEVC VOL_FLOW_OUT                          
    REAL    only in reference DEVC MASS_FLOW_OUT                         
    REAL    only in reference DEVC HEAT_FLOW_OUT                         
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,0,0.3       
    REAL    only in ours      OBST WALL XB -0.1,3.7,-1.3,1.3,2.7,2.8     
    REAL    only in ours      OBST WALL XB -0.1,0,-1.3,1.3,0.3,2.7       
    REAL    only in ours      OBST WALL XB 0,3.6,1.2,1.3,0.3,2.7         
    REAL    only in ours      OBST WALL XB 0,3.6,-1.3,-1.2,0.3,2.7       
    REAL    only in ours      OBST WALL XB 3.6,3.7,0.395,1.3,0.3,2.7     
    REAL    only in ours      OBST WALL XB 3.6,3.7,-1.3,-0.395,0.3,2.7   
    REAL    only in ours      OBST WALL XB 3.6,3.7,-0.395,0.395,2.26,2.7 
    REAL    only in ours      OBST WALL XB 3.7,4.07,0.395,0.495,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,-0.395,0.3,2.36 
    REAL    only in ours      OBST WALL XB 3.7,4.07,-0.495,0.495,2.26,2.36 
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT INERT MB ZMIN                         
    REAL    only in ours      VENT BURNER XB 1.645,1.955,-0.155,0.155,0.3,0.3 
    REAL    only in ours      DEVC U_L                                   
    REAL    only in ours      DEVC T_L                                   
    REAL    only in ours      DEVC U_C                                   
    REAL    only in ours      DEVC T_C                                   
    REAL    only in ours      DEVC U_R                                   
    REAL    only in ours      DEVC T_R                                   
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=GAS
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       
