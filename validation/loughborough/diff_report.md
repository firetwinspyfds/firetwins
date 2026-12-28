# Loughborough_Jet_Fires: FireTwins-generated vs firemodels/fds Validation input files

## jet1.fds  -  117 real, 7 benign

    REAL    differs           TIME                                       T_BEGIN: ref=-60 ours=0
    REAL    differs           MISC                                       HUMIDITY: ref=50 ours=40
    REAL    reference only    MISC                                       POROUS_FLOOR=False
    REAL    differs           MESH#1                                     IJK: ref=40,40,25 ours=262,200,150
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-4,4,-4,4,0,5 ours=0,52.4,-20,20,0,30
    REAL    only in reference MULT MESH                                  
    REAL    only in reference VENT GROUND                                
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    ours only         VENT OPEN MB XMIN                          L_EDDY=1
    REAL    ours only         VENT OPEN MB XMIN                          VEL_RMS=0.1
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    ours only         WIND#1                                     L=100000
    REAL    reference only    WIND#1                                     PRESSURE_GRADIENT_FORCE=0.08
    REAL    ours only         WIND#1                                     SPEED=6.3
    REAL    ours only         WIND#1                                     Z_0=0.03
    REAL    ours only         WIND#1                                     Z_REF=10.85
    REAL    only in reference SURF GROUND                                
    REAL    only in reference REAC#1 METHANE                             
    REAL    only in reference DEVC NOZZLE_1                              
    REAL    only in reference PART METHANE DROPLETS                      
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference SURF CAL_PROP                              
    REAL    only in reference OBST CAL_PROP XB -0.2,0.2,-8,8,3.4,3.6     
    REAL    only in reference OBST CAL_PROP XB -0.4,0.4,-8,8,3,3.4       
    REAL    only in reference OBST CAL_PROP XB -0.2,0.2,-8,8,2.8,3       
    REAL    only in reference PROP GAUGE                                 
    REAL    only in reference DEVC C01                                   
    REAL    only in reference DEVC C02                                   
    REAL    only in reference DEVC C03                                   
    REAL    only in reference DEVC C04                                   
    REAL    only in reference DEVC C05                                   
    REAL    only in reference DEVC C06                                   
    REAL    only in reference DEVC C07                                   
    REAL    only in reference DEVC C08                                   
    REAL    only in reference DEVC C09                                   
    REAL    only in reference DEVC C10                                   
    REAL    only in reference DEVC C11                                   
    REAL    only in reference DEVC C12                                   
    REAL    only in reference DEVC C13                                   
    REAL    only in reference DEVC C14                                   
    REAL    only in reference DEVC C15                                   
    REAL    only in reference DEVC C16                                   
    REAL    only in reference DEVC C17                                   
    REAL    only in reference DEVC C18                                   
    REAL    only in reference DEVC C19                                   
    REAL    only in reference DEVC C20                                   
    REAL    only in reference DEVC C21                                   
    REAL    only in reference DEVC C22                                   
    REAL    only in reference DEVC C23                                   
    REAL    only in reference DEVC C24                                   
    REAL    only in reference DEVC C25                                   
    REAL    only in reference DEVC C26                                   
    REAL    only in reference DEVC C27                                   
    REAL    only in reference DEVC C28                                   
    REAL    only in reference DEVC C29                                   
    REAL    only in reference DEVC C30                                   
    REAL    only in reference DEVC C31                                   
    REAL    only in reference DEVC C32                                   
    REAL    only in reference DEVC C33                                   
    REAL    only in reference DEVC C34                                   
    REAL    only in reference DEVC C35                                   
    REAL    only in reference DEVC C36                                   
    REAL    only in reference DEVC C37                                   
    REAL    only in reference DEVC C38                                   
    REAL    only in reference DEVC C39                                   
    REAL    only in reference DEVC C40                                   
    REAL    only in reference DEVC TR1                                   
    REAL    only in reference DEVC TR2                                   
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR4                                   
    REAL    only in reference DEVC R1                                    
    REAL    only in reference DEVC R2                                    
    REAL    only in reference DEVC R3                                    
    REAL    only in reference DEVC R4                                    
    REAL    only in reference DEVC R5                                    
    REAL    only in reference DEVC R6                                    
    REAL    only in reference DEVC R7                                    
    REAL    only in reference DEVC R8                                    
    REAL    only in reference DEVC R9                                    
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference CTRL PCT                                   
    REAL    only in reference DEVC L_F                                   
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=MACH NUMBER 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FLOW                                  
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF PIPE                                  
    REAL    only in ours      OBST PIPE XB 12.05,12.85,-8,8,2.8,3.2      
    REAL    only in ours      OBST PIPE XB 12.25,12.65,-8,8,2.6,2.8      
    REAL    only in ours      OBST PIPE XB 12.25,12.65,-8,8,3.2,3.4      
    REAL    only in ours      PART GAS_DROPS                             
    REAL    only in ours      PROP JET                                   
    REAL    only in ours      DEVC JET_NOZZLE                            
    REAL    only in ours      DEVC HF_PIPE_1                             
    REAL    only in ours      DEVC HF_PIPE_2                             
    REAL    only in ours      DEVC HF_PIPE_3                             
    REAL    only in ours      DEVC HF_PIPE_4                             
    REAL    only in ours      DEVC HF_PIPE_5                             
    REAL    only in ours      DEVC RAD_1                                 
    REAL    only in ours      DEVC RAD_2                                 
    REAL    only in ours      DEVC RAD_3                                 
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         VENT OPEN MB XMIN                          ID=UPWIND
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         DUMP                                       SMOKE3D=True

