# NIST_Vent_Study: FireTwins-generated vs firemodels/fds Validation input files

## Test_01.fds  -  88 real, 16 benign

    REAL    differs           MESH#1                                     IJK: ref=40,40,35 ours=60,60,56
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,0.6,-0.2,0.6,0,0.7 ours=0,3,0,3,0,2.8
    REAL    only in reference MULT MESH                                  
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=6300 ours=6000
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF WALL                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.25,0.35,0.25,0.35,0,0.05    
    REAL    only in reference OBST WALL XB 0,1.2,-0.02,0,0,1.2           
    REAL    only in reference OBST WALL XB 0,1.2,1.2,1.22,0,1.2          
    REAL    only in reference OBST WALL XB -0.02,0,-0.02,1.22,0,1.2      
    REAL    only in reference OBST WALL XB 1.2,1.22,-0.02,1.22,0,1.2     
    REAL    only in reference OBST WALL XB 0,1.2,0,1.2,0.58,0.6          
    REAL    only in reference OBST WALL XB -0.02,1.22,-0.02,1.22,1.2,1.22 
    REAL    only in reference HOLE  XB 0.85,0.95,0.85,0.95,0.57,0.63     
    REAL    only in reference HOLE  XB 0.5,0.7,-0.03,0.03,0.02,0.32      
    REAL    only in reference HOLE  XB -0.03,0.03,0.7,0.8,0.8,1          
    REAL    only in reference HOLE  XB 1.17,1.23,0.7,0.8,0.8,1           
    REAL    only in reference HOLE  XB 0.55,0.65,-0.03,0.03,0.8,1        
    REAL    only in reference PROP SHEATHED TC                           
    REAL    only in reference DEVC TC-01                                 
    REAL    only in reference DEVC TC-02                                 
    REAL    only in reference DEVC TC-03                                 
    REAL    only in reference DEVC TC-04                                 
    REAL    only in reference DEVC TC-05                                 
    REAL    only in reference DEVC TC-06                                 
    REAL    only in reference DEVC TC-07                                 
    REAL    only in reference DEVC TC-08                                 
    REAL    only in reference DEVC TC-09                                 
    REAL    reference only    DEVC TC-10                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-10                                 XYZ: ref=0.91,0.15,0.5 ours=1.745,1.065,0.486
    REAL    reference only    DEVC TC-11                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-11                                 XYZ: ref=0.91,0.15,0.45 ours=1.745,1.065,0.4224
    REAL    reference only    DEVC TC-12                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-12                                 XYZ: ref=0.91,0.15,0.4 ours=1.745,1.065,0.372
    REAL    reference only    DEVC TC-13                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-13                                 XYZ: ref=0.91,0.15,0.35 ours=1.745,1.065,0.3208
    REAL    reference only    DEVC TC-14                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-14                                 XYZ: ref=0.91,0.15,0.3 ours=1.745,1.065,0.273
    REAL    reference only    DEVC TC-15                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-15                                 XYZ: ref=0.91,0.15,0.2 ours=1.745,1.065,0.181
    REAL    reference only    DEVC TC-16                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-16                                 XYZ: ref=0.91,0.15,0.1 ours=1.745,1.065,0.086
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBX=0.61 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.75 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.91 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF GYPSUM BOARD                          
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.016,0.016 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.606,0.606 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,1.232,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,0.895,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,2.105,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,0.905,0.895,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 2.095,2.095,0.895,2.105,0.016,1.232 
    REAL    only in ours      HOLE  XB 1.395,1.595,0.89,0.9,0.036,0.316  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,0.601,0.611 
    REAL    only in ours      HOLE  XB 1.445,1.545,0.89,0.9,0.822,1.022  
    REAL    only in ours      HOLE  XB 0.9,0.91,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 2.09,2.1,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 1.695,1.795,1.715,1.815,1.227,1.237 
    REAL    only in ours      VENT BURNER XB 1.155,1.255,1.145,1.245,0.016,0.016 
    REAL    only in ours      DEVC TC-1                                  
    REAL    only in ours      DEVC TC-2                                  
    REAL    only in ours      DEVC TC-3                                  
    REAL    only in ours      DEVC TC-4                                  
    REAL    only in ours      DEVC TC-5                                  
    REAL    only in ours      DEVC TC-6                                  
    REAL    only in ours      DEVC TC-7                                  
    REAL    only in ours      DEVC TC-8                                  
    REAL    only in ours      DEVC TC-9                                  
    benign  ours only         MESH#1                                     ID=LAB
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=LAB_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=LAB_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=LAB_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=LAB_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=LAB_ZMAX
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Test_02.fds  -  94 real, 16 benign

    REAL    differs           MESH#1                                     IJK: ref=40,40,35 ours=60,60,56
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,0.6,-0.2,0.6,0,0.7 ours=0,3,0,3,0,2.8
    REAL    only in reference MULT MESH                                  
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=6300 ours=6000
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF WALL                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference MATL ALUMINUM                              
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF ALUMINUM SLAB                         
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.25,0.35,0.25,0.35,0,0.05    
    REAL    only in reference OBST WALL XB 0,1.2,-0.02,0,0,1.2           
    REAL    only in reference OBST WALL XB 0,1.2,1.2,1.22,0,1.2          
    REAL    only in reference OBST WALL XB -0.02,0,-0.02,1.22,0,1.2      
    REAL    only in reference OBST WALL XB 1.2,1.22,-0.02,1.22,0,1.2     
    REAL    only in reference OBST WALL XB 0,1.2,0,1.2,0.58,0.6          
    REAL    only in reference OBST WALL XB -0.02,1.22,-0.02,1.22,1.2,1.22 
    REAL    only in reference OBST ALUMINUM SLAB XB 0.8,1,0.8,1,0.6,0.62 
    REAL    only in reference DEVC COVER CLOCK                           
    REAL    only in reference HOLE  XB 0.85,0.95,0.85,0.95,0.57,0.601    
    REAL    only in reference HOLE  XB 0.5,0.7,-0.03,0.03,0.02,0.32      
    REAL    only in reference HOLE  XB -0.03,0.03,0.7,0.8,0.8,1          
    REAL    only in reference HOLE  XB 1.17,1.23,0.7,0.8,0.8,1           
    REAL    only in reference HOLE  XB 0.55,0.65,-0.03,0.03,0.8,1        
    REAL    only in reference PROP SHEATHED TC                           
    REAL    only in reference DEVC TC-01                                 
    REAL    only in reference DEVC TC-02                                 
    REAL    only in reference DEVC TC-03                                 
    REAL    only in reference DEVC TC-04                                 
    REAL    only in reference DEVC TC-05                                 
    REAL    only in reference DEVC TC-06                                 
    REAL    only in reference DEVC TC-07                                 
    REAL    only in reference DEVC TC-08                                 
    REAL    only in reference DEVC TC-09                                 
    REAL    reference only    DEVC TC-10                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-10                                 XYZ: ref=0.91,0.15,0.5 ours=1.745,1.065,0.486
    REAL    reference only    DEVC TC-11                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-11                                 XYZ: ref=0.91,0.15,0.45 ours=1.745,1.065,0.4224
    REAL    reference only    DEVC TC-12                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-12                                 XYZ: ref=0.91,0.15,0.4 ours=1.745,1.065,0.372
    REAL    reference only    DEVC TC-13                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-13                                 XYZ: ref=0.91,0.15,0.35 ours=1.745,1.065,0.3208
    REAL    reference only    DEVC TC-14                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-14                                 XYZ: ref=0.91,0.15,0.3 ours=1.745,1.065,0.273
    REAL    reference only    DEVC TC-15                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-15                                 XYZ: ref=0.91,0.15,0.2 ours=1.745,1.065,0.181
    REAL    reference only    DEVC TC-16                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-16                                 XYZ: ref=0.91,0.15,0.1 ours=1.745,1.065,0.086
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBX=0.61 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.75 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.91 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF GYPSUM BOARD                          
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.016,0.016 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.606,0.606 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,1.232,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,0.895,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,2.105,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,0.905,0.895,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 2.095,2.095,0.895,2.105,0.016,1.232 
    REAL    only in ours      HOLE  XB 1.395,1.595,0.89,0.9,0.036,0.316  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,0.601,0.611 
    REAL    only in ours      HOLE  XB 1.445,1.545,0.89,0.9,0.822,1.022  
    REAL    only in ours      HOLE  XB 0.9,0.91,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 2.09,2.1,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 1.695,1.795,1.715,1.815,1.227,1.237 
    REAL    only in ours      VENT BURNER XB 1.155,1.255,1.145,1.245,0.016,0.016 
    REAL    only in ours      DEVC T_VENT_RIGHT                          
    REAL    only in ours      DEVC TC-1                                  
    REAL    only in ours      DEVC TC-2                                  
    REAL    only in ours      DEVC TC-3                                  
    REAL    only in ours      DEVC TC-4                                  
    REAL    only in ours      DEVC TC-5                                  
    REAL    only in ours      DEVC TC-6                                  
    REAL    only in ours      DEVC TC-7                                  
    REAL    only in ours      DEVC TC-8                                  
    REAL    only in ours      DEVC TC-9                                  
    REAL    only in ours      CTRL C_VENT_RIGHT                          
    benign  ours only         MESH#1                                     ID=LAB
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=LAB_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=LAB_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=LAB_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=LAB_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=LAB_ZMAX
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Test_03.fds  -  98 real, 16 benign

    REAL    differs           MESH#1                                     IJK: ref=40,40,35 ours=60,60,56
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,0.6,-0.2,0.6,0,0.7 ours=0,3,0,3,0,2.8
    REAL    only in reference MULT MESH                                  
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=6300 ours=6000
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF WALL                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference MATL ALUMINUM                              
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF ALUMINUM SLAB                         
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.25,0.35,0.25,0.35,0,0.05    
    REAL    only in reference OBST WALL XB 0,1.2,-0.02,0,0,1.2           
    REAL    only in reference OBST WALL XB 0,1.2,1.2,1.22,0,1.2          
    REAL    only in reference OBST WALL XB -0.02,0,-0.02,1.22,0,1.2      
    REAL    only in reference OBST WALL XB 1.2,1.22,-0.02,1.22,0,1.2     
    REAL    only in reference OBST WALL XB 0,1.2,0,1.2,0.58,0.6          
    REAL    only in reference OBST WALL XB -0.02,1.22,-0.02,1.22,1.2,1.22 
    REAL    only in reference OBST ALUMINUM SLAB XB 0.8,1,0.8,1,0.6,0.62 
    REAL    only in reference DEVC COVER CLOCK                           
    REAL    only in reference HOLE  XB 0.85,0.95,0.85,0.95,0.57,0.601    
    REAL    only in reference HOLE  XB 0.5,0.7,-0.03,0.03,0.02,0.32      
    REAL    only in reference HOLE  XB -0.03,0.03,0.7,0.8,0.8,1          
    REAL    only in reference HOLE  XB 0.55,0.65,-0.03,0.03,0.8,1        
    REAL    only in reference DEVC WINDOW CLOCK 1                        
    REAL    only in reference DEVC WINDOW CLOCK 2                        
    REAL    only in reference PROP SHEATHED TC                           
    REAL    only in reference DEVC TC-01                                 
    REAL    only in reference DEVC TC-02                                 
    REAL    only in reference DEVC TC-03                                 
    REAL    only in reference DEVC TC-04                                 
    REAL    only in reference DEVC TC-05                                 
    REAL    only in reference DEVC TC-06                                 
    REAL    only in reference DEVC TC-07                                 
    REAL    only in reference DEVC TC-08                                 
    REAL    only in reference DEVC TC-09                                 
    REAL    reference only    DEVC TC-10                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-10                                 XYZ: ref=0.91,0.15,0.5 ours=1.745,1.065,0.486
    REAL    reference only    DEVC TC-11                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-11                                 XYZ: ref=0.91,0.15,0.45 ours=1.745,1.065,0.4224
    REAL    reference only    DEVC TC-12                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-12                                 XYZ: ref=0.91,0.15,0.4 ours=1.745,1.065,0.372
    REAL    reference only    DEVC TC-13                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-13                                 XYZ: ref=0.91,0.15,0.35 ours=1.745,1.065,0.3208
    REAL    reference only    DEVC TC-14                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-14                                 XYZ: ref=0.91,0.15,0.3 ours=1.745,1.065,0.273
    REAL    reference only    DEVC TC-15                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-15                                 XYZ: ref=0.91,0.15,0.2 ours=1.745,1.065,0.181
    REAL    reference only    DEVC TC-16                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-16                                 XYZ: ref=0.91,0.15,0.1 ours=1.745,1.065,0.086
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBX=0.61 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.75 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.91 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF GYPSUM BOARD                          
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.016,0.016 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.606,0.606 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,1.232,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,0.895,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,2.105,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,0.905,0.895,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 2.095,2.095,0.895,2.105,0.016,1.232 
    REAL    only in ours      HOLE  XB 1.395,1.595,0.89,0.9,0.036,0.316  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,0.601,0.611 
    REAL    only in ours      HOLE  XB 1.445,1.545,0.89,0.9,0.822,1.022  
    REAL    only in ours      HOLE  XB 0.9,0.91,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 1.695,1.795,1.715,1.815,1.227,1.237 
    REAL    only in ours      VENT BURNER XB 1.155,1.255,1.145,1.245,0.016,0.016 
    REAL    only in ours      DEVC T_WIN_FRONT                           
    REAL    only in ours      DEVC T_WIN_LEFT                            
    REAL    only in ours      DEVC T_VENT_RIGHT                          
    REAL    only in ours      DEVC TC-1                                  
    REAL    only in ours      DEVC TC-2                                  
    REAL    only in ours      DEVC TC-3                                  
    REAL    only in ours      DEVC TC-4                                  
    REAL    only in ours      DEVC TC-5                                  
    REAL    only in ours      DEVC TC-6                                  
    REAL    only in ours      DEVC TC-7                                  
    REAL    only in ours      DEVC TC-8                                  
    REAL    only in ours      DEVC TC-9                                  
    REAL    only in ours      CTRL C_WIN_FRONT                           
    REAL    only in ours      CTRL C_WIN_LEFT                            
    REAL    only in ours      CTRL C_VENT_RIGHT                          
    benign  ours only         MESH#1                                     ID=LAB
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=LAB_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=LAB_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=LAB_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=LAB_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=LAB_ZMAX
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Test_04.fds  -  88 real, 16 benign

    REAL    differs           MESH#1                                     IJK: ref=40,40,35 ours=60,60,56
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,0.6,-0.2,0.6,0,0.7 ours=0,3,0,3,0,2.8
    REAL    only in reference MULT MESH                                  
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=6300 ours=6000
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF WALL                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.25,0.35,0.25,0.35,0,0.05    
    REAL    only in reference OBST WALL XB 0,1.2,-0.02,0,0,1.2           
    REAL    only in reference OBST WALL XB 0,1.2,1.2,1.22,0,1.2          
    REAL    only in reference OBST WALL XB -0.02,0,-0.02,1.22,0,1.2      
    REAL    only in reference OBST WALL XB 1.2,1.22,-0.02,1.22,0,1.2     
    REAL    only in reference OBST WALL XB 0,1.2,0,1.2,0.58,0.6          
    REAL    only in reference OBST WALL XB -0.02,1.22,-0.02,1.22,1.2,1.22 
    REAL    only in reference HOLE  XB 0.8,1,0.8,1,0.57,0.63             
    REAL    only in reference HOLE  XB 0.5,0.7,-0.03,0.03,0.02,0.32      
    REAL    only in reference HOLE  XB -0.03,0.03,0.7,0.8,0.8,1          
    REAL    only in reference HOLE  XB 1.17,1.23,0.7,0.8,0.8,1           
    REAL    only in reference HOLE  XB 0.55,0.65,-0.03,0.03,0.8,1        
    REAL    only in reference PROP SHEATHED TC                           
    REAL    only in reference DEVC TC-01                                 
    REAL    only in reference DEVC TC-02                                 
    REAL    only in reference DEVC TC-03                                 
    REAL    only in reference DEVC TC-04                                 
    REAL    only in reference DEVC TC-05                                 
    REAL    only in reference DEVC TC-06                                 
    REAL    only in reference DEVC TC-07                                 
    REAL    only in reference DEVC TC-08                                 
    REAL    only in reference DEVC TC-09                                 
    REAL    reference only    DEVC TC-10                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-10                                 XYZ: ref=0.91,0.15,0.5 ours=1.745,1.065,0.486
    REAL    reference only    DEVC TC-11                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-11                                 XYZ: ref=0.91,0.15,0.45 ours=1.745,1.065,0.4224
    REAL    reference only    DEVC TC-12                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-12                                 XYZ: ref=0.91,0.15,0.4 ours=1.745,1.065,0.372
    REAL    reference only    DEVC TC-13                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-13                                 XYZ: ref=0.91,0.15,0.35 ours=1.745,1.065,0.3208
    REAL    reference only    DEVC TC-14                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-14                                 XYZ: ref=0.91,0.15,0.3 ours=1.745,1.065,0.273
    REAL    reference only    DEVC TC-15                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-15                                 XYZ: ref=0.91,0.15,0.2 ours=1.745,1.065,0.181
    REAL    reference only    DEVC TC-16                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-16                                 XYZ: ref=0.91,0.15,0.1 ours=1.745,1.065,0.086
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBX=0.61 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.75 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.91 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF GYPSUM BOARD                          
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.016,0.016 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.606,0.606 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,1.232,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,0.895,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,2.105,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,0.905,0.895,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 2.095,2.095,0.895,2.105,0.016,1.232 
    REAL    only in ours      HOLE  XB 1.395,1.595,0.89,0.9,0.036,0.316  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,0.601,0.611 
    REAL    only in ours      HOLE  XB 1.445,1.545,0.89,0.9,0.822,1.022  
    REAL    only in ours      HOLE  XB 0.9,0.91,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 2.09,2.1,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 1.645,1.845,1.665,1.865,1.227,1.237 
    REAL    only in ours      VENT BURNER XB 1.155,1.255,1.145,1.245,0.016,0.016 
    REAL    only in ours      DEVC TC-1                                  
    REAL    only in ours      DEVC TC-2                                  
    REAL    only in ours      DEVC TC-3                                  
    REAL    only in ours      DEVC TC-4                                  
    REAL    only in ours      DEVC TC-5                                  
    REAL    only in ours      DEVC TC-6                                  
    REAL    only in ours      DEVC TC-7                                  
    REAL    only in ours      DEVC TC-8                                  
    REAL    only in ours      DEVC TC-9                                  
    benign  ours only         MESH#1                                     ID=LAB
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=LAB_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=LAB_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=LAB_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=LAB_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=LAB_ZMAX
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Test_05.fds  -  94 real, 16 benign

    REAL    differs           MESH#1                                     IJK: ref=40,40,35 ours=60,60,56
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,0.6,-0.2,0.6,0,0.7 ours=0,3,0,3,0,2.8
    REAL    only in reference MULT MESH                                  
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=6300 ours=6000
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF WALL                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference MATL ALUMINUM                              
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF ALUMINUM SLAB                         
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.25,0.35,0.25,0.35,0,0.05    
    REAL    only in reference OBST WALL XB 0,1.2,-0.02,0,0,1.2           
    REAL    only in reference OBST WALL XB 0,1.2,1.2,1.22,0,1.2          
    REAL    only in reference OBST WALL XB -0.02,0,-0.02,1.22,0,1.2      
    REAL    only in reference OBST WALL XB 1.2,1.22,-0.02,1.22,0,1.2     
    REAL    only in reference OBST WALL XB 0,1.2,0,1.2,0.58,0.6          
    REAL    only in reference OBST WALL XB -0.02,1.22,-0.02,1.22,1.2,1.22 
    REAL    only in reference OBST ALUMINUM SLAB XB 0.8,1,0.8,1,0.6,0.62 
    REAL    only in reference DEVC COVER CLOCK                           
    REAL    only in reference HOLE  XB 0.8,1,0.8,1,0.57,0.601            
    REAL    only in reference HOLE  XB 0.5,0.7,-0.03,0.03,0.02,0.32      
    REAL    only in reference HOLE  XB -0.03,0.03,0.7,0.8,0.8,1          
    REAL    only in reference HOLE  XB 1.17,1.23,0.7,0.8,0.8,1           
    REAL    only in reference HOLE  XB 0.55,0.65,-0.03,0.03,0.8,1        
    REAL    only in reference PROP SHEATHED TC                           
    REAL    only in reference DEVC TC-01                                 
    REAL    only in reference DEVC TC-02                                 
    REAL    only in reference DEVC TC-03                                 
    REAL    only in reference DEVC TC-04                                 
    REAL    only in reference DEVC TC-05                                 
    REAL    only in reference DEVC TC-06                                 
    REAL    only in reference DEVC TC-07                                 
    REAL    only in reference DEVC TC-08                                 
    REAL    only in reference DEVC TC-09                                 
    REAL    reference only    DEVC TC-10                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-10                                 XYZ: ref=0.91,0.15,0.5 ours=1.745,1.065,0.486
    REAL    reference only    DEVC TC-11                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-11                                 XYZ: ref=0.91,0.15,0.45 ours=1.745,1.065,0.4224
    REAL    reference only    DEVC TC-12                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-12                                 XYZ: ref=0.91,0.15,0.4 ours=1.745,1.065,0.372
    REAL    reference only    DEVC TC-13                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-13                                 XYZ: ref=0.91,0.15,0.35 ours=1.745,1.065,0.3208
    REAL    reference only    DEVC TC-14                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-14                                 XYZ: ref=0.91,0.15,0.3 ours=1.745,1.065,0.273
    REAL    reference only    DEVC TC-15                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-15                                 XYZ: ref=0.91,0.15,0.2 ours=1.745,1.065,0.181
    REAL    reference only    DEVC TC-16                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-16                                 XYZ: ref=0.91,0.15,0.1 ours=1.745,1.065,0.086
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBX=0.61 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.75 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.91 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF GYPSUM BOARD                          
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.016,0.016 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.606,0.606 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,1.232,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,0.895,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,2.105,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,0.905,0.895,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 2.095,2.095,0.895,2.105,0.016,1.232 
    REAL    only in ours      HOLE  XB 1.395,1.595,0.89,0.9,0.036,0.316  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,0.601,0.611 
    REAL    only in ours      HOLE  XB 1.445,1.545,0.89,0.9,0.822,1.022  
    REAL    only in ours      HOLE  XB 0.9,0.91,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 2.09,2.1,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 1.645,1.845,1.665,1.865,1.227,1.237 
    REAL    only in ours      VENT BURNER XB 1.155,1.255,1.145,1.245,0.016,0.016 
    REAL    only in ours      DEVC T_VENT_RIGHT                          
    REAL    only in ours      DEVC TC-1                                  
    REAL    only in ours      DEVC TC-2                                  
    REAL    only in ours      DEVC TC-3                                  
    REAL    only in ours      DEVC TC-4                                  
    REAL    only in ours      DEVC TC-5                                  
    REAL    only in ours      DEVC TC-6                                  
    REAL    only in ours      DEVC TC-7                                  
    REAL    only in ours      DEVC TC-8                                  
    REAL    only in ours      DEVC TC-9                                  
    REAL    only in ours      CTRL C_VENT_RIGHT                          
    benign  ours only         MESH#1                                     ID=LAB
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=LAB_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=LAB_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=LAB_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=LAB_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=LAB_ZMAX
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Test_06.fds  -  98 real, 16 benign

    REAL    differs           MESH#1                                     IJK: ref=40,40,35 ours=60,60,56
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,0.6,-0.2,0.6,0,0.7 ours=0,3,0,3,0,2.8
    REAL    only in reference MULT MESH                                  
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=6300 ours=6000
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF WALL                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference MATL ALUMINUM                              
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF ALUMINUM SLAB                         
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.25,0.35,0.25,0.35,0,0.05    
    REAL    only in reference OBST WALL XB 0,1.2,-0.02,0,0,1.2           
    REAL    only in reference OBST WALL XB 0,1.2,1.2,1.22,0,1.2          
    REAL    only in reference OBST WALL XB -0.02,0,-0.02,1.22,0,1.2      
    REAL    only in reference OBST WALL XB 1.2,1.22,-0.02,1.22,0,1.2     
    REAL    only in reference OBST WALL XB 0,1.2,0,1.2,0.58,0.6          
    REAL    only in reference OBST WALL XB -0.02,1.22,-0.02,1.22,1.2,1.22 
    REAL    only in reference OBST ALUMINUM SLAB XB 0.8,1,0.8,1,0.6,0.62 
    REAL    only in reference DEVC COVER CLOCK                           
    REAL    only in reference HOLE  XB 0.8,1,0.8,1,0.57,0.601            
    REAL    only in reference HOLE  XB 0.5,0.7,-0.03,0.03,0.02,0.32      
    REAL    only in reference HOLE  XB -0.03,0.03,0.7,0.8,0.8,1          
    REAL    only in reference HOLE  XB 0.55,0.65,-0.03,0.03,0.8,1        
    REAL    only in reference DEVC WINDOW CLOCK 1                        
    REAL    only in reference DEVC WINDOW CLOCK 2                        
    REAL    only in reference PROP SHEATHED TC                           
    REAL    only in reference DEVC TC-01                                 
    REAL    only in reference DEVC TC-02                                 
    REAL    only in reference DEVC TC-03                                 
    REAL    only in reference DEVC TC-04                                 
    REAL    only in reference DEVC TC-05                                 
    REAL    only in reference DEVC TC-06                                 
    REAL    only in reference DEVC TC-07                                 
    REAL    only in reference DEVC TC-08                                 
    REAL    only in reference DEVC TC-09                                 
    REAL    reference only    DEVC TC-10                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-10                                 XYZ: ref=0.91,0.15,0.5 ours=1.745,1.065,0.486
    REAL    reference only    DEVC TC-11                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-11                                 XYZ: ref=0.91,0.15,0.45 ours=1.745,1.065,0.4224
    REAL    reference only    DEVC TC-12                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-12                                 XYZ: ref=0.91,0.15,0.4 ours=1.745,1.065,0.372
    REAL    reference only    DEVC TC-13                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-13                                 XYZ: ref=0.91,0.15,0.35 ours=1.745,1.065,0.3208
    REAL    reference only    DEVC TC-14                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-14                                 XYZ: ref=0.91,0.15,0.3 ours=1.745,1.065,0.273
    REAL    reference only    DEVC TC-15                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-15                                 XYZ: ref=0.91,0.15,0.2 ours=1.745,1.065,0.181
    REAL    reference only    DEVC TC-16                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-16                                 XYZ: ref=0.91,0.15,0.1 ours=1.745,1.065,0.086
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBX=0.61 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.75 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.91 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF GYPSUM BOARD                          
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.016,0.016 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.606,0.606 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,1.232,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,0.895,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,2.105,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,0.905,0.895,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 2.095,2.095,0.895,2.105,0.016,1.232 
    REAL    only in ours      HOLE  XB 1.395,1.595,0.89,0.9,0.036,0.316  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,0.601,0.611 
    REAL    only in ours      HOLE  XB 1.445,1.545,0.89,0.9,0.822,1.022  
    REAL    only in ours      HOLE  XB 0.9,0.91,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 1.645,1.845,1.665,1.865,1.227,1.237 
    REAL    only in ours      VENT BURNER XB 1.155,1.255,1.145,1.245,0.016,0.016 
    REAL    only in ours      DEVC T_WIN_FRONT                           
    REAL    only in ours      DEVC T_WIN_LEFT                            
    REAL    only in ours      DEVC T_VENT_RIGHT                          
    REAL    only in ours      DEVC TC-1                                  
    REAL    only in ours      DEVC TC-2                                  
    REAL    only in ours      DEVC TC-3                                  
    REAL    only in ours      DEVC TC-4                                  
    REAL    only in ours      DEVC TC-5                                  
    REAL    only in ours      DEVC TC-6                                  
    REAL    only in ours      DEVC TC-7                                  
    REAL    only in ours      DEVC TC-8                                  
    REAL    only in ours      DEVC TC-9                                  
    REAL    only in ours      CTRL C_WIN_FRONT                           
    REAL    only in ours      CTRL C_WIN_LEFT                            
    REAL    only in ours      CTRL C_VENT_RIGHT                          
    benign  ours only         MESH#1                                     ID=LAB
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=LAB_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=LAB_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=LAB_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=LAB_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=LAB_ZMAX
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Test_07.fds  -  90 real, 16 benign

    REAL    differs           MESH#1                                     IJK: ref=40,40,35 ours=60,60,56
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,0.6,-0.2,0.6,0,0.7 ours=0,3,0,3,0,2.8
    REAL    only in reference MULT MESH                                  
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=6300 ours=6000
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF WALL                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.25,0.35,0.25,0.35,0,0.05    
    REAL    only in reference OBST WALL XB 0,1.2,-0.02,0,0,1.2           
    REAL    only in reference OBST WALL XB 0,1.2,1.2,1.22,0,1.2          
    REAL    only in reference OBST WALL XB -0.02,0,-0.02,1.22,0,1.2      
    REAL    only in reference OBST WALL XB 1.2,1.22,-0.02,1.22,0,1.2     
    REAL    only in reference OBST WALL XB 0,1.2,0,1.2,0.58,0.6          
    REAL    only in reference OBST WALL XB -0.02,1.22,-0.02,1.22,1.2,1.22 
    REAL    only in reference HOLE  XB 0.8,1,0.8,1,0.57,0.63             
    REAL    only in reference HOLE  XB 0.25,0.35,0.85,0.95,0.57,0.63     
    REAL    only in reference HOLE  XB 0.5,0.7,-0.03,0.03,0.02,0.32      
    REAL    only in reference HOLE  XB -0.03,0.03,0.7,0.8,0.8,1          
    REAL    only in reference HOLE  XB 1.17,1.23,0.7,0.8,0.8,1           
    REAL    only in reference HOLE  XB 0.55,0.65,-0.03,0.03,0.8,1        
    REAL    only in reference PROP SHEATHED TC                           
    REAL    only in reference DEVC TC-01                                 
    REAL    only in reference DEVC TC-02                                 
    REAL    only in reference DEVC TC-03                                 
    REAL    only in reference DEVC TC-04                                 
    REAL    only in reference DEVC TC-05                                 
    REAL    only in reference DEVC TC-06                                 
    REAL    only in reference DEVC TC-07                                 
    REAL    only in reference DEVC TC-08                                 
    REAL    only in reference DEVC TC-09                                 
    REAL    reference only    DEVC TC-10                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-10                                 XYZ: ref=0.91,0.15,0.5 ours=1.745,1.065,0.486
    REAL    reference only    DEVC TC-11                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-11                                 XYZ: ref=0.91,0.15,0.45 ours=1.745,1.065,0.4224
    REAL    reference only    DEVC TC-12                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-12                                 XYZ: ref=0.91,0.15,0.4 ours=1.745,1.065,0.372
    REAL    reference only    DEVC TC-13                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-13                                 XYZ: ref=0.91,0.15,0.35 ours=1.745,1.065,0.3208
    REAL    reference only    DEVC TC-14                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-14                                 XYZ: ref=0.91,0.15,0.3 ours=1.745,1.065,0.273
    REAL    reference only    DEVC TC-15                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-15                                 XYZ: ref=0.91,0.15,0.2 ours=1.745,1.065,0.181
    REAL    reference only    DEVC TC-16                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-16                                 XYZ: ref=0.91,0.15,0.1 ours=1.745,1.065,0.086
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBX=0.61 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.75 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.91 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF GYPSUM BOARD                          
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.016,0.016 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.606,0.606 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,1.232,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,0.895,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,2.105,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,0.905,0.895,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 2.095,2.095,0.895,2.105,0.016,1.232 
    REAL    only in ours      HOLE  XB 1.395,1.595,0.89,0.9,0.036,0.316  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,0.601,0.611 
    REAL    only in ours      HOLE  XB 1.445,1.545,0.89,0.9,0.822,1.022  
    REAL    only in ours      HOLE  XB 0.9,0.91,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 2.09,2.1,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.715,1.815,1.227,1.237 
    REAL    only in ours      HOLE  XB 1.645,1.845,1.665,1.865,1.227,1.237 
    REAL    only in ours      VENT BURNER XB 1.155,1.255,1.145,1.245,0.016,0.016 
    REAL    only in ours      DEVC TC-1                                  
    REAL    only in ours      DEVC TC-2                                  
    REAL    only in ours      DEVC TC-3                                  
    REAL    only in ours      DEVC TC-4                                  
    REAL    only in ours      DEVC TC-5                                  
    REAL    only in ours      DEVC TC-6                                  
    REAL    only in ours      DEVC TC-7                                  
    REAL    only in ours      DEVC TC-8                                  
    REAL    only in ours      DEVC TC-9                                  
    benign  ours only         MESH#1                                     ID=LAB
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=LAB_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=LAB_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=LAB_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=LAB_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=LAB_ZMAX
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Test_08.fds  -  96 real, 16 benign

    REAL    differs           MESH#1                                     IJK: ref=40,40,35 ours=60,60,56
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,0.6,-0.2,0.6,0,0.7 ours=0,3,0,3,0,2.8
    REAL    only in reference MULT MESH                                  
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=6300 ours=6000
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF WALL                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.25,0.35,0.25,0.35,0,0.05    
    REAL    only in reference OBST WALL XB 0,1.2,-0.02,0,0,1.2           
    REAL    only in reference OBST WALL XB 0,1.2,1.2,1.22,0,1.2          
    REAL    only in reference OBST WALL XB -0.02,0,-0.02,1.22,0,1.2      
    REAL    only in reference OBST WALL XB 1.2,1.22,-0.02,1.22,0,1.2     
    REAL    only in reference OBST WALL XB 0,1.2,0,1.2,0.58,0.6          
    REAL    only in reference OBST WALL XB -0.02,1.22,-0.02,1.22,1.2,1.22 
    REAL    only in reference DEVC COVER CLOCK                           
    REAL    only in reference DEVC COVER CLOCK 1                         
    REAL    only in reference HOLE  XB 0.8,1,0.8,1,0.57,0.63             
    REAL    only in reference HOLE  XB 0.25,0.35,0.85,0.95,0.57,0.63     
    REAL    only in reference HOLE  XB 0.5,0.7,-0.03,0.03,0.02,0.32      
    REAL    only in reference HOLE  XB -0.03,0.03,0.7,0.8,0.8,1          
    REAL    only in reference HOLE  XB 1.17,1.23,0.7,0.8,0.8,1           
    REAL    only in reference HOLE  XB 0.55,0.65,-0.03,0.03,0.8,1        
    REAL    only in reference PROP SHEATHED TC                           
    REAL    only in reference DEVC TC-01                                 
    REAL    only in reference DEVC TC-02                                 
    REAL    only in reference DEVC TC-03                                 
    REAL    only in reference DEVC TC-04                                 
    REAL    only in reference DEVC TC-05                                 
    REAL    only in reference DEVC TC-06                                 
    REAL    only in reference DEVC TC-07                                 
    REAL    only in reference DEVC TC-08                                 
    REAL    only in reference DEVC TC-09                                 
    REAL    reference only    DEVC TC-10                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-10                                 XYZ: ref=0.91,0.15,0.5 ours=1.745,1.065,0.486
    REAL    reference only    DEVC TC-11                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-11                                 XYZ: ref=0.91,0.15,0.45 ours=1.745,1.065,0.4224
    REAL    reference only    DEVC TC-12                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-12                                 XYZ: ref=0.91,0.15,0.4 ours=1.745,1.065,0.372
    REAL    reference only    DEVC TC-13                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-13                                 XYZ: ref=0.91,0.15,0.35 ours=1.745,1.065,0.3208
    REAL    reference only    DEVC TC-14                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-14                                 XYZ: ref=0.91,0.15,0.3 ours=1.745,1.065,0.273
    REAL    reference only    DEVC TC-15                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-15                                 XYZ: ref=0.91,0.15,0.2 ours=1.745,1.065,0.181
    REAL    reference only    DEVC TC-16                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-16                                 XYZ: ref=0.91,0.15,0.1 ours=1.745,1.065,0.086
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBX=0.61 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.75 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.91 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF GYPSUM BOARD                          
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.016,0.016 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.606,0.606 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,1.232,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,0.895,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,2.105,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,0.905,0.895,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 2.095,2.095,0.895,2.105,0.016,1.232 
    REAL    only in ours      HOLE  XB 1.395,1.595,0.89,0.9,0.036,0.316  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,0.601,0.611 
    REAL    only in ours      HOLE  XB 1.445,1.545,0.89,0.9,0.822,1.022  
    REAL    only in ours      HOLE  XB 0.9,0.91,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 2.09,2.1,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.715,1.815,1.227,1.237 
    REAL    only in ours      HOLE  XB 1.645,1.845,1.665,1.865,1.227,1.237 
    REAL    only in ours      VENT BURNER XB 1.155,1.255,1.145,1.245,0.016,0.016 
    REAL    only in ours      DEVC T_VENT_LEFT                           
    REAL    only in ours      DEVC T_VENT_RIGHT                          
    REAL    only in ours      DEVC TC-1                                  
    REAL    only in ours      DEVC TC-2                                  
    REAL    only in ours      DEVC TC-3                                  
    REAL    only in ours      DEVC TC-4                                  
    REAL    only in ours      DEVC TC-5                                  
    REAL    only in ours      DEVC TC-6                                  
    REAL    only in ours      DEVC TC-7                                  
    REAL    only in ours      DEVC TC-8                                  
    REAL    only in ours      DEVC TC-9                                  
    REAL    only in ours      CTRL C_VENT_LEFT                           
    REAL    only in ours      CTRL C_VENT_RIGHT                          
    benign  ours only         MESH#1                                     ID=LAB
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=LAB_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=LAB_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=LAB_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=LAB_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=LAB_ZMAX
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Test_09.fds  -  100 real, 16 benign

    REAL    differs           MESH#1                                     IJK: ref=40,40,35 ours=60,60,56
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,0.6,-0.2,0.6,0,0.7 ours=0,3,0,3,0,2.8
    REAL    only in reference MULT MESH                                  
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=6300 ours=6000
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF WALL                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.25,0.35,0.25,0.35,0,0.05    
    REAL    only in reference OBST WALL XB 0,1.2,-0.02,0,0,1.2           
    REAL    only in reference OBST WALL XB 0,1.2,1.2,1.22,0,1.2          
    REAL    only in reference OBST WALL XB -0.02,0,-0.02,1.22,0,1.2      
    REAL    only in reference OBST WALL XB 1.2,1.22,-0.02,1.22,0,1.2     
    REAL    only in reference OBST WALL XB 0,1.2,0,1.2,0.58,0.6          
    REAL    only in reference OBST WALL XB -0.02,1.22,-0.02,1.22,1.2,1.22 
    REAL    only in reference DEVC COVER CLOCK                           
    REAL    only in reference DEVC COVER CLOCK 1                         
    REAL    only in reference HOLE  XB 0.8,1,0.8,1,0.57,0.63             
    REAL    only in reference HOLE  XB 0.25,0.35,0.85,0.95,0.57,0.63     
    REAL    only in reference HOLE  XB 0.5,0.7,-0.03,0.03,0.02,0.32      
    REAL    only in reference HOLE  XB -0.03,0.03,0.7,0.8,0.8,1          
    REAL    only in reference HOLE  XB 0.55,0.65,-0.03,0.03,0.8,1        
    REAL    only in reference DEVC WINDOW CLOCK 1                        
    REAL    only in reference DEVC WINDOW CLOCK 2                        
    REAL    only in reference PROP SHEATHED TC                           
    REAL    only in reference DEVC TC-01                                 
    REAL    only in reference DEVC TC-02                                 
    REAL    only in reference DEVC TC-03                                 
    REAL    only in reference DEVC TC-04                                 
    REAL    only in reference DEVC TC-05                                 
    REAL    only in reference DEVC TC-06                                 
    REAL    only in reference DEVC TC-07                                 
    REAL    only in reference DEVC TC-08                                 
    REAL    only in reference DEVC TC-09                                 
    REAL    reference only    DEVC TC-10                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-10                                 XYZ: ref=0.91,0.15,0.5 ours=1.745,1.065,0.486
    REAL    reference only    DEVC TC-11                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-11                                 XYZ: ref=0.91,0.15,0.45 ours=1.745,1.065,0.4224
    REAL    reference only    DEVC TC-12                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-12                                 XYZ: ref=0.91,0.15,0.4 ours=1.745,1.065,0.372
    REAL    reference only    DEVC TC-13                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-13                                 XYZ: ref=0.91,0.15,0.35 ours=1.745,1.065,0.3208
    REAL    reference only    DEVC TC-14                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-14                                 XYZ: ref=0.91,0.15,0.3 ours=1.745,1.065,0.273
    REAL    reference only    DEVC TC-15                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-15                                 XYZ: ref=0.91,0.15,0.2 ours=1.745,1.065,0.181
    REAL    reference only    DEVC TC-16                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-16                                 XYZ: ref=0.91,0.15,0.1 ours=1.745,1.065,0.086
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBX=0.61 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.75 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.91 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF GYPSUM BOARD                          
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.016,0.016 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.606,0.606 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,1.232,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,0.895,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,2.105,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,0.905,0.895,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 2.095,2.095,0.895,2.105,0.016,1.232 
    REAL    only in ours      HOLE  XB 1.395,1.595,0.89,0.9,0.036,0.316  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,0.601,0.611 
    REAL    only in ours      HOLE  XB 1.445,1.545,0.89,0.9,0.822,1.022  
    REAL    only in ours      HOLE  XB 0.9,0.91,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.715,1.815,1.227,1.237 
    REAL    only in ours      HOLE  XB 1.645,1.845,1.665,1.865,1.227,1.237 
    REAL    only in ours      VENT BURNER XB 1.155,1.255,1.145,1.245,0.016,0.016 
    REAL    only in ours      DEVC T_WIN_FRONT                           
    REAL    only in ours      DEVC T_WIN_LEFT                            
    REAL    only in ours      DEVC T_VENT_LEFT                           
    REAL    only in ours      DEVC T_VENT_RIGHT                          
    REAL    only in ours      DEVC TC-1                                  
    REAL    only in ours      DEVC TC-2                                  
    REAL    only in ours      DEVC TC-3                                  
    REAL    only in ours      DEVC TC-4                                  
    REAL    only in ours      DEVC TC-5                                  
    REAL    only in ours      DEVC TC-6                                  
    REAL    only in ours      DEVC TC-7                                  
    REAL    only in ours      DEVC TC-8                                  
    REAL    only in ours      DEVC TC-9                                  
    REAL    only in ours      CTRL C_WIN_FRONT                           
    REAL    only in ours      CTRL C_WIN_LEFT                            
    REAL    only in ours      CTRL C_VENT_LEFT                           
    REAL    only in ours      CTRL C_VENT_RIGHT                          
    benign  ours only         MESH#1                                     ID=LAB
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=LAB_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=LAB_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=LAB_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=LAB_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=LAB_ZMAX
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Test_10.fds  -  no reference file in the NIST folder, not compared

