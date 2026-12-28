# BRE_Spray: FireTwins-generated vs firemodels/fds Validation input files

## BRE_Spray_A_1.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_A                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_A_2.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_A                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_A_3.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_A                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_A_4.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_A                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_A_5.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_A                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_A_6.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_A                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_A_7.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_A                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_A_8.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_A                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_B_1.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_B_2.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_B_3.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_B_4.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_B_5.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_B_6.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_B_7.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_B_8.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_D_1.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_D                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_D_2.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_D                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_D_3.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_D                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_D_4.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_D                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_D_5.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_D                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_D_6.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_D                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_D_7.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_D                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       

## BRE_Spray_D_8.fds  -  44 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=40,20,30 ours=50,30,28
    REAL    differs           MESH#1                                     XB: ref=-2,2,-1,1,0,3 ours=-0.5,4.5,-1.5,1.5,0,2.8
    REAL    reference only    TIME                                       DT=0.05
    REAL    differs           TIME                                       T_END: ref=15 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=0.1 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    differs           DUMP                                       DT_PL3D: ref=30 ours=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC#1                                     
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference PART WATER DROPS                           
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=1000 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=2
    REAL    only in reference DEVC FLUX                                  
    REAL    only in reference DEVC D43                                   
    REAL    only in reference DEVC W                                     
    REAL    only in reference PROP PDPA_D43                              
    REAL    only in reference PROP PDPA_W                                
    REAL    only in reference SLCF PBY=0 QUANTITY=INTEGRATED INTENSITY   
    REAL    only in reference SLCF PART_ID=WATER DROPS PBY=0 QUANTITY=MPUV 
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,2,3            
    REAL    only in reference VENT OPEN XB -2,-2,-0.5,0.5,0,1            
    REAL    only in reference VENT OPEN XB -2,-2,-2,-0.5,0,3             
    REAL    only in reference VENT OPEN XB -2,-2,0.5,2,0,3               
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,2,3              
    REAL    only in reference VENT OPEN XB 2,2,-0.5,0.5,0,1              
    REAL    only in reference VENT OPEN XB 2,2,-2,-0.5,0,3               
    REAL    only in reference VENT OPEN XB 2,2,0.5,2,0,3                 
    REAL    only in reference VENT HOT XB -2,-2,-0.5,0.5,1,2             
    REAL    only in reference SURF HOT                                   
    REAL    only in reference VENT COOL XB 2,2,-0.5,0.5,1,2              
    REAL    only in reference SURF COOL                                  
    REAL    only in reference RAMP HOT                                   
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      OBST INERT XB -0.1,0,-0.5,0.5,0.5,1.5      
    REAL    only in ours      VENT PANEL XB 0,0,-0.5,0.5,0.5,1.5         
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_D                              
    REAL    only in ours      DEVC NOZZLE                                
    REAL    only in ours      DEVC GAUGE                                 
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB ZMIN                          ID=OPEN_ZMIN
    benign  only in ours      MISC                                       