## jet2.fds  -  117 real, 7 benign

    REAL    differs           TIME                                       T_BEGIN: ref=-60 ours=0
    REAL    differs           MISC                                       HUMIDITY: ref=50 ours=40
    REAL    reference only    MISC                                       POROUS_FLOOR=False
    REAL    differs           MESH#1                                     IJK: ref=40,40,25 ours=342,200,150
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-4,4,-4,4,0,5 ours=0,68.4,-20,20,0,30
    REAL    only in reference MULT MESH                                  
    REAL    only in reference VENT GROUND                                
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    ours only         VENT OPEN MB XMIN                          L_EDDY=1
    REAL    ours only         VENT OPEN MB XMIN                          VEL_RMS=0.1
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    ours only         WIND#1                                     L=100000
    REAL    reference only    WIND#1                                     PRESSURE_GRADIENT_FORCE=0.08
    REAL    ours only         WIND#1                                     SPEED=6.2
    REAL    ours only         WIND#1                                     Z_0=0.03
    REAL    ours only         WIND#1                                     Z_REF=10.85
    REAL    only in reference SURF GROUND                                
    REAL    only in reference REAC#1 METHANE                             
    REAL    only in reference DEVC NOZZLE_1                              
    REAL    only in reference PART METHANE DROPLETS                      
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference SURF CAL_PROP                              
    REAL    only in reference OBST CAL_PROP XB -0.2,0.2,-8,8,3.4,3.6     
    REAL    only in reference OBST CAL_PROP XB -0.4,0.4,-8,8,3,3.4       
    REAL    only in reference OBST CAL_PROP XB -0.2,0.2,-8,8,2.8,3       
    REAL    only in reference PROP GAUGE                                 
    REAL    only in reference DEVC C01                                   
    REAL    only in reference DEVC C02                                   
    REAL    only in reference DEVC C03                                   
    REAL    only in reference DEVC C04                                   
    REAL    only in reference DEVC C05                                   
    REAL    only in reference DEVC C06                                   
    REAL    only in reference DEVC C07                                   
    REAL    only in reference DEVC C08                                   
    REAL    only in reference DEVC C09                                   
    REAL    only in reference DEVC C10                                   
    REAL    only in reference DEVC C11                                   
    REAL    only in reference DEVC C12                                   
    REAL    only in reference DEVC C13                                   
    REAL    only in reference DEVC C14                                   
    REAL    only in reference DEVC C15                                   
    REAL    only in reference DEVC C16                                   
    REAL    only in reference DEVC C17                                   
    REAL    only in reference DEVC C18                                   
    REAL    only in reference DEVC C19                                   
    REAL    only in reference DEVC C20                                   
    REAL    only in reference DEVC C21                                   
    REAL    only in reference DEVC C22                                   
    REAL    only in reference DEVC C23                                   
    REAL    only in reference DEVC C24                                   
    REAL    only in reference DEVC C25                                   
    REAL    only in reference DEVC C26                                   
    REAL    only in reference DEVC C27                                   
    REAL    only in reference DEVC C28                                   
    REAL    only in reference DEVC C29                                   
    REAL    only in reference DEVC C30                                   
    REAL    only in reference DEVC C31                                   
    REAL    only in reference DEVC C32                                   
    REAL    only in reference DEVC C33                                   
    REAL    only in reference DEVC C34                                   
    REAL    only in reference DEVC C35                                   
    REAL    only in reference DEVC C36                                   
    REAL    only in reference DEVC C37                                   
    REAL    only in reference DEVC C38                                   
    REAL    only in reference DEVC C39                                   
    REAL    only in reference DEVC C40                                   
    REAL    only in reference DEVC TR1                                   
    REAL    only in reference DEVC TR2                                   
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR4                                   
    REAL    only in reference DEVC R1                                    
    REAL    only in reference DEVC R2                                    
    REAL    only in reference DEVC R3                                    
    REAL    only in reference DEVC R4                                    
    REAL    only in reference DEVC R5                                    
    REAL    only in reference DEVC R6                                    
    REAL    only in reference DEVC R7                                    
    REAL    only in reference DEVC R8                                    
    REAL    only in reference DEVC R9                                    
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference CTRL PCT                                   
    REAL    only in reference DEVC L_F                                   
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=MACH NUMBER 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FLOW                                  
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF PIPE                                  
    REAL    only in ours      OBST PIPE XB 18.05,18.85,-8,8,2.8,3.2      
    REAL    only in ours      OBST PIPE XB 18.25,18.65,-8,8,2.6,2.8      
    REAL    only in ours      OBST PIPE XB 18.25,18.65,-8,8,3.2,3.4      
    REAL    only in ours      PART GAS_DROPS                             
    REAL    only in ours      PROP JET                                   
    REAL    only in ours      DEVC JET_NOZZLE                            
    REAL    only in ours      DEVC HF_PIPE_1                             
    REAL    only in ours      DEVC HF_PIPE_2                             
    REAL    only in ours      DEVC HF_PIPE_3                             
    REAL    only in ours      DEVC HF_PIPE_4                             
    REAL    only in ours      DEVC HF_PIPE_5                             
    REAL    only in ours      DEVC RAD_1                                 
    REAL    only in ours      DEVC RAD_2                                 
    REAL    only in ours      DEVC RAD_3                                 
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         VENT OPEN MB XMIN                          ID=UPWIND
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         DUMP                                       SMOKE3D=True

