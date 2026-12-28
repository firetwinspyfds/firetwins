# LEMTA_UGent_Pool_Fires: FireTwins-generated vs firemodels/fds Validation input files

## H10_1cm.fds  -  79 real, 9 benign

    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=94,94,64
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.16,0,-0.16,0,0,0.16 ours=-0.4725,0.4725,-0.4725,0.4725,0,0.63
    REAL    only in reference MULT MESH                                  
    REAL    differs           TIME                                       T_END: ref=1600 ours=300
    REAL    ours only         REAC#1 N-HEPTANE                           C=7
    REAL    ours only         REAC#1 N-HEPTANE                           H=16
    REAL    ours only         REAC#1 N-HEPTANE                           HEAT_OF_COMBUSTION=43610
    REAL    ours only         REAC#1 N-HEPTANE                           O=0
    REAL    only in reference MATL HEPTANE LIQUID                        
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    only in reference MATL FERMACELL                             
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF HEPTANE POOL                          
    REAL    only in reference OBST HEPTANE POOL XB -0.05,0.05,-0.05,0.05,0,0.04 
    REAL    only in reference OBST STEEL SHEET XB -0.05,-0.05,-0.05,0.05,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB 0.05,0.05,-0.05,0.05,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.05,0.05,0.05,0.05,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.05,0.05,-0.05,-0.05,0,0.05 
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE            
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF PBY=0 QUANTITY=U-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=V-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=W-VELOCITY VECTOR=True 
    REAL    only in reference DEVC LIQUID HEIGHT                         
    REAL    only in reference DEVC SURFACE TEMPERATURE                   
    REAL    only in reference DEVC T05                                   
    REAL    only in reference DEVC T10                                   
    REAL    only in reference DEVC T15                                   
    REAL    only in reference DEVC T20                                   
    REAL    only in reference DEVC T25                                   
    REAL    only in reference DEVC T30                                   
    REAL    only in reference DEVC T35                                   
    REAL    only in reference DEVC T40                                   
    REAL    only in reference DEVC T45                                   
    REAL    only in reference DEVC RHF                                   
    REAL    only in reference DEVC CHF                                   
    REAL    only in reference DEVC THF                                   
    REAL    only in reference DEVC NHF                                   
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      SURF POOL                                  
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.0525,0.0525,-0.0525,0.0525,0,0.046 
    REAL    only in ours      OBST PAN XB -0.0545,-0.0525,-0.0525,0.0525,0,0.056 
    REAL    only in ours      OBST PAN XB 0.0525,0.0545,-0.0525,0.0525,0,0.056 
    REAL    only in ours      OBST PAN XB -0.0525,0.0525,-0.0545,-0.0525,0,0.056 
    REAL    only in ours      OBST PAN XB -0.0525,0.0525,0.0525,0.0545,0,0.056 
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=FUEL
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## H15_1cm.fds  -  79 real, 9 benign

    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=134,134,90
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.16,0,-0.16,0,0,0.16 ours=-0.675,0.675,-0.675,0.675,0,0.9
    REAL    only in reference MULT MESH                                  
    REAL    differs           TIME                                       T_END: ref=1500 ours=300
    REAL    ours only         REAC#1 N-HEPTANE                           C=7
    REAL    ours only         REAC#1 N-HEPTANE                           H=16
    REAL    ours only         REAC#1 N-HEPTANE                           HEAT_OF_COMBUSTION=43610
    REAL    ours only         REAC#1 N-HEPTANE                           O=0
    REAL    only in reference MATL HEPTANE LIQUID                        
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    only in reference MATL FERMACELL                             
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF HEPTANE POOL                          
    REAL    only in reference OBST HEPTANE POOL XB -0.07,0.08,-0.07,0.08,0,0.04 
    REAL    only in reference OBST STEEL SHEET XB -0.07,-0.07,-0.07,0.08,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB 0.08,0.08,-0.07,0.08,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.07,0.08,0.08,0.08,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.07,0.08,-0.07,-0.07,0,0.05 
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE            
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF PBY=0 QUANTITY=U-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=V-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=W-VELOCITY VECTOR=True 
    REAL    only in reference DEVC LIQUID HEIGHT                         
    REAL    only in reference DEVC SURFACE TEMPERATURE                   
    REAL    only in reference DEVC T05                                   
    REAL    only in reference DEVC T10                                   
    REAL    only in reference DEVC T15                                   
    REAL    only in reference DEVC T20                                   
    REAL    only in reference DEVC T25                                   
    REAL    only in reference DEVC T30                                   
    REAL    only in reference DEVC T35                                   
    REAL    only in reference DEVC T40                                   
    REAL    only in reference DEVC T45                                   
    REAL    only in reference DEVC RHF                                   
    REAL    only in reference DEVC CHF                                   
    REAL    only in reference DEVC THF                                   
    REAL    only in reference DEVC NHF                                   
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      SURF POOL                                  
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.075,0.075,-0.075,0.075,0,0.046 
    REAL    only in ours      OBST PAN XB -0.077,-0.075,-0.075,0.075,0,0.056 
    REAL    only in ours      OBST PAN XB 0.075,0.077,-0.075,0.075,0,0.056 
    REAL    only in ours      OBST PAN XB -0.075,0.075,-0.077,-0.075,0,0.056 
    REAL    only in ours      OBST PAN XB -0.075,0.075,0.075,0.077,0,0.056 
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=FUEL
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## H5_1cm.fds  -  78 real, 9 benign

    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=50,50,32
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.16,0,-0.16,0,0,0.16 ours=-0.2475,0.2475,-0.2475,0.2475,0,0.33
    REAL    only in reference MULT MESH                                  
    REAL    differs           TIME                                       T_END: ref=2000 ours=300
    REAL    ours only         REAC#1 N-HEPTANE                           C=7
    REAL    ours only         REAC#1 N-HEPTANE                           H=16
    REAL    ours only         REAC#1 N-HEPTANE                           HEAT_OF_COMBUSTION=43610
    REAL    ours only         REAC#1 N-HEPTANE                           O=0
    REAL    only in reference MATL HEPTANE LIQUID                        
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    only in reference MATL FERMACELL                             
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF HEPTANE POOL                          
    REAL    only in reference OBST HEPTANE POOL XB -0.02,0.03,-0.02,0.03,0,0.04 
    REAL    only in reference OBST STEEL SHEET XB -0.02,-0.02,-0.02,0.03,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB 0.03,0.03,-0.02,0.03,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.02,0.03,0.03,0.03,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.02,0.03,-0.02,-0.02,0,0.05 
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE            
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF PBY=0 QUANTITY=U-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=V-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=W-VELOCITY VECTOR=True 
    REAL    only in reference DEVC LIQUID HEIGHT                         
    REAL    only in reference DEVC SURFACE TEMPERATURE                   
    REAL    only in reference DEVC T05                                   
    REAL    only in reference DEVC T10                                   
    REAL    only in reference DEVC T15                                   
    REAL    only in reference DEVC T20                                   
    REAL    only in reference DEVC T25                                   
    REAL    only in reference DEVC T30                                   
    REAL    only in reference DEVC T35                                   
    REAL    only in reference DEVC T40                                   
    REAL    only in reference DEVC T45                                   
    REAL    only in reference DEVC RHF                                   
    REAL    only in reference DEVC CHF                                   
    REAL    only in reference DEVC THF                                   
    REAL    only in reference DEVC NHF                                   
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      SURF POOL                                  
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.0275,0.0275,-0.0275,0.0275,0,0.046 
    REAL    only in ours      OBST PAN XB -0.0295,-0.0275,-0.0275,0.0275,0,0.056 
    REAL    only in ours      OBST PAN XB 0.0275,0.0295,-0.0275,0.0275,0,0.056 
    REAL    only in ours      OBST PAN XB -0.0275,0.0275,-0.0295,-0.0275,0,0.056 
    REAL    only in ours      OBST PAN XB -0.0275,0.0275,0.0275,0.0295,0,0.056 
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=FUEL
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## H8_1cm.fds  -  79 real, 9 benign

    REAL    differs           MISC                                       TMPA: ref=17 ours=20
    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=72,72,48
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.16,0,-0.16,0,0,0.16 ours=-0.36,0.36,-0.36,0.36,0,0.48
    REAL    only in reference MULT MESH                                  
    REAL    differs           TIME                                       T_END: ref=2000 ours=300
    REAL    ours only         REAC#1 N-HEPTANE                           C=7
    REAL    ours only         REAC#1 N-HEPTANE                           H=16
    REAL    ours only         REAC#1 N-HEPTANE                           HEAT_OF_COMBUSTION=43610
    REAL    ours only         REAC#1 N-HEPTANE                           O=0
    REAL    only in reference MATL HEPTANE LIQUID                        
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    only in reference MATL FERMACELL                             
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF HEPTANE POOL                          
    REAL    only in reference OBST HEPTANE POOL XB -0.04,0.04,-0.04,0.04,0,0.04 
    REAL    only in reference OBST STEEL SHEET XB -0.04,-0.04,-0.04,0.04,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB 0.04,0.04,-0.04,0.04,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.04,0.04,0.04,0.04,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.04,0.04,-0.04,-0.04,0,0.05 
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE            
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF PBY=0 QUANTITY=U-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=V-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=W-VELOCITY VECTOR=True 
    REAL    only in reference DEVC LIQUID HEIGHT                         
    REAL    only in reference DEVC SURFACE TEMPERATURE                   
    REAL    only in reference DEVC T05                                   
    REAL    only in reference DEVC T10                                   
    REAL    only in reference DEVC T15                                   
    REAL    only in reference DEVC T20                                   
    REAL    only in reference DEVC T25                                   
    REAL    only in reference DEVC T30                                   
    REAL    only in reference DEVC T35                                   
    REAL    only in reference DEVC T40                                   
    REAL    only in reference DEVC T45                                   
    REAL    only in reference DEVC RHF                                   
    REAL    only in reference DEVC CHF                                   
    REAL    only in reference DEVC THF                                   
    REAL    only in reference DEVC NHF                                   
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in ours      MATL N-HEPTANE                             
    REAL    only in ours      SURF POOL                                  
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.04,0.04,-0.04,0.04,0,0.046 
    REAL    only in ours      OBST PAN XB -0.042,-0.04,-0.04,0.04,0,0.056 
    REAL    only in ours      OBST PAN XB 0.04,0.042,-0.04,0.04,0,0.056  
    REAL    only in ours      OBST PAN XB -0.04,0.04,-0.042,-0.04,0,0.056 
    REAL    only in ours      OBST PAN XB -0.04,0.04,0.04,0.042,0,0.056  
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=FUEL
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## M10_1cm.fds  -  79 real, 9 benign

    REAL    differs           MISC                                       TMPA: ref=17 ours=20
    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=94,94,64
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.16,0,-0.16,0,0,0.16 ours=-0.4725,0.4725,-0.4725,0.4725,0,0.63
    REAL    only in reference MULT MESH                                  
    REAL    differs           TIME                                       T_END: ref=3000 ours=300
    REAL    ours only         REAC#1 METHANOL                            C=1
    REAL    ours only         REAC#1 METHANOL                            H=4
    REAL    ours only         REAC#1 METHANOL                            HEAT_OF_COMBUSTION=21060
    REAL    ours only         REAC#1 METHANOL                            O=1
    REAL    only in reference MATL METHANOL LIQUID                       
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    only in reference MATL FERMACELL                             
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF METHANOL POOL                         
    REAL    only in reference OBST METHANOL POOL XB -0.05,0.05,-0.05,0.05,0,0.04 
    REAL    only in reference OBST STEEL SHEET XB -0.05,-0.05,-0.05,0.05,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB 0.05,0.05,-0.05,0.05,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.05,0.05,0.05,0.05,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.05,0.05,-0.05,-0.05,0,0.05 
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE            
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF PBY=0 QUANTITY=U-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=V-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=W-VELOCITY VECTOR=True 
    REAL    only in reference DEVC LIQUID HEIGHT                         
    REAL    only in reference DEVC SURFACE TEMPERATURE                   
    REAL    only in reference DEVC T05                                   
    REAL    only in reference DEVC T10                                   
    REAL    only in reference DEVC T15                                   
    REAL    only in reference DEVC T20                                   
    REAL    only in reference DEVC T25                                   
    REAL    only in reference DEVC T30                                   
    REAL    only in reference DEVC T35                                   
    REAL    only in reference DEVC T40                                   
    REAL    only in reference DEVC T45                                   
    REAL    only in reference DEVC RHF                                   
    REAL    only in reference DEVC CHF                                   
    REAL    only in reference DEVC THF                                   
    REAL    only in reference DEVC NHF                                   
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in ours      MATL METHANOL                              
    REAL    only in ours      SURF POOL                                  
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.0525,0.0525,-0.0525,0.0525,0,0.046 
    REAL    only in ours      OBST PAN XB -0.0545,-0.0525,-0.0525,0.0525,0,0.056 
    REAL    only in ours      OBST PAN XB 0.0525,0.0545,-0.0525,0.0525,0,0.056 
    REAL    only in ours      OBST PAN XB -0.0525,0.0525,-0.0545,-0.0525,0,0.056 
    REAL    only in ours      OBST PAN XB -0.0525,0.0525,0.0525,0.0545,0,0.056 
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=FUEL
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## M15_1cm.fds  -  79 real, 9 benign

    REAL    differs           MISC                                       TMPA: ref=17 ours=20
    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=134,134,90
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.16,0,-0.16,0,0,0.16 ours=-0.675,0.675,-0.675,0.675,0,0.9
    REAL    only in reference MULT MESH                                  
    REAL    differs           TIME                                       T_END: ref=3000 ours=300
    REAL    ours only         REAC#1 METHANOL                            C=1
    REAL    ours only         REAC#1 METHANOL                            H=4
    REAL    ours only         REAC#1 METHANOL                            HEAT_OF_COMBUSTION=21060
    REAL    ours only         REAC#1 METHANOL                            O=1
    REAL    only in reference MATL METHANOL LIQUID                       
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    only in reference MATL FERMACELL                             
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF METHANOL POOL                         
    REAL    only in reference OBST METHANOL POOL XB -0.07,0.08,-0.07,0.08,0,0.04 
    REAL    only in reference OBST STEEL SHEET XB -0.07,-0.07,-0.07,0.08,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB 0.08,0.08,-0.07,0.08,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.07,0.08,0.08,0.08,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.07,0.08,-0.07,-0.07,0,0.05 
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE            
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF PBY=0 QUANTITY=U-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=V-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=W-VELOCITY VECTOR=True 
    REAL    only in reference DEVC LIQUID HEIGHT                         
    REAL    only in reference DEVC SURFACE TEMPERATURE                   
    REAL    only in reference DEVC T05                                   
    REAL    only in reference DEVC T10                                   
    REAL    only in reference DEVC T15                                   
    REAL    only in reference DEVC T20                                   
    REAL    only in reference DEVC T25                                   
    REAL    only in reference DEVC T30                                   
    REAL    only in reference DEVC T35                                   
    REAL    only in reference DEVC T40                                   
    REAL    only in reference DEVC T45                                   
    REAL    only in reference DEVC RHF                                   
    REAL    only in reference DEVC CHF                                   
    REAL    only in reference DEVC THF                                   
    REAL    only in reference DEVC NHF                                   
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in ours      MATL METHANOL                              
    REAL    only in ours      SURF POOL                                  
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.075,0.075,-0.075,0.075,0,0.046 
    REAL    only in ours      OBST PAN XB -0.077,-0.075,-0.075,0.075,0,0.056 
    REAL    only in ours      OBST PAN XB 0.075,0.077,-0.075,0.075,0,0.056 
    REAL    only in ours      OBST PAN XB -0.075,0.075,-0.077,-0.075,0,0.056 
    REAL    only in ours      OBST PAN XB -0.075,0.075,0.075,0.077,0,0.056 
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=FUEL
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## M5_1cm.fds  -  79 real, 9 benign

    REAL    differs           MISC                                       TMPA: ref=17 ours=20
    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=50,50,32
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.16,0,-0.16,0,0,0.16 ours=-0.2475,0.2475,-0.2475,0.2475,0,0.33
    REAL    only in reference MULT MESH                                  
    REAL    differs           TIME                                       T_END: ref=3000 ours=300
    REAL    ours only         REAC#1 METHANOL                            C=1
    REAL    ours only         REAC#1 METHANOL                            H=4
    REAL    ours only         REAC#1 METHANOL                            HEAT_OF_COMBUSTION=21060
    REAL    ours only         REAC#1 METHANOL                            O=1
    REAL    only in reference MATL METHANOL LIQUID                       
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    only in reference MATL FERMACELL                             
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF METHANOL POOL                         
    REAL    only in reference OBST METHANOL POOL XB -0.02,0.03,-0.02,0.03,0,0.04 
    REAL    only in reference OBST STEEL SHEET XB -0.02,-0.02,-0.02,0.03,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB 0.03,0.03,-0.02,0.03,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.02,0.03,0.03,0.03,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.02,0.03,-0.02,-0.02,0,0.05 
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE            
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF PBY=0 QUANTITY=U-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=V-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=W-VELOCITY VECTOR=True 
    REAL    only in reference DEVC LIQUID HEIGHT                         
    REAL    only in reference DEVC SURFACE TEMPERATURE                   
    REAL    only in reference DEVC T05                                   
    REAL    only in reference DEVC T10                                   
    REAL    only in reference DEVC T15                                   
    REAL    only in reference DEVC T20                                   
    REAL    only in reference DEVC T25                                   
    REAL    only in reference DEVC T30                                   
    REAL    only in reference DEVC T35                                   
    REAL    only in reference DEVC T40                                   
    REAL    only in reference DEVC T45                                   
    REAL    only in reference DEVC RHF                                   
    REAL    only in reference DEVC CHF                                   
    REAL    only in reference DEVC THF                                   
    REAL    only in reference DEVC NHF                                   
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in ours      MATL METHANOL                              
    REAL    only in ours      SURF POOL                                  
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.0275,0.0275,-0.0275,0.0275,0,0.046 
    REAL    only in ours      OBST PAN XB -0.0295,-0.0275,-0.0275,0.0275,0,0.056 
    REAL    only in ours      OBST PAN XB 0.0275,0.0295,-0.0275,0.0275,0,0.056 
    REAL    only in ours      OBST PAN XB -0.0275,0.0275,-0.0295,-0.0275,0,0.056 
    REAL    only in ours      OBST PAN XB -0.0275,0.0275,0.0275,0.0295,0,0.056 
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=FUEL
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## M8_1cm.fds  -  79 real, 9 benign

    REAL    differs           MISC                                       TMPA: ref=19 ours=20
    REAL    differs           MESH#1                                     IJK: ref=16,16,16 ours=72,72,48
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.16,0,-0.16,0,0,0.16 ours=-0.36,0.36,-0.36,0.36,0,0.48
    REAL    only in reference MULT MESH                                  
    REAL    differs           TIME                                       T_END: ref=3000 ours=300
    REAL    ours only         REAC#1 METHANOL                            C=1
    REAL    ours only         REAC#1 METHANOL                            H=4
    REAL    ours only         REAC#1 METHANOL                            HEAT_OF_COMBUSTION=21060
    REAL    ours only         REAC#1 METHANOL                            O=1
    REAL    only in reference MATL METHANOL LIQUID                       
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    only in reference MATL FERMACELL                             
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF METHANOL POOL                         
    REAL    only in reference OBST METHANOL POOL XB -0.04,0.04,-0.04,0.04,0,0.04 
    REAL    only in reference OBST STEEL SHEET XB -0.04,-0.04,-0.04,0.04,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB 0.04,0.04,-0.04,0.04,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.04,0.04,0.04,0.04,0,0.05 
    REAL    only in reference OBST STEEL SHEET XB -0.04,0.04,-0.04,-0.04,0,0.05 
    REAL    only in reference VENT OPEN MB YMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE            
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF PBY=0 QUANTITY=U-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=V-VELOCITY VECTOR=True 
    REAL    only in reference SLCF PBY=0 QUANTITY=W-VELOCITY VECTOR=True 
    REAL    only in reference DEVC LIQUID HEIGHT                         
    REAL    only in reference DEVC SURFACE TEMPERATURE                   
    REAL    only in reference DEVC T05                                   
    REAL    only in reference DEVC T10                                   
    REAL    only in reference DEVC T15                                   
    REAL    only in reference DEVC T20                                   
    REAL    only in reference DEVC T25                                   
    REAL    only in reference DEVC T30                                   
    REAL    only in reference DEVC T35                                   
    REAL    only in reference DEVC T40                                   
    REAL    only in reference DEVC T45                                   
    REAL    only in reference DEVC RHF                                   
    REAL    only in reference DEVC CHF                                   
    REAL    only in reference DEVC THF                                   
    REAL    only in reference DEVC NHF                                   
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in ours      MATL METHANOL                              
    REAL    only in ours      SURF POOL                                  
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST POOL XB -0.04,0.04,-0.04,0.04,0,0.046 
    REAL    only in ours      OBST PAN XB -0.042,-0.04,-0.04,0.04,0,0.056 
    REAL    only in ours      OBST PAN XB 0.04,0.042,-0.04,0.04,0,0.056  
    REAL    only in ours      OBST PAN XB -0.04,0.04,-0.042,-0.04,0,0.056 
    REAL    only in ours      OBST PAN XB -0.04,0.04,0.04,0.042,0,0.056  
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC MLR                                   
    REAL    only in ours      RAMP IGN                                   
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=FUEL
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       
