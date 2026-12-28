# NIST_FSE_2008: FireTwins-generated vs firemodels/fds Validation input files

## ISOHept19.fds  -  132 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=720 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.9,1.5,1.5,2.1,0,0.1         
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOHept22.fds  -  139 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    MISC                                       POROUS_FLOOR=False
    REAL    ours only         MISC                                       SUPPRESSION=False
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=2400 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference PART HEPTANE DROPLETS                      
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference DEVC NOZ_1                                 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,2.1,0.01,0.01 
    REAL    only in reference OBST STEEL SHEET XB 0.9,0.9,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 1.5,1.5,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,1.5,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,2.1,2.1,0.01,0.1 
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOHept23.fds  -  139 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    MISC                                       POROUS_FLOOR=False
    REAL    ours only         MISC                                       SUPPRESSION=False
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=2400 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference PART HEPTANE DROPLETS                      
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference DEVC NOZ_1                                 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,2.1,0.01,0.01 
    REAL    only in reference OBST STEEL SHEET XB 0.9,0.9,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 1.5,1.5,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,1.5,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,2.1,2.1,0.01,0.1 
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.2,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.15,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,1.25,2.4,0,2.5         
    REAL    only in ours      OBST WALL XB -0.1,0,1.15,1.25,2,2.5        
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOHept24.fds  -  139 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    MISC                                       POROUS_FLOOR=False
    REAL    ours only         MISC                                       SUPPRESSION=False
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=2700 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference PART HEPTANE DROPLETS                      
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference DEVC NOZ_1                                 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,2.1,0.01,0.01 
    REAL    only in reference OBST STEEL SHEET XB 0.9,0.9,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 1.5,1.5,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,1.5,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,2.1,2.1,0.01,0.1 
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.2,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.15,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,1.25,2.4,0,2.5         
    REAL    only in ours      OBST WALL XB -0.1,0,1.15,1.25,2,2.5        
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOHept25.fds  -  139 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    MISC                                       POROUS_FLOOR=False
    REAL    ours only         MISC                                       SUPPRESSION=False
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=1680 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference PART HEPTANE DROPLETS                      
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference DEVC NOZ_1                                 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,2.1,0.01,0.01 
    REAL    only in reference OBST STEEL SHEET XB 0.9,0.9,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 1.5,1.5,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,1.5,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,2.1,2.1,0.01,0.1 
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1,1.4,-0.2,0.1,0,2                
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1,0,2.5              
    REAL    only in ours      OBST WALL XB -0.1,0,1.4,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1,1.4,2,2.5            
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOHept26.fds  -  138 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    MISC                                       POROUS_FLOOR=False
    REAL    ours only         MISC                                       SUPPRESSION=False
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference PART HEPTANE DROPLETS                      
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference DEVC NOZ_1                                 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,2.1,0.01,0.01 
    REAL    only in reference OBST STEEL SHEET XB 0.9,0.9,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 1.5,1.5,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,1.5,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,2.1,2.1,0.01,0.1 
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1,1.4,-0.2,0.1,0,2                
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1,0,2.5              
    REAL    only in ours      OBST WALL XB -0.1,0,1.4,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1,1.4,2,2.5            
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOHept27.fds  -  139 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    MISC                                       POROUS_FLOOR=False
    REAL    ours only         MISC                                       SUPPRESSION=False
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=3000 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference PART HEPTANE DROPLETS                      
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference DEVC NOZ_1                                 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,2.1,0.01,0.01 
    REAL    only in reference OBST STEEL SHEET XB 0.9,0.9,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 1.5,1.5,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,1.5,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,2.1,2.1,0.01,0.1 
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.2,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.15,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,1.25,2.4,0,2.5         
    REAL    only in ours      OBST WALL XB -0.1,0,1.15,1.25,2,2.5        
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOHept28.fds  -  139 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    MISC                                       POROUS_FLOOR=False
    REAL    ours only         MISC                                       SUPPRESSION=False
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=1400 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference PART HEPTANE DROPLETS                      
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference DEVC NOZ_1                                 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,2.1,0.01,0.01 
    REAL    only in reference OBST STEEL SHEET XB 0.9,0.9,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 1.5,1.5,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,1.5,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,2.1,2.1,0.01,0.1 
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOHept8.fds  -  132 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=450 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    reference only    DUMP                                       DT_HRR=5
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.9,1.5,1.5,2.1,0,0.1         
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOHept9.fds  -  132 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=840 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    reference only    DUMP                                       DT_HRR=5
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.9,1.5,1.5,2.1,0,0.1         
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOHeptD12.fds  -  137 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=800 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE1                                 
    REAL    only in reference SURF FIRE2                                 
    REAL    only in reference OBST FIRE1 XB 0.9,1.4,1.6,2.1,0,0.1        
    REAL    only in reference OBST FIRE2 XB 0.8,1.3,3.1,3.6,0,0.1        
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP1                            
    REAL    only in reference RAMP FIRE_RAMP2                            
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.55,2.05,0.47,0.97,0,0.1    
    REAL    only in ours      OBST INERT XB 1.55,2.05,1.43,1.93,0,0.1    
    REAL    only in ours      VENT BURNER XB 1.55,2.05,0.47,0.97,0.1,0.1 
    REAL    only in ours      VENT BURNER XB 1.55,2.05,1.43,1.93,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOHeptD13.fds  -  137 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=750 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE1                                 
    REAL    only in reference SURF FIRE2                                 
    REAL    only in reference OBST FIRE1 XB 0.9,1.4,1.6,2.1,0,0.1        
    REAL    only in reference OBST FIRE2 XB 0.8,1.3,3.1,3.6,0,0.1        
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=N-HEPTANE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP1                            
    REAL    only in reference RAMP FIRE_RAMP2                            
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.55,2.05,0.47,0.97,0,0.1    
    REAL    only in ours      OBST INERT XB 1.55,2.05,1.43,1.93,0,0.1    
    REAL    only in ours      VENT BURNER XB 1.55,2.05,0.47,0.97,0.1,0.1 
    REAL    only in ours      VENT BURNER XB 1.55,2.05,1.43,1.93,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISONG3.fds  -  135 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=4500 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference SPEC ETHYLENE                              
    REAL    only in reference SPEC PROPANE                               
    REAL    only in reference SPEC NG                                    
    REAL    only in reference REAC#1 NG                                  
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL I XB 0.7,1.7,1.3,2.3,0,0.1       
    REAL    only in reference VENT FIRE XB 0.7,1.7,1.3,2.3,0.1,0.1       
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 0.8,1.6,-0.3,0.1,0,1.9            
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=NG 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,0.8,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.6,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,0.8,1.6,2,2.5          
    REAL    only in ours      OBST INERT XB 1.3,2.3,0.7,1.7,0,0.1        
    REAL    only in ours      VENT BURNER XB 1.3,2.3,0.7,1.7,0.1,0.1     
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISONG32.fds  -  135 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=1500 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SPEC METHANE                               
    REAL    only in reference SPEC ETHYLENE                              
    REAL    only in reference SPEC PROPANE                               
    REAL    only in reference SPEC NG                                    
    REAL    only in reference REAC#1 NG                                  
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL I XB 0.9,1.4,1.6,2.1,0,0.1       
    REAL    only in reference VENT FIRE XB 0.9,1.4,1.6,2.1,0.1,0.1       
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=NG 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.53542,2.06458,0.935425,1.46458,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.53542,2.06458,0.935425,1.46458,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISONylon10.fds  -  133 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=1680 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SPEC NYLON                                 
    REAL    only in reference REAC#1 NYLON                               
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.9,1.5,1.5,2.1,0,0.1         
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=NYLON 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOPP11.fds  -  132 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=2700 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 PROPYLENE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.9,1.5,1.5,2.1,0,0.1         
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=PROPYLENE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOPP18.fds  -  135 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=2500 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 PROPYLENE                           
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.9,1.4,1.6,2.1,0,0.1         
    REAL    only in reference OBST FIRE XB 0.8,1.3,3.1,3.6,0,0.1         
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=PROPYLENE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.366447,1.07355,0,0.1 
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,1.32645,2.03355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.366447,1.07355,0.1,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,1.32645,2.03355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOProp15.fds  -  132 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=900 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 ISOPROPANOL                         
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.9,1.5,1.5,2.1,0,0.1         
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=ISOPROPANOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOPropD14.fds  -  137 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=900 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 ISOPROPANOL                         
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE1                                 
    REAL    only in reference SURF FIRE2                                 
    REAL    only in reference OBST FIRE1 XB 0.9,1.4,1.6,2.1,0,0.1        
    REAL    only in reference OBST FIRE2 XB 0.8,1.3,3.1,3.6,0,0.1        
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=ISOPROPANOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP1                            
    REAL    only in reference RAMP FIRE_RAMP2                            
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.55,2.05,0.47,0.97,0,0.1    
    REAL    only in ours      OBST INERT XB 1.55,2.05,1.43,1.93,0,0.1    
    REAL    only in ours      VENT BURNER XB 1.55,2.05,0.47,0.97,0.1,0.1 
    REAL    only in ours      VENT BURNER XB 1.55,2.05,1.43,1.93,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOPropanol30.fds  -  139 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    MISC                                       POROUS_FLOOR=False
    REAL    ours only         MISC                                       SUPPRESSION=False
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=2400 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 ISOPROPANOL                         
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference PART DROPLETS                              
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference DEVC NOZ_1                                 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,2.1,0.01,0.01 
    REAL    only in reference OBST STEEL SHEET XB 0.9,0.9,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 1.5,1.5,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,1.5,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,2.1,2.1,0.01,0.1 
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=ISOPROPANOL 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOStyrene16.fds  -  134 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=2000 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SPEC STYRENE                               
    REAL    only in reference REAC#1 STYRENE                             
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.9,1.5,1.5,2.1,0,0.1         
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=STYRENE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP CP                                    
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOStyrene17.fds  -  134 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=2240 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SPEC STYRENE                               
    REAL    only in reference REAC#1 STYRENE                             
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.7,1.7,1.3,2.3,0,0.1         
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=STYRENE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP CP                                    
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.3,2.3,0.7,1.7,0,0.1        
    REAL    only in ours      VENT BURNER XB 1.3,2.3,0.7,1.7,0.1,0.1     
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOStyrene21.fds  -  134 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=2000 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference SPEC STYRENE                               
    REAL    only in reference REAC#1 STYRENE                             
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.9,1.5,1.5,2.1,0,0.1         
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=STYRENE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP CP                                    
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOToluene20.fds  -  132 real, 4 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=780 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 TOLUENE                             
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 0.9,1.5,1.5,2.1,0,0.1         
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=TOLUENE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MISC                                       
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## ISOToluene29.fds  -  139 real, 8 benign

    REAL    differs           MESH#1                                     IJK: ref=24,36,24 ours=73,48,36
    REAL    differs           MESH#1                                     XB: ref=0,2.4,0,3.6,0,2.4 ours=-2.4,4.9,-1.2,3.6,0,3.6
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    MISC                                       POROUS_FLOOR=False
    REAL    ours only         MISC                                       SUPPRESSION=False
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=2
    REAL    differs           TIME                                       T_END: ref=2400 ours=1200
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference REAC#1 TOLUENE                             
    REAL    only in reference SURF WALL I                                
    REAL    only in reference SURF WALL O                                
    REAL    only in reference SURF F WALL I                              
    REAL    only in reference SURF F WALL O                              
    REAL    only in reference SURF F WALL D                              
    REAL    only in reference SURF STEEL SHEET                           
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference PART DROPLETS                              
    REAL    only in reference PROP NOZZLE                                
    REAL    only in reference DEVC NOZ_1                                 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,2.1,0.01,0.01 
    REAL    only in reference OBST STEEL SHEET XB 0.9,0.9,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 1.5,1.5,1.5,2.1,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,1.5,1.5,0.01,0.1 
    REAL    only in reference OBST STEEL SHEET XB 0.9,1.5,2.1,2.1,0.01,0.1 
    REAL    only in reference VENT CONCRETE                              
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN XB 0,0,-2.4,0,-0.3,4.9           
    REAL    only in reference VENT OPEN XB 2.4,2.4,-2.4,0,-0.3,4.9       
    REAL    only in reference VENT OPEN XB 0,0,0,1,2.5,4.9               
    REAL    only in reference VENT OPEN XB 2.4,2.4,0,1,2.5,4.9           
    REAL    only in reference VENT OPEN XB 0,2.4,-2.4,1,4.9,4.9          
    REAL    only in reference VENT OPEN XB 0,2.4,0,0,-0.3,0              
    REAL    only in reference VENT OPEN XB 0,2.4,1,1,2.5,4.9             
    REAL    only in reference OBST WALL O XB 0,2.4,-0.2,1,2.4,2.5        
    REAL    only in reference OBST F WALL D XB 0,2.4,-0.2,0,-0.1,2.4     
    REAL    only in reference HOLE  XB 1.1,1.3,-0.2,0.1,0,2              
    REAL    only in reference OBST WALL I XB 1.1,1.3,-0.3,-0.1,-0.1,0    
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=45 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7800 ours=7850
    REAL    reference only    MATL STEEL                                 FYI=QUINTIERE, FIRE BEHAVIOR
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.77 ours=0.46
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL K-LITE HTZ                            
    REAL    only in reference DEVC O2REAR                                
    REAL    only in reference DEVC CO2REAR                               
    REAL    only in reference DEVC COREAR                                
    REAL    only in reference DEVC UHREAR                                
    REAL    only in reference DEVC TRSAMPPTRH                            
    REAL    only in reference DEVC O2FRONT                               
    REAL    only in reference DEVC CO2FRONT                              
    REAL    only in reference DEVC COFRONT                               
    REAL    only in reference DEVC UHFRONT                               
    REAL    only in reference DEVC TFSAMPPTRH                            
    REAL    only in reference DEVC TRSAMPA                               
    REAL    only in reference DEVC TFSAMPA                               
    REAL    only in reference DEVC YSOOTR                                
    REAL    only in reference DEVC YSOOTF                                
    REAL    only in reference DEVC HFRFL                                 
    REAL    only in reference DEVC HFFFL                                 
    REAL    only in reference DEVC HFOFL                                 
    REAL    only in reference DEVC HFRCE                                 
    REAL    only in reference DEVC HFCCE                                 
    REAL    only in reference DEVC HFFCE                                 
    REAL    only in reference DEVC TSHFRFL                               
    REAL    only in reference DEVC TSHFFFL                               
    REAL    only in reference DEVC TSHFOFL                               
    REAL    only in reference DEVC TSHFRCE                               
    REAL    only in reference DEVC TSHFCCE                               
    REAL    only in reference DEVC TSHFFCE                               
    REAL    only in reference DEVC TSXHFRFL                              
    REAL    only in reference DEVC TSXHFFFL                              
    REAL    only in reference DEVC TSXHFRCE                              
    REAL    only in reference DEVC TSXHFCCE                              
    REAL    only in reference DEVC TSXHFFCE                              
    REAL    only in reference DEVC TR3                                   
    REAL    only in reference DEVC TR30                                  
    REAL    only in reference DEVC TR60                                  
    REAL    only in reference DEVC TR90                                  
    REAL    only in reference DEVC TR105                                 
    REAL    only in reference DEVC TR120                                 
    REAL    only in reference DEVC TR135                                 
    REAL    only in reference DEVC TR150                                 
    REAL    only in reference DEVC TR180                                 
    REAL    only in reference DEVC TR210                                 
    REAL    only in reference DEVC TR237                                 
    REAL    only in reference DEVC TF3                                   
    REAL    only in reference DEVC TF30                                  
    REAL    only in reference DEVC TF60                                  
    REAL    only in reference DEVC TF90                                  
    REAL    only in reference DEVC TF105                                 
    REAL    only in reference DEVC TF120                                 
    REAL    only in reference DEVC TF135                                 
    REAL    only in reference DEVC TF150                                 
    REAL    only in reference DEVC TF180                                 
    REAL    only in reference DEVC TF210                                 
    REAL    only in reference DEVC TF237                                 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBX=1.2 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBX=1.2 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True DRY=True PBX=1.2 QUANTITY=VOLUME FRACTION SPEC_ID=TOLUENE 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP K-LITE HTZ K                          
    REAL    only in reference RAMP K-LITE HTZ C                          
    REAL    only in ours      MATL INSULATION                            
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,3.6,0,2.4,2.4,2.5           
    REAL    only in ours      OBST WALL XB 3.6,3.7,0,2.4,0,2.5           
    REAL    only in ours      OBST WALL XB 0,3.6,-0.1,0,0,2.5            
    REAL    only in ours      OBST WALL XB 0,3.6,2.4,2.5,0,2.5           
    REAL    only in ours      OBST WALL XB -0.1,0,0,1.1,0,2.5            
    REAL    only in ours      OBST WALL XB -0.1,0,1.3,2.4,0,2.5          
    REAL    only in ours      OBST WALL XB -0.1,0,1.1,1.3,2,2.5          
    REAL    only in ours      OBST INERT XB 1.44645,2.15355,0.846447,1.55355,0,0.1 
    REAL    only in ours      VENT BURNER XB 1.44645,2.15355,0.846447,1.55355,0.1,0.1 
    REAL    only in ours      DEVC O2_FRONT                              
    REAL    only in ours      DEVC CO2_FRONT                             
    REAL    only in ours      DEVC CO_FRONT                              
    REAL    only in ours      DEVC TC_FRONT                              
    REAL    only in ours      DEVC O2_BACK                               
    REAL    only in ours      DEVC CO2_BACK                              
    REAL    only in ours      DEVC CO_BACK                               
    REAL    only in ours      DEVC TC_BACK                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       