## Test_11.fds  -  no reference file in the NIST folder, not compared

## Test_12.fds  -  no reference file in the NIST folder, not compared

## Test_13.fds  -  92 real, 16 benign

    REAL    differs           MESH#1                                     IJK: ref=40,40,35 ours=60,60,56
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,0.6,-0.2,0.6,0,0.7 ours=0,3,0,3,0,2.8
    REAL    only in reference MULT MESH                                  
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=6300 ours=6000
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF WALL                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.25,0.35,0.25,0.35,0,0.05    
    REAL    only in reference OBST WALL XB 0,1.2,-0.02,0,0,1.2           
    REAL    only in reference OBST WALL XB 0,1.2,1.2,1.22,0,1.2          
    REAL    only in reference OBST WALL XB -0.02,0,-0.02,1.22,0,1.2      
    REAL    only in reference OBST WALL XB 1.2,1.22,-0.02,1.22,0,1.2     
    REAL    only in reference OBST WALL XB 0,1.2,0,1.2,0.58,0.6          
    REAL    only in reference OBST WALL XB -0.02,1.22,-0.02,1.22,1.2,1.22 
    REAL    only in reference HOLE  XB 0.8,1,0.8,1,0.57,0.63             
    REAL    only in reference HOLE  XB 0.25,0.35,0.85,0.95,0.57,0.63     
    REAL    only in reference HOLE  XB 0.25,0.35,0.25,0.35,1.17,1.23     
    REAL    only in reference HOLE  XB 0.5,0.7,-0.03,0.03,0.02,0.32      
    REAL    only in reference HOLE  XB -0.03,0.03,0.7,0.8,0.8,1          
    REAL    only in reference HOLE  XB 1.17,1.23,0.7,0.8,0.8,1           
    REAL    only in reference HOLE  XB 0.55,0.65,-0.03,0.03,0.8,1        
    REAL    only in reference PROP SHEATHED TC                           
    REAL    only in reference DEVC TC-01                                 
    REAL    only in reference DEVC TC-02                                 
    REAL    only in reference DEVC TC-03                                 
    REAL    only in reference DEVC TC-04                                 
    REAL    only in reference DEVC TC-05                                 
    REAL    only in reference DEVC TC-06                                 
    REAL    only in reference DEVC TC-07                                 
    REAL    only in reference DEVC TC-08                                 
    REAL    only in reference DEVC TC-09                                 
    REAL    reference only    DEVC TC-10                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-10                                 XYZ: ref=0.91,0.15,0.5 ours=1.745,1.065,0.486
    REAL    reference only    DEVC TC-11                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-11                                 XYZ: ref=0.91,0.15,0.45 ours=1.745,1.065,0.4224
    REAL    reference only    DEVC TC-12                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-12                                 XYZ: ref=0.91,0.15,0.4 ours=1.745,1.065,0.372
    REAL    reference only    DEVC TC-13                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-13                                 XYZ: ref=0.91,0.15,0.35 ours=1.745,1.065,0.3208
    REAL    reference only    DEVC TC-14                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-14                                 XYZ: ref=0.91,0.15,0.3 ours=1.745,1.065,0.273
    REAL    reference only    DEVC TC-15                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-15                                 XYZ: ref=0.91,0.15,0.2 ours=1.745,1.065,0.181
    REAL    reference only    DEVC TC-16                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-16                                 XYZ: ref=0.91,0.15,0.1 ours=1.745,1.065,0.086
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBX=0.61 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.75 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.91 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF GYPSUM BOARD                          
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.016,0.016 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.606,0.606 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,1.232,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,0.895,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,2.105,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,0.905,0.895,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 2.095,2.095,0.895,2.105,0.016,1.232 
    REAL    only in ours      HOLE  XB 1.395,1.595,0.89,0.9,0.036,0.316  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,0.601,0.611 
    REAL    only in ours      HOLE  XB 1.445,1.545,0.89,0.9,0.822,1.022  
    REAL    only in ours      HOLE  XB 0.9,0.91,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 2.09,2.1,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.715,1.815,1.227,1.237 
    REAL    only in ours      HOLE  XB 1.645,1.845,1.665,1.865,1.227,1.237 
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,1.227,1.237 
    REAL    only in ours      VENT BURNER XB 1.155,1.255,1.145,1.245,0.016,0.016 
    REAL    only in ours      DEVC TC-1                                  
    REAL    only in ours      DEVC TC-2                                  
    REAL    only in ours      DEVC TC-3                                  
    REAL    only in ours      DEVC TC-4                                  
    REAL    only in ours      DEVC TC-5                                  
    REAL    only in ours      DEVC TC-6                                  
    REAL    only in ours      DEVC TC-7                                  
    REAL    only in ours      DEVC TC-8                                  
    REAL    only in ours      DEVC TC-9                                  
    benign  ours only         MESH#1                                     ID=LAB
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=LAB_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=LAB_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=LAB_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=LAB_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=LAB_ZMAX
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Test_14.fds  -  101 real, 16 benign

    REAL    differs           MESH#1                                     IJK: ref=40,40,35 ours=60,60,56
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,0.6,-0.2,0.6,0,0.7 ours=0,3,0,3,0,2.8
    REAL    only in reference MULT MESH                                  
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=6300 ours=6000
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF WALL                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.25,0.35,0.25,0.35,0,0.05    
    REAL    only in reference OBST WALL XB 0,1.2,-0.02,0,0,1.2           
    REAL    only in reference OBST WALL XB 0,1.2,1.2,1.22,0,1.2          
    REAL    only in reference OBST WALL XB -0.02,0,-0.02,1.22,0,1.2      
    REAL    only in reference OBST WALL XB 1.2,1.22,-0.02,1.22,0,1.2     
    REAL    only in reference OBST WALL XB 0,1.2,0,1.2,0.58,0.6          
    REAL    only in reference OBST WALL XB -0.02,1.22,-0.02,1.22,1.2,1.22 
    REAL    only in reference DEVC COVER CLOCK                           
    REAL    only in reference DEVC COVER CLOCK 1                         
    REAL    only in reference DEVC COVER CLOCK 2                         
    REAL    only in reference HOLE  XB 0.8,1,0.8,1,0.57,0.63             
    REAL    only in reference HOLE  XB 0.25,0.35,0.85,0.95,0.57,0.63     
    REAL    only in reference HOLE  XB 0.25,0.35,0.25,0.35,1.17,1.23     
    REAL    only in reference HOLE  XB 0.5,0.7,-0.03,0.03,0.02,0.32      
    REAL    only in reference HOLE  XB -0.03,0.03,0.7,0.8,0.8,1          
    REAL    only in reference HOLE  XB 1.17,1.23,0.7,0.8,0.8,1           
    REAL    only in reference HOLE  XB 0.55,0.65,-0.03,0.03,0.8,1        
    REAL    only in reference PROP SHEATHED TC                           
    REAL    only in reference DEVC TC-01                                 
    REAL    only in reference DEVC TC-02                                 
    REAL    only in reference DEVC TC-03                                 
    REAL    only in reference DEVC TC-04                                 
    REAL    only in reference DEVC TC-05                                 
    REAL    only in reference DEVC TC-06                                 
    REAL    only in reference DEVC TC-07                                 
    REAL    only in reference DEVC TC-08                                 
    REAL    only in reference DEVC TC-09                                 
    REAL    reference only    DEVC TC-10                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-10                                 XYZ: ref=0.91,0.15,0.5 ours=1.745,1.065,0.486
    REAL    reference only    DEVC TC-11                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-11                                 XYZ: ref=0.91,0.15,0.45 ours=1.745,1.065,0.4224
    REAL    reference only    DEVC TC-12                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-12                                 XYZ: ref=0.91,0.15,0.4 ours=1.745,1.065,0.372
    REAL    reference only    DEVC TC-13                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-13                                 XYZ: ref=0.91,0.15,0.35 ours=1.745,1.065,0.3208
    REAL    reference only    DEVC TC-14                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-14                                 XYZ: ref=0.91,0.15,0.3 ours=1.745,1.065,0.273
    REAL    reference only    DEVC TC-15                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-15                                 XYZ: ref=0.91,0.15,0.2 ours=1.745,1.065,0.181
    REAL    reference only    DEVC TC-16                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-16                                 XYZ: ref=0.91,0.15,0.1 ours=1.745,1.065,0.086
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBX=0.61 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.75 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.91 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF GYPSUM BOARD                          
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.016,0.016 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.606,0.606 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,1.232,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,0.895,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,2.105,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,0.905,0.895,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 2.095,2.095,0.895,2.105,0.016,1.232 
    REAL    only in ours      HOLE  XB 1.395,1.595,0.89,0.9,0.036,0.316  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,0.601,0.611 
    REAL    only in ours      HOLE  XB 1.445,1.545,0.89,0.9,0.822,1.022  
    REAL    only in ours      HOLE  XB 0.9,0.91,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 2.09,2.1,1.635,1.735,0.822,1.022  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.715,1.815,1.227,1.237 
    REAL    only in ours      HOLE  XB 1.645,1.845,1.665,1.865,1.227,1.237 
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,1.227,1.237 
    REAL    only in ours      VENT BURNER XB 1.155,1.255,1.145,1.245,0.016,0.016 
    REAL    only in ours      DEVC T_VENT_LEFT                           
    REAL    only in ours      DEVC T_VENT_RIGHT                          
    REAL    only in ours      DEVC T_VENT_ROOF                           
    REAL    only in ours      DEVC TC-1                                  
    REAL    only in ours      DEVC TC-2                                  
    REAL    only in ours      DEVC TC-3                                  
    REAL    only in ours      DEVC TC-4                                  
    REAL    only in ours      DEVC TC-5                                  
    REAL    only in ours      DEVC TC-6                                  
    REAL    only in ours      DEVC TC-7                                  
    REAL    only in ours      DEVC TC-8                                  
    REAL    only in ours      DEVC TC-9                                  
    REAL    only in ours      CTRL C_VENT_LEFT                           
    REAL    only in ours      CTRL C_VENT_RIGHT                          
    REAL    only in ours      CTRL C_VENT_ROOF                           
    benign  ours only         MESH#1                                     ID=LAB
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=LAB_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=LAB_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=LAB_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=LAB_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=LAB_ZMAX
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Test_15.fds  -  95 real, 16 benign

    REAL    differs           MESH#1                                     IJK: ref=40,40,35 ours=60,60,56
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,0.6,-0.2,0.6,0,0.7 ours=0,3,0,3,0,2.8
    REAL    only in reference MULT MESH                                  
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=6300 ours=6000
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF WALL                                  
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    ours only         REAC#1 PROPANE                             C=3
    REAL    ours only         REAC#1 PROPANE                             H=8
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.25,0.35,0.25,0.35,0,0.05    
    REAL    only in reference OBST WALL XB 0,1.2,-0.02,0,0,1.2           
    REAL    only in reference OBST WALL XB 0,1.2,1.2,1.22,0,1.2          
    REAL    only in reference OBST WALL XB -0.02,0,-0.02,1.22,0,1.2      
    REAL    only in reference OBST WALL XB 1.2,1.22,-0.02,1.22,0,1.2     
    REAL    only in reference OBST WALL XB 0,1.2,0,1.2,0.58,0.6          
    REAL    only in reference OBST WALL XB -0.02,1.22,-0.02,1.22,1.2,1.22 
    REAL    only in reference DEVC COVER CLOCK                           
    REAL    only in reference DEVC COVER CLOCK 1                         
    REAL    only in reference DEVC COVER CLOCK 2                         
    REAL    only in reference HOLE  XB 0.8,1,0.8,1,0.57,0.63             
    REAL    only in reference HOLE  XB 0.25,0.35,0.85,0.95,0.57,0.63     
    REAL    only in reference HOLE  XB 0.25,0.35,0.25,0.35,1.17,1.23     
    REAL    only in reference HOLE  XB 0.5,0.7,-0.03,0.03,0.02,0.32      
    REAL    only in reference PROP SHEATHED TC                           
    REAL    only in reference DEVC TC-01                                 
    REAL    only in reference DEVC TC-02                                 
    REAL    only in reference DEVC TC-03                                 
    REAL    only in reference DEVC TC-04                                 
    REAL    only in reference DEVC TC-05                                 
    REAL    only in reference DEVC TC-06                                 
    REAL    only in reference DEVC TC-07                                 
    REAL    only in reference DEVC TC-08                                 
    REAL    only in reference DEVC TC-09                                 
    REAL    reference only    DEVC TC-10                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-10                                 XYZ: ref=0.91,0.15,0.5 ours=1.745,1.065,0.486
    REAL    reference only    DEVC TC-11                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-11                                 XYZ: ref=0.91,0.15,0.45 ours=1.745,1.065,0.4224
    REAL    reference only    DEVC TC-12                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-12                                 XYZ: ref=0.91,0.15,0.4 ours=1.745,1.065,0.372
    REAL    reference only    DEVC TC-13                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-13                                 XYZ: ref=0.91,0.15,0.35 ours=1.745,1.065,0.3208
    REAL    reference only    DEVC TC-14                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-14                                 XYZ: ref=0.91,0.15,0.3 ours=1.745,1.065,0.273
    REAL    reference only    DEVC TC-15                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-15                                 XYZ: ref=0.91,0.15,0.2 ours=1.745,1.065,0.181
    REAL    reference only    DEVC TC-16                                 PROP_ID=SHEATHED TC
    REAL    differs           DEVC TC-16                                 XYZ: ref=0.91,0.15,0.1 ours=1.745,1.065,0.086
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBX=0.61 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.75 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=0.91 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF GYPSUM BOARD                          
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.016,0.016 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,0.606,0.606 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,2.105,1.232,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,0.895,0.895,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,2.095,2.105,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 0.905,0.905,0.895,2.105,0.016,1.232 
    REAL    only in ours      OBST GYPSUM BOARD XB 2.095,2.095,0.895,2.105,0.016,1.232 
    REAL    only in ours      HOLE  XB 1.395,1.595,0.89,0.9,0.036,0.316  
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,0.601,0.611 
    REAL    only in ours      HOLE  XB 1.155,1.255,1.715,1.815,1.227,1.237 
    REAL    only in ours      HOLE  XB 1.645,1.845,1.665,1.865,1.227,1.237 
    REAL    only in ours      HOLE  XB 1.155,1.255,1.145,1.245,1.227,1.237 
    REAL    only in ours      VENT BURNER XB 1.155,1.255,1.145,1.245,0.016,0.016 
    REAL    only in ours      DEVC T_VENT_LEFT                           
    REAL    only in ours      DEVC T_VENT_RIGHT                          
    REAL    only in ours      DEVC T_VENT_ROOF                           
    REAL    only in ours      DEVC TC-1                                  
    REAL    only in ours      DEVC TC-2                                  
    REAL    only in ours      DEVC TC-3                                  
    REAL    only in ours      DEVC TC-4                                  
    REAL    only in ours      DEVC TC-5                                  
    REAL    only in ours      DEVC TC-6                                  
    REAL    only in ours      DEVC TC-7                                  
    REAL    only in ours      DEVC TC-8                                  
    REAL    only in ours      DEVC TC-9                                  
    REAL    only in ours      CTRL C_VENT_LEFT                           
    REAL    only in ours      CTRL C_VENT_RIGHT                          
    REAL    only in ours      CTRL C_VENT_ROOF                           
    benign  ours only         MESH#1                                     ID=LAB
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMIN                          ID=LAB_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=LAB_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=LAB_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=LAB_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=LAB_ZMAX
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       