## jet3.fds  -  117 real, 7 benign

    REAL    differs           TIME                                       T_BEGIN: ref=-60 ours=0
    REAL    differs           MISC                                       HUMIDITY: ref=50 ours=40
    REAL    reference only    MISC                                       POROUS_FLOOR=False
    REAL    differs           MESH#1                                     IJK: ref=40,40,25 ours=423,200,150
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-4,4,-4,4,0,5 ours=0,84.6,-20,20,0,30
    REAL    only in reference MULT MESH                                  
    REAL    only in reference VENT GROUND                                
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    ours only         VENT OPEN MB XMIN                          L_EDDY=1
    REAL    ours only         VENT OPEN MB XMIN                          VEL_RMS=0.1
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    ours only         WIND#1                                     L=100000
    REAL    reference only    WIND#1                                     PRESSURE_GRADIENT_FORCE=0.08
    REAL    ours only         WIND#1                                     SPEED=3.6
    REAL    ours only         WIND#1                                     Z_0=0.03
    REAL    ours only         WIND#1                                     Z_REF=10.85
    REAL    only in reference SURF GROUND                                
    REAL    only in reference REAC#1 METHANE                             
    REAL    only in reference DEVC NOZZLE_1                              
    REAL    only in reference PART METHANE DROPLETS                      
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference SURF CAL_PROP                              
    REAL    only in reference OBST CAL_PROP XB -0.2,0.2,-8,8,3.4,3.6     
    REAL    only in reference OBST CAL_PROP XB -0.4,0.4,-8,8,3,3.4       
    REAL    only in reference OBST CAL_PROP XB -0.2,0.2,-8,8,2.8,3       
    REAL    only in reference PROP GAUGE                                 
    REAL    only in reference DEVC C01                                   
    REAL    only in reference DEVC C02                                   
    REAL    only in reference DEVC C03                                   
    REAL    only in reference DEVC C04                                   
    REAL    only in reference DEVC C05                                   
    REAL    only in reference DEVC C06                                   
    REAL    only in reference DEVC C07                                   
    REAL    only in reference DEVC C08                                   
    REAL    only in reference DEVC C09                                   
    REAL    only in reference DEVC C10                                   
    REAL    only in reference DEVC C11                                   
    REAL    only in reference DEVC C12                                   
    REAL    only in reference DEVC C13                                   
    REAL    only in reference DEVC C14                                   
    REAL    only in reference DEVC C15                                   
    REAL    only in reference DEVC C16                                   
    REAL    only in reference DEVC C17                                   
    REAL    only in reference DEVC C18                                   
    REAL    only in reference DEVC C19                                   
    REAL    only in reference DEVC C20                                   
    REAL    only in reference DEVC C21                                   
    REAL    only in reference DEVC C22                                   
    REAL    only in reference DEVC C23                                   
    REAL    only in reference DEVC C24                                   
    REAL    only in reference DEVC C25                                   
    REAL    only in reference DEVC C26                                   
    REAL    only in reference DEVC C27                                   
    REAL    only in reference DEVC C28                                   
    REAL    only in reference DEVC C29                                   
    REAL    only in reference DEVC C30                                   
    REAL    only in reference DEVC C31                                   
    REAL    only in reference DEVC C32                                   
    REAL    only in reference DEVC C33                                   
    REAL    only in reference DEVC C34                                   
    REAL    only in reference DEVC C35                                   
    REAL    only in reference DEVC C36                                   
    REAL    only in reference DEVC C37                                   
    REAL    only in reference DEVC C38                                   
    REAL    only in reference DEVC C39                                   
    REAL    only in reference DEVC C40                                   
    REAL    only in reference DEVC TR1                                   
    REAL    only in reference DEVC TR2                                   
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR4                                   
    REAL    only in reference DEVC R1                                    
    REAL    only in reference DEVC R2                                    
    REAL    only in reference DEVC R3                                    
    REAL    only in reference DEVC R4                                    
    REAL    only in reference DEVC R5                                    
    REAL    only in reference DEVC R6                                    
    REAL    only in reference DEVC R7                                    
    REAL    only in reference DEVC R8                                    
    REAL    only in reference DEVC R9                                    
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference CTRL PCT                                   
    REAL    only in reference DEVC L_F                                   
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=VOLUME FRACTION SPEC_ID=METHANE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=MACH NUMBER 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FLOW                                  
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF PIPE                                  
    REAL    only in ours      OBST PIPE XB 24.21,25.01,-8,8,2.8,3.2      
    REAL    only in ours      OBST PIPE XB 24.41,24.81,-8,8,2.6,2.8      
    REAL    only in ours      OBST PIPE XB 24.41,24.81,-8,8,3.2,3.4      
    REAL    only in ours      PART GAS_DROPS                             
    REAL    only in ours      PROP JET                                   
    REAL    only in ours      DEVC JET_NOZZLE                            
    REAL    only in ours      DEVC HF_PIPE_1                             
    REAL    only in ours      DEVC HF_PIPE_2                             
    REAL    only in ours      DEVC HF_PIPE_3                             
    REAL    only in ours      DEVC HF_PIPE_4                             
    REAL    only in ours      DEVC HF_PIPE_5                             
    REAL    only in ours      DEVC RAD_1                                 
    REAL    only in ours      DEVC RAD_2                                 
    REAL    only in ours      DEVC RAD_3                                 
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         VENT OPEN MB XMIN                          ID=UPWIND
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         DUMP                                       SMOKE3D=True
