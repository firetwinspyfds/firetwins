# BST_FRS_wood_cribs: FireTwins-generated vs firemodels/fds Validation input files

## BST_FRS_1.fds  -  302 real, 10 benign

    REAL    differs           TIME                                       T_END: ref=6000 ours=3600
    REAL    differs           MESH#1                                     ID: ref=MESH 1 ours=COMPARTMENT
    REAL    differs           MESH#1                                     IJK: ref=25,28,28 ours=114,28,14
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=0,2.5,0,2.8,0,2.8 ours=0,22.9,0,5.6,0,2.8
    REAL    only in reference MULT M1                                    
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT M2                                    
    REAL    differs           DUMP                                       DT_BNDF: ref=10 ours=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_RESTART=600
    REAL    differs           DUMP                                       DT_SLCF: ref=10 ours=0.1
    REAL    only in reference SPEC WOOD GAS                              
    REAL    ours only         REAC#1 WOOD GAS                            C=3.4
    REAL    reference only    REAC#1 WOOD GAS                            CRITICAL_FLAME_TEMPERATURE=1337
    REAL    ours only         REAC#1 WOOD GAS                            H=6.2
    REAL    reference only    REAC#1 WOOD GAS                            HEAT_OF_COMBUSTION=17500
    REAL    differs           REAC#1 WOOD GAS                            ID: ref=WOOD GAS ours=WOODGAS
    REAL    ours only         REAC#1 WOOD GAS                            O=2.5
    REAL    differs           REAC#1 WOOD GAS                            SOOT_YIELD: ref=0.01 ours=0.015
    REAL    only in reference MATL CWALLS                                
    REAL    only in reference MATL CSLABS                                
    REAL    only in reference MATL CERAMIC                               
    REAL    only in reference MATL FSAND                                 
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL CONCRETE                              
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 60 ours=GRAY
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC ours=CERAMIC FIBRE
    REAL    differs           SURF WALL                                  MATL_ID(2,1): ref=CWALLS ours=BLOCK
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.05,0.107 ours=0.05,0.215
    REAL    differs           SURF ROOF                                  COLOR: ref=GRAY 80 ours=GRAY
    REAL    differs           SURF ROOF                                  MATL_ID(1,1): ref=CERAMIC ours=CERAMIC FIBRE
    REAL    differs           SURF ROOF                                  MATL_ID(2,1): ref=CSLABS ours=AERATED CONCRETE
    REAL    differs           SURF ROOF                                  THICKNESS: ref=0.05,0.1 ours=0.05,0.2
    REAL    differs           SURF FLOOR                                 COLOR: ref=BROWN ours=BEIGE
    REAL    reference only    SURF FLOOR                                 DEFAULT=True
    REAL    differs           SURF FLOOR                                 MATL_ID(1,1): ref=FSAND ours=SAND
    REAL    reference only    SURF FLOOR                                 MATL_ID(2,1)=CONCRETE
    REAL    differs           SURF FLOOR                                 THICKNESS: ref=0.075,0.3 ours=0.125
    REAL    only in reference SURF I-FLANGE C                            
    REAL    only in reference SURF I-WEB C                               
    REAL    only in reference SURF FLANGE C                              
    REAL    only in reference SURF WEB C                                 
    REAL    only in reference SURF I-FLANGE B                            
    REAL    only in reference SURF I-WEB B                               
    REAL    only in reference SURF FLANGE B                              
    REAL    only in reference SURF WEB B                                 
    REAL    only in reference SURF IGNITOR                               
    REAL    only in reference SURF PINE_INIT                             
    REAL    only in reference SURF PINE                                  
    REAL    only in reference MATL PINE_INIT                             
    REAL    only in reference MATL MOISTURE_INIT                         
    REAL    only in reference MATL PINE                                  
    REAL    ours only         MATL CHAR                                  CONDUCTIVITY=0.1
    REAL    reference only    MATL CHAR                                  CONDUCTIVITY_RAMP=CHAR_K
    REAL    differs           MATL CHAR                                  DENSITY: ref=70.2 ours=100
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=CHAR_CP
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,0.4,1.4,0,0        
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,2.3,3.3,0,0        
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,4.2,5.2,0,0        
    REAL    only in reference VENT OPEN XB 23,23,0,5.6,2.8,5.6           
    REAL    only in reference VENT OPEN XB 25,25,0,5.6,0,5.6             
    REAL    only in reference VENT OPEN XB 23,25,0,5.6,5.6,5.6           
    REAL    only in reference VENT OPEN XB 23,25,0,0,0,5.6               
    REAL    only in reference VENT OPEN XB 23,25,5.6,5.6,0,5.6           
    REAL    only in reference VENT ROOF XB 0,23,0,5.6,2.8,2.8            
    REAL    only in reference VENT WALL XB 0,23,0,0,0,2.8                
    REAL    only in reference VENT WALL XB 0,23,5.6,5.6,0,2.8            
    REAL    only in reference VENT WALL XB 0,0,0,5.6,0,2.8               
    REAL    only in reference MULT C1                                    
    REAL    only in reference MULT C2                                    
    REAL    only in reference OBST PINE_INIT XB 1,2,0.4,0.5,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,0.4,1.4,0.1,0.2    
    REAL    only in reference OBST PINE_INIT XB 1,2,2.3,2.4,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,2.3,3.3,0.1,0.2    
    REAL    only in reference OBST PINE_INIT XB 1,2,4.2,4.3,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,4.2,5.2,0.1,0.2    
    REAL    only in reference OBST PINE XB 3,4,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 3,4,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 3,4,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,0.4,0.5,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,2.3,2.4,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,4.2,4.3,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 11,12,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 11,12,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 11,12,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST I-FLANGE C XB 3.4,3.6,1.8,2,1.8,2.8   
    REAL    only in reference OBST FLANGE C XB 3.4,3.6,4.6,4.8,1.8,2.8   
    REAL    only in reference OBST I-FLANGE C XB 11.4,11.6,0.8,1,1.8,2.8 
    REAL    only in reference OBST FLANGE C XB 11.4,11.6,3.6,3.8,1.8,2.8 
    REAL    only in reference OBST I-FLANGE C XB 19.4,19.6,1.8,2,1.8,2.8 
    REAL    only in reference OBST FLANGE C XB 19.4,19.6,4.6,4.8,1.8,2.8 
    REAL    only in reference OBST I-WEB B XB 2,3,0.8,1,2.5,2.8          
    REAL    only in reference OBST WEB B XB 2,3,3.6,3.8,2.5,2.8          
    REAL    only in reference OBST I-WEB B XB 11,12,1.8,2,2.5,2.8        
    REAL    only in reference OBST WEB B XB 11,12,4.6,4.8,2.5,2.8        
    REAL    only in reference OBST I-WEB B XB 19,20,0.8,1,2.5,2.8        
    REAL    only in reference OBST WEB B XB 19,20,3.6,3.8,2.5,2.8        
    REAL    only in reference SLCF PBY=2.8 QUANTITY=TEMPERATURE          
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC C02_AVE                               
    REAL    only in reference DEVC C06_AVE                               
    REAL    only in reference DEVC C10_AVE                               
    REAL    only in reference DEVC C2N_AVE                               
    REAL    only in reference DEVC C2S_AVE                               
    REAL    only in reference DEVC C6N_AVE                               
    REAL    only in reference DEVC C6S_AVE                               
    REAL    only in reference DEVC C10N_AVE                              
    REAL    only in reference DEVC C10S_AVE                              
    REAL    only in reference DEVC B2N                                   
    REAL    only in reference DEVC B2S                                   
    REAL    only in reference DEVC B6N                                   
    REAL    only in reference DEVC B6S                                   
    REAL    only in reference DEVC B10N                                  
    REAL    only in reference DEVC B10S                                  
    REAL    only in reference CTRL ROW02_TC_AVE                          
    REAL    only in reference CTRL ROW06_TC_AVE                          
    REAL    only in reference CTRL ROW10_TC_AVE                          
    REAL    only in reference CTRL ROW02_TC_SUM                          
    REAL    only in reference CTRL ROW06_TC_SUM                          
    REAL    only in reference CTRL ROW10_TC_SUM                          
    REAL    only in reference DEVC C2-1                                  
    REAL    only in reference DEVC C2-2                                  
    REAL    only in reference DEVC C2-3                                  
    REAL    only in reference DEVC C2-4                                  
    REAL    only in reference DEVC C2-5                                  
    REAL    only in reference DEVC C2-6                                  
    REAL    only in reference DEVC C2-7                                  
    REAL    only in reference DEVC C2-8                                  
    REAL    only in reference DEVC C2-9                                  
    REAL    only in reference DEVC C2-10                                 
    REAL    only in reference DEVC C2-11                                 
    REAL    only in reference DEVC C6-1                                  
    REAL    only in reference DEVC C6-2                                  
    REAL    only in reference DEVC C6-3                                  
    REAL    only in reference DEVC C6-4                                  
    REAL    only in reference DEVC C6-5                                  
    REAL    only in reference DEVC C6-6                                  
    REAL    only in reference DEVC C6-7                                  
    REAL    only in reference DEVC C6-8                                  
    REAL    only in reference DEVC C6-9                                  
    REAL    only in reference DEVC C6-10                                 
    REAL    only in reference DEVC C6-11                                 
    REAL    only in reference DEVC C10-1                                 
    REAL    only in reference DEVC C10-2                                 
    REAL    only in reference DEVC C10-3                                 
    REAL    only in reference DEVC C10-4                                 
    REAL    only in reference DEVC C10-5                                 
    REAL    only in reference DEVC C10-6                                 
    REAL    only in reference DEVC C10-7                                 
    REAL    only in reference DEVC C10-8                                 
    REAL    only in reference DEVC C10-9                                 
    REAL    only in reference DEVC C10-10                                
    REAL    only in reference DEVC C10-11                                
    REAL    only in reference CTRL C2N_TC_AVE                            
    REAL    only in reference CTRL C2S_TC_AVE                            
    REAL    only in reference CTRL C6N_TC_AVE                            
    REAL    only in reference CTRL C6S_TC_AVE                            
    REAL    only in reference CTRL C10N_TC_AVE                           
    REAL    only in reference CTRL C10S_TC_AVE                           
    REAL    only in reference CTRL C2N_TC_SUM                            
    REAL    only in reference CTRL C2S_TC_SUM                            
    REAL    only in reference CTRL C6N_TC_SUM                            
    REAL    only in reference CTRL C6S_TC_SUM                            
    REAL    only in reference CTRL C10N_TC_SUM                           
    REAL    only in reference CTRL C10S_TC_SUM                           
    REAL    only in reference DEVC C2N-1                                 
    REAL    only in reference DEVC C2S-1                                 
    REAL    only in reference DEVC C2N-2                                 
    REAL    only in reference DEVC C2S-2                                 
    REAL    only in reference DEVC C6N-1                                 
    REAL    only in reference DEVC C6S-1                                 
    REAL    only in reference DEVC C6N-2                                 
    REAL    only in reference DEVC C6S-2                                 
    REAL    only in reference DEVC C10N-1                                
    REAL    only in reference DEVC C10S-1                                
    REAL    only in reference DEVC C10N-2                                
    REAL    only in reference DEVC C10S-2                                
    REAL    only in reference RAMP IRAMP                                 
    REAL    only in reference RAMP HRAMP                                 
    REAL    only in reference RAMP WOOD_K                                
    REAL    only in reference RAMP WOOD_CP                               
    REAL    only in reference RAMP H2O_CP                                
    REAL    only in reference RAMP H2O_K                                 
    REAL    only in reference RAMP CHAR_K                                
    REAL    only in reference RAMP CHAR_CP                               
    REAL    only in ours      MATL CERAMIC FIBRE                         
    REAL    only in ours      MATL AERATED CONCRETE                      
    REAL    only in ours      MATL BLOCK                                 
    REAL    only in ours      MATL SAND                                  
    REAL    only in ours      MATL WATER                                 
    REAL    only in ours      MATL WOOD                                  
    REAL    only in ours      SURF CRIB                                  
    REAL    only in ours      SURF IGNITER                               
    REAL    only in ours      OBST CRIB XB 0.5,1.5,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 0.5,1.5,2.3,3.3,0,0.8         
    REAL    only in ours      OBST CRIB XB 0.5,1.5,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 2.59,3.59,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 2.59,3.59,2.3,3.3,0,0.8       
    REAL    only in ours      OBST CRIB XB 2.59,3.59,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 4.68,5.68,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 4.68,5.68,2.3,3.3,0,0.8       
    REAL    only in ours      OBST CRIB XB 4.68,5.68,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 6.77,7.77,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 6.77,7.77,2.3,3.3,0,0.8       
    REAL    only in ours      OBST CRIB XB 6.77,7.77,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 8.86,9.86,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 8.86,9.86,2.3,3.3,0,0.8       
    REAL    only in ours      OBST CRIB XB 8.86,9.86,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 10.95,11.95,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 10.95,11.95,2.3,3.3,0,0.8     
    REAL    only in ours      OBST CRIB XB 10.95,11.95,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 13.04,14.04,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 13.04,14.04,2.3,3.3,0,0.8     
    REAL    only in ours      OBST CRIB XB 13.04,14.04,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 15.13,16.13,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 15.13,16.13,2.3,3.3,0,0.8     
    REAL    only in ours      OBST CRIB XB 15.13,16.13,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 17.22,18.22,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 17.22,18.22,2.3,3.3,0,0.8     
    REAL    only in ours      OBST CRIB XB 17.22,18.22,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 19.31,20.31,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 19.31,20.31,2.3,3.3,0,0.8     
    REAL    only in ours      OBST CRIB XB 19.31,20.31,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 21.4,22.4,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 21.4,22.4,2.3,3.3,0,0.8       
    REAL    only in ours      OBST CRIB XB 21.4,22.4,4.16667,5.16667,0,0.8 
    REAL    only in ours      VENT WALL MB XMIN                          
    REAL    only in ours      VENT WALL MB YMIN                          
    REAL    only in ours      VENT WALL MB YMAX                          
    REAL    only in ours      VENT ROOF MB ZMAX                          
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,0.433333,1.43333,0.8,0.8 
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,2.3,3.3,0.8,0.8    
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,4.16667,5.16667,0.8,0.8 
    REAL    only in ours      DEVC TC_L2_1                               
    REAL    only in ours      DEVC TC_L2_2                               
    REAL    only in ours      DEVC TC_L2_3                               
    REAL    only in ours      DEVC TC_L6_1                               
    REAL    only in ours      DEVC TC_L6_2                               
    REAL    only in ours      DEVC TC_L6_3                               
    REAL    only in ours      DEVC TC_L10_1                              
    REAL    only in ours      DEVC TC_L10_2                              
    REAL    only in ours      DEVC TC_L10_3                              
    REAL    only in ours      RAMP IGN_RAMP                              
    benign  ours only         REAC#1 WOOD GAS                            CO_YIELD=0.004
    benign  ours only         REAC#1 WOOD GAS                            EPUMO2=13100
    benign  ours only         REAC#1 WOOD GAS                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF ROOF                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF FLOOR                                 BACKING=VOID
    benign  ours only         SURF FLOOR                                 GEOMETRY=CARTESIAN
    benign  ours only         MATL CHAR                                  EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## BST_FRS_2.fds  -  302 real, 10 benign

    REAL    differs           TIME                                       T_END: ref=5400 ours=3600
    REAL    differs           MESH#1                                     ID: ref=MESH 1 ours=COMPARTMENT
    REAL    differs           MESH#1                                     IJK: ref=25,28,28 ours=114,28,14
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=0,2.5,0,2.8,0,2.8 ours=0,22.9,0,5.6,0,2.8
    REAL    only in reference MULT M1                                    
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT M2                                    
    REAL    differs           DUMP                                       DT_BNDF: ref=10 ours=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_RESTART=600
    REAL    differs           DUMP                                       DT_SLCF: ref=10 ours=0.1
    REAL    only in reference SPEC WOOD GAS                              
    REAL    ours only         REAC#1 WOOD GAS                            C=3.4
    REAL    reference only    REAC#1 WOOD GAS                            CRITICAL_FLAME_TEMPERATURE=1337
    REAL    ours only         REAC#1 WOOD GAS                            H=6.2
    REAL    reference only    REAC#1 WOOD GAS                            HEAT_OF_COMBUSTION=17500
    REAL    differs           REAC#1 WOOD GAS                            ID: ref=WOOD GAS ours=WOODGAS
    REAL    ours only         REAC#1 WOOD GAS                            O=2.5
    REAL    differs           REAC#1 WOOD GAS                            SOOT_YIELD: ref=0.01 ours=0.015
    REAL    only in reference MATL CWALLS                                
    REAL    only in reference MATL CSLABS                                
    REAL    only in reference MATL CERAMIC                               
    REAL    only in reference MATL FSAND                                 
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL CONCRETE                              
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 60 ours=GRAY
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC ours=CERAMIC FIBRE
    REAL    differs           SURF WALL                                  MATL_ID(2,1): ref=CWALLS ours=BLOCK
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.05,0.107 ours=0.05,0.215
    REAL    differs           SURF ROOF                                  COLOR: ref=GRAY 80 ours=GRAY
    REAL    differs           SURF ROOF                                  MATL_ID(1,1): ref=CERAMIC ours=CERAMIC FIBRE
    REAL    differs           SURF ROOF                                  MATL_ID(2,1): ref=CSLABS ours=AERATED CONCRETE
    REAL    differs           SURF ROOF                                  THICKNESS: ref=0.05,0.1 ours=0.05,0.2
    REAL    differs           SURF FLOOR                                 COLOR: ref=BROWN ours=BEIGE
    REAL    reference only    SURF FLOOR                                 DEFAULT=True
    REAL    differs           SURF FLOOR                                 MATL_ID(1,1): ref=FSAND ours=SAND
    REAL    reference only    SURF FLOOR                                 MATL_ID(2,1)=CONCRETE
    REAL    differs           SURF FLOOR                                 THICKNESS: ref=0.075,0.3 ours=0.125
    REAL    only in reference SURF I-FLANGE C                            
    REAL    only in reference SURF I-WEB C                               
    REAL    only in reference SURF FLANGE C                              
    REAL    only in reference SURF WEB C                                 
    REAL    only in reference SURF I-FLANGE B                            
    REAL    only in reference SURF I-WEB B                               
    REAL    only in reference SURF FLANGE B                              
    REAL    only in reference SURF WEB B                                 
    REAL    only in reference SURF IGNITOR                               
    REAL    only in reference SURF PINE_INIT                             
    REAL    only in reference SURF PINE                                  
    REAL    only in reference MATL PINE_INIT                             
    REAL    only in reference MATL MOISTURE_INIT                         
    REAL    only in reference MATL PINE                                  
    REAL    ours only         MATL CHAR                                  CONDUCTIVITY=0.1
    REAL    reference only    MATL CHAR                                  CONDUCTIVITY_RAMP=CHAR_K
    REAL    differs           MATL CHAR                                  DENSITY: ref=70.2 ours=100
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=CHAR_CP
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,0.5,0.9,0,0        
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,2.6,3,0,0          
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,4.5,4.9,0,0        
    REAL    only in reference VENT OPEN XB 23,23,0,5.6,2.8,5.6           
    REAL    only in reference VENT OPEN XB 25,25,0,5.6,0,5.6             
    REAL    only in reference VENT OPEN XB 23,25,0,5.6,5.6,5.6           
    REAL    only in reference VENT OPEN XB 23,25,0,0,0,5.6               
    REAL    only in reference VENT OPEN XB 23,25,5.6,5.6,0,5.6           
    REAL    only in reference VENT ROOF XB 0,23,0,5.6,2.8,2.8            
    REAL    only in reference VENT WALL XB 0,23,0,0,0,2.8                
    REAL    only in reference VENT WALL XB 0,23,5.6,5.6,0,2.8            
    REAL    only in reference VENT WALL XB 0,0,0,5.6,0,2.8               
    REAL    only in reference MULT C1                                    
    REAL    only in reference MULT C2                                    
    REAL    only in reference OBST PINE_INIT XB 1,2,0.4,0.5,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,0.4,1.4,0.1,0.2    
    REAL    only in reference OBST PINE_INIT XB 1,2,2.3,2.4,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,2.3,3.3,0.1,0.2    
    REAL    only in reference OBST PINE_INIT XB 1,2,4.2,4.3,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,4.2,5.2,0.1,0.2    
    REAL    only in reference OBST PINE XB 3,4,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 3,4,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 3,4,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,0.4,0.5,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,2.3,2.4,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,4.2,4.3,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 11,12,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 11,12,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 11,12,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST I-FLANGE C XB 3.4,3.6,1.8,2,1.8,2.8   
    REAL    only in reference OBST FLANGE C XB 3.4,3.6,4.6,4.8,1.8,2.8   
    REAL    only in reference OBST I-FLANGE C XB 11.4,11.6,0.8,1,1.8,2.8 
    REAL    only in reference OBST FLANGE C XB 11.4,11.6,3.6,3.8,1.8,2.8 
    REAL    only in reference OBST I-FLANGE C XB 19.4,19.6,1.8,2,1.8,2.8 
    REAL    only in reference OBST FLANGE C XB 19.4,19.6,4.6,4.8,1.8,2.8 
    REAL    only in reference OBST I-WEB B XB 2,3,0.8,1,2.5,2.8          
    REAL    only in reference OBST WEB B XB 2,3,3.6,3.8,2.5,2.8          
    REAL    only in reference OBST I-WEB B XB 11,12,1.8,2,2.5,2.8        
    REAL    only in reference OBST WEB B XB 11,12,4.6,4.8,2.5,2.8        
    REAL    only in reference OBST I-WEB B XB 19,20,0.8,1,2.5,2.8        
    REAL    only in reference OBST WEB B XB 19,20,3.6,3.8,2.5,2.8        
    REAL    only in reference SLCF PBY=2.8 QUANTITY=TEMPERATURE          
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC C02_AVE                               
    REAL    only in reference DEVC C06_AVE                               
    REAL    only in reference DEVC C10_AVE                               
    REAL    only in reference DEVC C2N_AVE                               
    REAL    only in reference DEVC C2S_AVE                               
    REAL    only in reference DEVC C6N_AVE                               
    REAL    only in reference DEVC C6S_AVE                               
    REAL    only in reference DEVC C10N_AVE                              
    REAL    only in reference DEVC C10S_AVE                              
    REAL    only in reference DEVC B2N                                   
    REAL    only in reference DEVC B2S                                   
    REAL    only in reference DEVC B6N                                   
    REAL    only in reference DEVC B6S                                   
    REAL    only in reference DEVC B10N                                  
    REAL    only in reference DEVC B10S                                  
    REAL    only in reference CTRL ROW02_TC_AVE                          
    REAL    only in reference CTRL ROW06_TC_AVE                          
    REAL    only in reference CTRL ROW10_TC_AVE                          
    REAL    only in reference CTRL ROW02_TC_SUM                          
    REAL    only in reference CTRL ROW06_TC_SUM                          
    REAL    only in reference CTRL ROW10_TC_SUM                          
    REAL    only in reference DEVC C2-1                                  
    REAL    only in reference DEVC C2-2                                  
    REAL    only in reference DEVC C2-3                                  
    REAL    only in reference DEVC C2-4                                  
    REAL    only in reference DEVC C2-5                                  
    REAL    only in reference DEVC C2-6                                  
    REAL    only in reference DEVC C2-7                                  
    REAL    only in reference DEVC C2-8                                  
    REAL    only in reference DEVC C2-9                                  
    REAL    only in reference DEVC C2-10                                 
    REAL    only in reference DEVC C2-11                                 
    REAL    only in reference DEVC C6-1                                  
    REAL    only in reference DEVC C6-2                                  
    REAL    only in reference DEVC C6-3                                  
    REAL    only in reference DEVC C6-4                                  
    REAL    only in reference DEVC C6-5                                  
    REAL    only in reference DEVC C6-6                                  
    REAL    only in reference DEVC C6-7                                  
    REAL    only in reference DEVC C6-8                                  
    REAL    only in reference DEVC C6-9                                  
    REAL    only in reference DEVC C6-10                                 
    REAL    only in reference DEVC C6-11                                 
    REAL    only in reference DEVC C10-1                                 
    REAL    only in reference DEVC C10-2                                 
    REAL    only in reference DEVC C10-3                                 
    REAL    only in reference DEVC C10-4                                 
    REAL    only in reference DEVC C10-5                                 
    REAL    only in reference DEVC C10-6                                 
    REAL    only in reference DEVC C10-7                                 
    REAL    only in reference DEVC C10-8                                 
    REAL    only in reference DEVC C10-9                                 
    REAL    only in reference DEVC C10-10                                
    REAL    only in reference DEVC C10-11                                
    REAL    only in reference CTRL C2N_TC_AVE                            
    REAL    only in reference CTRL C2S_TC_AVE                            
    REAL    only in reference CTRL C6N_TC_AVE                            
    REAL    only in reference CTRL C6S_TC_AVE                            
    REAL    only in reference CTRL C10N_TC_AVE                           
    REAL    only in reference CTRL C10S_TC_AVE                           
    REAL    only in reference CTRL C2N_TC_SUM                            
    REAL    only in reference CTRL C2S_TC_SUM                            
    REAL    only in reference CTRL C6N_TC_SUM                            
    REAL    only in reference CTRL C6S_TC_SUM                            
    REAL    only in reference CTRL C10N_TC_SUM                           
    REAL    only in reference CTRL C10S_TC_SUM                           
    REAL    only in reference DEVC C2N-1                                 
    REAL    only in reference DEVC C2S-1                                 
    REAL    only in reference DEVC C2N-2                                 
    REAL    only in reference DEVC C2S-2                                 
    REAL    only in reference DEVC C6N-1                                 
    REAL    only in reference DEVC C6S-1                                 
    REAL    only in reference DEVC C6N-2                                 
    REAL    only in reference DEVC C6S-2                                 
    REAL    only in reference DEVC C10N-1                                
    REAL    only in reference DEVC C10S-1                                
    REAL    only in reference DEVC C10N-2                                
    REAL    only in reference DEVC C10S-2                                
    REAL    only in reference RAMP IRAMP                                 
    REAL    only in reference RAMP HRAMP                                 
    REAL    only in reference RAMP WOOD_K                                
    REAL    only in reference RAMP WOOD_CP                               
    REAL    only in reference RAMP H2O_CP                                
    REAL    only in reference RAMP H2O_K                                 
    REAL    only in reference RAMP CHAR_K                                
    REAL    only in reference RAMP CHAR_CP                               
    REAL    only in ours      MATL CERAMIC FIBRE                         
    REAL    only in ours      MATL AERATED CONCRETE                      
    REAL    only in ours      MATL BLOCK                                 
    REAL    only in ours      MATL SAND                                  
    REAL    only in ours      MATL WATER                                 
    REAL    only in ours      MATL WOOD                                  
    REAL    only in ours      SURF CRIB                                  
    REAL    only in ours      SURF IGNITER                               
    REAL    only in ours      OBST CRIB XB 0.5,1.5,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 0.5,1.5,2.3,3.3,0,0.4         
    REAL    only in ours      OBST CRIB XB 0.5,1.5,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 2.59,3.59,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 2.59,3.59,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 2.59,3.59,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 4.68,5.68,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 4.68,5.68,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 4.68,5.68,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 6.77,7.77,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 6.77,7.77,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 6.77,7.77,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 8.86,9.86,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 8.86,9.86,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 8.86,9.86,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 10.95,11.95,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 10.95,11.95,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 10.95,11.95,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 13.04,14.04,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 13.04,14.04,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 13.04,14.04,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 15.13,16.13,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 15.13,16.13,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 15.13,16.13,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 17.22,18.22,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 17.22,18.22,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 17.22,18.22,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 19.31,20.31,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 19.31,20.31,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 19.31,20.31,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 21.4,22.4,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 21.4,22.4,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 21.4,22.4,4.16667,5.16667,0,0.4 
    REAL    only in ours      VENT WALL MB XMIN                          
    REAL    only in ours      VENT WALL MB YMIN                          
    REAL    only in ours      VENT WALL MB YMAX                          
    REAL    only in ours      VENT ROOF MB ZMAX                          
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,0.433333,1.43333,0.4,0.4 
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,2.3,3.3,0.4,0.4    
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,4.16667,5.16667,0.4,0.4 
    REAL    only in ours      DEVC TC_L2_1                               
    REAL    only in ours      DEVC TC_L2_2                               
    REAL    only in ours      DEVC TC_L2_3                               
    REAL    only in ours      DEVC TC_L6_1                               
    REAL    only in ours      DEVC TC_L6_2                               
    REAL    only in ours      DEVC TC_L6_3                               
    REAL    only in ours      DEVC TC_L10_1                              
    REAL    only in ours      DEVC TC_L10_2                              
    REAL    only in ours      DEVC TC_L10_3                              
    REAL    only in ours      RAMP IGN_RAMP                              
    benign  ours only         REAC#1 WOOD GAS                            CO_YIELD=0.004
    benign  ours only         REAC#1 WOOD GAS                            EPUMO2=13100
    benign  ours only         REAC#1 WOOD GAS                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF ROOF                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF FLOOR                                 BACKING=VOID
    benign  ours only         SURF FLOOR                                 GEOMETRY=CARTESIAN
    benign  ours only         MATL CHAR                                  EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## BST_FRS_3.fds  -  308 real, 10 benign

    REAL    differs           TIME                                       T_END: ref=8400 ours=3600
    REAL    differs           MESH#1                                     ID: ref=MESH 1 ours=COMPARTMENT
    REAL    differs           MESH#1                                     IJK: ref=25,28,28 ours=114,28,14
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=0,2.5,0,2.8,0,2.8 ours=0,22.9,0,5.6,0,2.8
    REAL    only in reference MULT M1                                    
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT M2                                    
    REAL    differs           DUMP                                       DT_BNDF: ref=10 ours=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_RESTART=600
    REAL    differs           DUMP                                       DT_SLCF: ref=10 ours=0.1
    REAL    only in reference SPEC WOOD GAS                              
    REAL    ours only         REAC#1 WOOD GAS                            C=3.4
    REAL    reference only    REAC#1 WOOD GAS                            CRITICAL_FLAME_TEMPERATURE=1337
    REAL    ours only         REAC#1 WOOD GAS                            H=6.2
    REAL    reference only    REAC#1 WOOD GAS                            HEAT_OF_COMBUSTION=17500
    REAL    differs           REAC#1 WOOD GAS                            ID: ref=WOOD GAS ours=WOODGAS
    REAL    ours only         REAC#1 WOOD GAS                            O=2.5
    REAL    differs           REAC#1 WOOD GAS                            SOOT_YIELD: ref=0.01 ours=0.015
    REAL    only in reference MATL CWALLS                                
    REAL    only in reference MATL CSLABS                                
    REAL    only in reference MATL CERAMIC                               
    REAL    only in reference MATL FSAND                                 
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL CONCRETE                              
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 60 ours=GRAY
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC ours=CERAMIC FIBRE
    REAL    differs           SURF WALL                                  MATL_ID(2,1): ref=CWALLS ours=BLOCK
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.05,0.107 ours=0.05,0.215
    REAL    differs           SURF ROOF                                  COLOR: ref=GRAY 80 ours=GRAY
    REAL    differs           SURF ROOF                                  MATL_ID(1,1): ref=CERAMIC ours=CERAMIC FIBRE
    REAL    differs           SURF ROOF                                  MATL_ID(2,1): ref=CSLABS ours=AERATED CONCRETE
    REAL    differs           SURF ROOF                                  THICKNESS: ref=0.05,0.1 ours=0.05,0.2
    REAL    differs           SURF FLOOR                                 COLOR: ref=BROWN ours=BEIGE
    REAL    reference only    SURF FLOOR                                 DEFAULT=True
    REAL    differs           SURF FLOOR                                 MATL_ID(1,1): ref=FSAND ours=SAND
    REAL    reference only    SURF FLOOR                                 MATL_ID(2,1)=CONCRETE
    REAL    differs           SURF FLOOR                                 THICKNESS: ref=0.075,0.3 ours=0.125
    REAL    only in reference SURF I-FLANGE C                            
    REAL    only in reference SURF I-WEB C                               
    REAL    only in reference SURF FLANGE C                              
    REAL    only in reference SURF WEB C                                 
    REAL    only in reference SURF I-FLANGE B                            
    REAL    only in reference SURF I-WEB B                               
    REAL    only in reference SURF FLANGE B                              
    REAL    only in reference SURF WEB B                                 
    REAL    only in reference SURF WALL2                                 
    REAL    only in reference SURF WALL2O                                
    REAL    only in reference SURF IGNITOR                               
    REAL    only in reference SURF PINE_INIT                             
    REAL    only in reference SURF PINE                                  
    REAL    only in reference MATL PINE_INIT                             
    REAL    only in reference MATL MOISTURE_INIT                         
    REAL    only in reference MATL PINE                                  
    REAL    ours only         MATL CHAR                                  CONDUCTIVITY=0.1
    REAL    reference only    MATL CHAR                                  CONDUCTIVITY_RAMP=CHAR_K
    REAL    differs           MATL CHAR                                  DENSITY: ref=70.2 ours=100
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=CHAR_CP
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,0.4,1.4,0,0        
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,2.3,3.3,0,0        
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,4.2,5.2,0,0        
    REAL    only in reference VENT OPEN XB 23,23,0,5.6,2.8,5.6           
    REAL    only in reference VENT OPEN XB 25,25,0,5.6,0,5.6             
    REAL    only in reference VENT OPEN XB 23,25,0,5.6,5.6,5.6           
    REAL    only in reference VENT OPEN XB 23,25,0,0,0,5.6               
    REAL    only in reference VENT OPEN XB 23,25,5.6,5.6,0,5.6           
    REAL    only in reference VENT ROOF XB 0,23,0,5.6,2.8,2.8            
    REAL    only in reference VENT WALL XB 0,23,0,0,0,2.8                
    REAL    only in reference VENT WALL XB 0,23,5.6,5.6,0,2.8            
    REAL    only in reference VENT WALL XB 0,0,0,5.6,0,2.8               
    REAL    only in reference OBST WALL2 XB 23.2,23.2,0,5.6,0,1.3        
    REAL    only in reference OBST WALL2 XB 22.7,23,0,5.6,0,1.3          
    REAL    only in reference MULT C1                                    
    REAL    only in reference MULT C2                                    
    REAL    only in reference OBST PINE_INIT XB 1,2,0.4,0.5,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,0.4,1.4,0.1,0.2    
    REAL    only in reference OBST PINE_INIT XB 1,2,2.3,2.4,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,2.3,3.3,0.1,0.2    
    REAL    only in reference OBST PINE_INIT XB 1,2,4.2,4.3,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,4.2,5.2,0.1,0.2    
    REAL    only in reference OBST PINE XB 3,4,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 3,4,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 3,4,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,0.4,0.5,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,2.3,2.4,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,4.2,4.3,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 11,12,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 11,12,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 11,12,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST I-FLANGE C XB 3.4,3.6,1.8,2,1.8,2.8   
    REAL    only in reference OBST FLANGE C XB 3.4,3.6,4.6,4.8,1.8,2.8   
    REAL    only in reference OBST I-FLANGE C XB 11.4,11.6,0.8,1,1.8,2.8 
    REAL    only in reference OBST FLANGE C XB 11.4,11.6,3.6,3.8,1.8,2.8 
    REAL    only in reference OBST I-FLANGE C XB 19.4,19.6,1.8,2,1.8,2.8 
    REAL    only in reference OBST FLANGE C XB 19.4,19.6,4.6,4.8,1.8,2.8 
    REAL    only in reference OBST I-WEB B XB 2,3,0.8,1,2.5,2.8          
    REAL    only in reference OBST WEB B XB 2,3,3.6,3.8,2.5,2.8          
    REAL    only in reference OBST I-WEB B XB 11,12,1.8,2,2.5,2.8        
    REAL    only in reference OBST WEB B XB 11,12,4.6,4.8,2.5,2.8        
    REAL    only in reference OBST I-WEB B XB 19,20,0.8,1,2.5,2.8        
    REAL    only in reference OBST WEB B XB 19,20,3.6,3.8,2.5,2.8        
    REAL    only in reference OBST I-FLANGE C XB 23,23.6,2.5,3.1,0,5.6   
    REAL    only in reference SLCF PBY=2.8 QUANTITY=TEMPERATURE          
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC C02_AVE                               
    REAL    only in reference DEVC C06_AVE                               
    REAL    only in reference DEVC C10_AVE                               
    REAL    only in reference DEVC C2N_AVE                               
    REAL    only in reference DEVC C2S_AVE                               
    REAL    only in reference DEVC C6N_AVE                               
    REAL    only in reference DEVC C6S_AVE                               
    REAL    only in reference DEVC C10N_AVE                              
    REAL    only in reference DEVC C10S_AVE                              
    REAL    only in reference DEVC B2N                                   
    REAL    only in reference DEVC B2S                                   
    REAL    only in reference DEVC B6N                                   
    REAL    only in reference DEVC B6S                                   
    REAL    only in reference DEVC B10N                                  
    REAL    only in reference DEVC B10S                                  
    REAL    only in reference CTRL ROW02_TC_AVE                          
    REAL    only in reference CTRL ROW06_TC_AVE                          
    REAL    only in reference CTRL ROW10_TC_AVE                          
    REAL    only in reference CTRL ROW02_TC_SUM                          
    REAL    only in reference CTRL ROW06_TC_SUM                          
    REAL    only in reference CTRL ROW10_TC_SUM                          
    REAL    only in reference DEVC C2-1                                  
    REAL    only in reference DEVC C2-2                                  
    REAL    only in reference DEVC C2-3                                  
    REAL    only in reference DEVC C2-4                                  
    REAL    only in reference DEVC C2-5                                  
    REAL    only in reference DEVC C2-6                                  
    REAL    only in reference DEVC C2-7                                  
    REAL    only in reference DEVC C2-8                                  
    REAL    only in reference DEVC C2-9                                  
    REAL    only in reference DEVC C2-10                                 
    REAL    only in reference DEVC C2-11                                 
    REAL    only in reference DEVC C6-1                                  
    REAL    only in reference DEVC C6-2                                  
    REAL    only in reference DEVC C6-3                                  
    REAL    only in reference DEVC C6-4                                  
    REAL    only in reference DEVC C6-5                                  
    REAL    only in reference DEVC C6-6                                  
    REAL    only in reference DEVC C6-7                                  
    REAL    only in reference DEVC C6-8                                  
    REAL    only in reference DEVC C6-9                                  
    REAL    only in reference DEVC C6-10                                 
    REAL    only in reference DEVC C6-11                                 
    REAL    only in reference DEVC C10-1                                 
    REAL    only in reference DEVC C10-2                                 
    REAL    only in reference DEVC C10-3                                 
    REAL    only in reference DEVC C10-4                                 
    REAL    only in reference DEVC C10-5                                 
    REAL    only in reference DEVC C10-6                                 
    REAL    only in reference DEVC C10-7                                 
    REAL    only in reference DEVC C10-8                                 
    REAL    only in reference DEVC C10-9                                 
    REAL    only in reference DEVC C10-10                                
    REAL    only in reference DEVC C10-11                                
    REAL    only in reference CTRL C2N_TC_AVE                            
    REAL    only in reference CTRL C2S_TC_AVE                            
    REAL    only in reference CTRL C6N_TC_AVE                            
    REAL    only in reference CTRL C6S_TC_AVE                            
    REAL    only in reference CTRL C10N_TC_AVE                           
    REAL    only in reference CTRL C10S_TC_AVE                           
    REAL    only in reference CTRL C2N_TC_SUM                            
    REAL    only in reference CTRL C2S_TC_SUM                            
    REAL    only in reference CTRL C6N_TC_SUM                            
    REAL    only in reference CTRL C6S_TC_SUM                            
    REAL    only in reference CTRL C10N_TC_SUM                           
    REAL    only in reference CTRL C10S_TC_SUM                           
    REAL    only in reference DEVC C2N-1                                 
    REAL    only in reference DEVC C2S-1                                 
    REAL    only in reference DEVC C2N-2                                 
    REAL    only in reference DEVC C2S-2                                 
    REAL    only in reference DEVC C6N-1                                 
    REAL    only in reference DEVC C6S-1                                 
    REAL    only in reference DEVC C6N-2                                 
    REAL    only in reference DEVC C6S-2                                 
    REAL    only in reference DEVC C10N-1                                
    REAL    only in reference DEVC C10S-1                                
    REAL    only in reference DEVC C10N-2                                
    REAL    only in reference DEVC C10S-2                                
    REAL    only in reference RAMP IRAMP                                 
    REAL    only in reference RAMP HRAMP                                 
    REAL    only in reference RAMP WOOD_K                                
    REAL    only in reference RAMP WOOD_CP                               
    REAL    only in reference RAMP H2O_CP                                
    REAL    only in reference RAMP H2O_K                                 
    REAL    only in reference RAMP CHAR_K                                
    REAL    only in reference RAMP CHAR_CP                               
    REAL    only in ours      MATL CERAMIC FIBRE                         
    REAL    only in ours      MATL AERATED CONCRETE                      
    REAL    only in ours      MATL BLOCK                                 
    REAL    only in ours      MATL SAND                                  
    REAL    only in ours      MATL WATER                                 
    REAL    only in ours      MATL WOOD                                  
    REAL    only in ours      SURF CRIB                                  
    REAL    only in ours      SURF IGNITER                               
    REAL    only in ours      OBST CRIB XB 0.5,1.5,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 0.5,1.5,2.3,3.3,0,0.4         
    REAL    only in ours      OBST CRIB XB 0.5,1.5,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 2.59,3.59,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 2.59,3.59,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 2.59,3.59,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 4.68,5.68,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 4.68,5.68,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 4.68,5.68,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 6.77,7.77,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 6.77,7.77,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 6.77,7.77,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 8.86,9.86,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 8.86,9.86,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 8.86,9.86,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 10.95,11.95,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 10.95,11.95,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 10.95,11.95,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 13.04,14.04,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 13.04,14.04,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 13.04,14.04,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 15.13,16.13,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 15.13,16.13,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 15.13,16.13,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 17.22,18.22,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 17.22,18.22,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 17.22,18.22,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 19.31,20.31,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 19.31,20.31,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 19.31,20.31,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 21.4,22.4,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 21.4,22.4,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 21.4,22.4,4.16667,5.16667,0,0.4 
    REAL    only in ours      VENT WALL MB XMIN                          
    REAL    only in ours      VENT WALL MB YMIN                          
    REAL    only in ours      VENT WALL MB YMAX                          
    REAL    only in ours      VENT ROOF MB ZMAX                          
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 22.9,22.9,0,5.6,0,1.4         
    REAL    only in ours      VENT WALL XB 22.9,22.9,0,5.6,1.4,2.8       
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,0.433333,1.43333,0.4,0.4 
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,2.3,3.3,0.4,0.4    
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,4.16667,5.16667,0.4,0.4 
    REAL    only in ours      DEVC TC_L2_1                               
    REAL    only in ours      DEVC TC_L2_2                               
    REAL    only in ours      DEVC TC_L2_3                               
    REAL    only in ours      DEVC TC_L6_1                               
    REAL    only in ours      DEVC TC_L6_2                               
    REAL    only in ours      DEVC TC_L6_3                               
    REAL    only in ours      DEVC TC_L10_1                              
    REAL    only in ours      DEVC TC_L10_2                              
    REAL    only in ours      DEVC TC_L10_3                              
    REAL    only in ours      RAMP IGN_RAMP                              
    benign  ours only         REAC#1 WOOD GAS                            CO_YIELD=0.004
    benign  ours only         REAC#1 WOOD GAS                            EPUMO2=13100
    benign  ours only         REAC#1 WOOD GAS                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF ROOF                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF FLOOR                                 BACKING=VOID
    benign  ours only         SURF FLOOR                                 GEOMETRY=CARTESIAN
    benign  ours only         MATL CHAR                                  EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## BST_FRS_4.fds  -  307 real, 10 benign

    REAL    differs           TIME                                       T_END: ref=12000 ours=3600
    REAL    differs           MESH#1                                     ID: ref=MESH 1 ours=COMPARTMENT
    REAL    differs           MESH#1                                     IJK: ref=25,28,28 ours=114,28,14
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=0,2.5,0,2.8,0,2.8 ours=0,22.9,0,5.6,0,2.8
    REAL    only in reference MULT M1                                    
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT M2                                    
    REAL    differs           DUMP                                       DT_BNDF: ref=10 ours=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_RESTART=600
    REAL    differs           DUMP                                       DT_SLCF: ref=10 ours=0.1
    REAL    only in reference SPEC WOOD GAS                              
    REAL    ours only         REAC#1 WOOD GAS                            C=3.4
    REAL    reference only    REAC#1 WOOD GAS                            CRITICAL_FLAME_TEMPERATURE=1337
    REAL    ours only         REAC#1 WOOD GAS                            H=6.2
    REAL    reference only    REAC#1 WOOD GAS                            HEAT_OF_COMBUSTION=17500
    REAL    differs           REAC#1 WOOD GAS                            ID: ref=WOOD GAS ours=WOODGAS
    REAL    ours only         REAC#1 WOOD GAS                            O=2.5
    REAL    differs           REAC#1 WOOD GAS                            SOOT_YIELD: ref=0.01 ours=0.015
    REAL    only in reference MATL CWALLS                                
    REAL    only in reference MATL CSLABS                                
    REAL    only in reference MATL CERAMIC                               
    REAL    only in reference MATL FSAND                                 
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL CONCRETE                              
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 60 ours=GRAY
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC ours=CERAMIC FIBRE
    REAL    differs           SURF WALL                                  MATL_ID(2,1): ref=CWALLS ours=BLOCK
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.05,0.107 ours=0.05,0.215
    REAL    differs           SURF ROOF                                  COLOR: ref=GRAY 80 ours=GRAY
    REAL    differs           SURF ROOF                                  MATL_ID(1,1): ref=CERAMIC ours=CERAMIC FIBRE
    REAL    differs           SURF ROOF                                  MATL_ID(2,1): ref=CSLABS ours=AERATED CONCRETE
    REAL    differs           SURF ROOF                                  THICKNESS: ref=0.05,0.1 ours=0.05,0.2
    REAL    differs           SURF FLOOR                                 COLOR: ref=BROWN ours=BEIGE
    REAL    reference only    SURF FLOOR                                 DEFAULT=True
    REAL    differs           SURF FLOOR                                 MATL_ID(1,1): ref=FSAND ours=SAND
    REAL    reference only    SURF FLOOR                                 MATL_ID(2,1)=CONCRETE
    REAL    differs           SURF FLOOR                                 THICKNESS: ref=0.075,0.3 ours=0.125
    REAL    only in reference SURF I-FLANGE C                            
    REAL    only in reference SURF I-WEB C                               
    REAL    only in reference SURF FLANGE C                              
    REAL    only in reference SURF WEB C                                 
    REAL    only in reference SURF I-FLANGE B                            
    REAL    only in reference SURF I-WEB B                               
    REAL    only in reference SURF FLANGE B                              
    REAL    only in reference SURF WEB B                                 
    REAL    only in reference SURF WALL2                                 
    REAL    only in reference SURF WALL2O                                
    REAL    only in reference SURF IGNITOR                               
    REAL    only in reference SURF PINE_INIT                             
    REAL    only in reference SURF PINE                                  
    REAL    only in reference MATL PINE_INIT                             
    REAL    only in reference MATL MOISTURE_INIT                         
    REAL    only in reference MATL PINE                                  
    REAL    ours only         MATL CHAR                                  CONDUCTIVITY=0.1
    REAL    reference only    MATL CHAR                                  CONDUCTIVITY_RAMP=CHAR_K
    REAL    differs           MATL CHAR                                  DENSITY: ref=70.2 ours=100
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=CHAR_CP
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,0.4,1.4,0,0        
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,2.3,3.3,0,0        
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,4.2,5.2,0,0        
    REAL    only in reference VENT OPEN XB 23,23,0,5.6,2.8,5.6           
    REAL    only in reference VENT OPEN XB 25,25,0,5.6,0,5.6             
    REAL    only in reference VENT OPEN XB 23,25,0,5.6,5.6,5.6           
    REAL    only in reference VENT OPEN XB 23,25,0,0,0,5.6               
    REAL    only in reference VENT OPEN XB 23,25,5.6,5.6,0,5.6           
    REAL    only in reference VENT ROOF XB 0,23,0,5.6,2.8,2.8            
    REAL    only in reference VENT WALL XB 0,23,0,0,0,2.8                
    REAL    only in reference VENT WALL XB 0,23,5.6,5.6,0,2.8            
    REAL    only in reference VENT WALL XB 0,0,0,5.6,0,2.8               
    REAL    only in reference OBST WALL2 XB 22.7,23,0,5.6,0,1.3          
    REAL    only in reference MULT C1                                    
    REAL    only in reference MULT C2                                    
    REAL    only in reference OBST PINE_INIT XB 1,2,0.4,0.5,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,0.4,1.4,0.1,0.2    
    REAL    only in reference OBST PINE_INIT XB 1,2,2.3,2.4,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,2.3,3.3,0.1,0.2    
    REAL    only in reference OBST PINE_INIT XB 1,2,4.2,4.3,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,4.2,5.2,0.1,0.2    
    REAL    only in reference OBST PINE XB 3,4,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 3,4,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 3,4,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,0.4,0.5,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,2.3,2.4,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,4.2,4.3,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 11,12,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 11,12,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 11,12,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST I-FLANGE C XB 3.4,3.6,1.8,2,1.8,2.8   
    REAL    only in reference OBST FLANGE C XB 3.4,3.6,4.6,4.8,1.8,2.8   
    REAL    only in reference OBST I-FLANGE C XB 11.4,11.6,0.8,1,1.8,2.8 
    REAL    only in reference OBST FLANGE C XB 11.4,11.6,3.6,3.8,1.8,2.8 
    REAL    only in reference OBST I-FLANGE C XB 19.4,19.6,1.8,2,1.8,2.8 
    REAL    only in reference OBST FLANGE C XB 19.4,19.6,4.6,4.8,1.8,2.8 
    REAL    only in reference OBST I-WEB B XB 2,3,0.8,1,2.5,2.8          
    REAL    only in reference OBST WEB B XB 2,3,3.6,3.8,2.5,2.8          
    REAL    only in reference OBST I-WEB B XB 11,12,1.8,2,2.5,2.8        
    REAL    only in reference OBST WEB B XB 11,12,4.6,4.8,2.5,2.8        
    REAL    only in reference OBST I-WEB B XB 19,20,0.8,1,2.5,2.8        
    REAL    only in reference OBST WEB B XB 19,20,3.6,3.8,2.5,2.8        
    REAL    only in reference OBST I-FLANGE C XB 23,23.6,2.5,3.1,0,5.6   
    REAL    only in reference SLCF PBY=2.8 QUANTITY=TEMPERATURE          
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC C02_AVE                               
    REAL    only in reference DEVC C06_AVE                               
    REAL    only in reference DEVC C10_AVE                               
    REAL    only in reference DEVC C2N_AVE                               
    REAL    only in reference DEVC C2S_AVE                               
    REAL    only in reference DEVC C6N_AVE                               
    REAL    only in reference DEVC C6S_AVE                               
    REAL    only in reference DEVC C10N_AVE                              
    REAL    only in reference DEVC C10S_AVE                              
    REAL    only in reference DEVC B2N                                   
    REAL    only in reference DEVC B2S                                   
    REAL    only in reference DEVC B6N                                   
    REAL    only in reference DEVC B6S                                   
    REAL    only in reference DEVC B10N                                  
    REAL    only in reference DEVC B10S                                  
    REAL    only in reference CTRL ROW02_TC_AVE                          
    REAL    only in reference CTRL ROW06_TC_AVE                          
    REAL    only in reference CTRL ROW10_TC_AVE                          
    REAL    only in reference CTRL ROW02_TC_SUM                          
    REAL    only in reference CTRL ROW06_TC_SUM                          
    REAL    only in reference CTRL ROW10_TC_SUM                          
    REAL    only in reference DEVC C2-1                                  
    REAL    only in reference DEVC C2-2                                  
    REAL    only in reference DEVC C2-3                                  
    REAL    only in reference DEVC C2-4                                  
    REAL    only in reference DEVC C2-5                                  
    REAL    only in reference DEVC C2-6                                  
    REAL    only in reference DEVC C2-7                                  
    REAL    only in reference DEVC C2-8                                  
    REAL    only in reference DEVC C2-9                                  
    REAL    only in reference DEVC C2-10                                 
    REAL    only in reference DEVC C2-11                                 
    REAL    only in reference DEVC C6-1                                  
    REAL    only in reference DEVC C6-2                                  
    REAL    only in reference DEVC C6-3                                  
    REAL    only in reference DEVC C6-4                                  
    REAL    only in reference DEVC C6-5                                  
    REAL    only in reference DEVC C6-6                                  
    REAL    only in reference DEVC C6-7                                  
    REAL    only in reference DEVC C6-8                                  
    REAL    only in reference DEVC C6-9                                  
    REAL    only in reference DEVC C6-10                                 
    REAL    only in reference DEVC C6-11                                 
    REAL    only in reference DEVC C10-1                                 
    REAL    only in reference DEVC C10-2                                 
    REAL    only in reference DEVC C10-3                                 
    REAL    only in reference DEVC C10-4                                 
    REAL    only in reference DEVC C10-5                                 
    REAL    only in reference DEVC C10-6                                 
    REAL    only in reference DEVC C10-7                                 
    REAL    only in reference DEVC C10-8                                 
    REAL    only in reference DEVC C10-9                                 
    REAL    only in reference DEVC C10-10                                
    REAL    only in reference DEVC C10-11                                
    REAL    only in reference CTRL C2N_TC_AVE                            
    REAL    only in reference CTRL C2S_TC_AVE                            
    REAL    only in reference CTRL C6N_TC_AVE                            
    REAL    only in reference CTRL C6S_TC_AVE                            
    REAL    only in reference CTRL C10N_TC_AVE                           
    REAL    only in reference CTRL C10S_TC_AVE                           
    REAL    only in reference CTRL C2N_TC_SUM                            
    REAL    only in reference CTRL C2S_TC_SUM                            
    REAL    only in reference CTRL C6N_TC_SUM                            
    REAL    only in reference CTRL C6S_TC_SUM                            
    REAL    only in reference CTRL C10N_TC_SUM                           
    REAL    only in reference CTRL C10S_TC_SUM                           
    REAL    only in reference DEVC C2N-1                                 
    REAL    only in reference DEVC C2S-1                                 
    REAL    only in reference DEVC C2N-2                                 
    REAL    only in reference DEVC C2S-2                                 
    REAL    only in reference DEVC C6N-1                                 
    REAL    only in reference DEVC C6S-1                                 
    REAL    only in reference DEVC C6N-2                                 
    REAL    only in reference DEVC C6S-2                                 
    REAL    only in reference DEVC C10N-1                                
    REAL    only in reference DEVC C10S-1                                
    REAL    only in reference DEVC C10N-2                                
    REAL    only in reference DEVC C10S-2                                
    REAL    only in reference RAMP IRAMP                                 
    REAL    only in reference RAMP HRAMP                                 
    REAL    only in reference RAMP WOOD_K                                
    REAL    only in reference RAMP WOOD_CP                               
    REAL    only in reference RAMP H2O_CP                                
    REAL    only in reference RAMP H2O_K                                 
    REAL    only in reference RAMP CHAR_K                                
    REAL    only in reference RAMP CHAR_CP                               
    REAL    only in ours      MATL CERAMIC FIBRE                         
    REAL    only in ours      MATL AERATED CONCRETE                      
    REAL    only in ours      MATL BLOCK                                 
    REAL    only in ours      MATL SAND                                  
    REAL    only in ours      MATL WATER                                 
    REAL    only in ours      MATL WOOD                                  
    REAL    only in ours      SURF CRIB                                  
    REAL    only in ours      SURF IGNITER                               
    REAL    only in ours      OBST CRIB XB 0.5,1.5,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 0.5,1.5,2.3,3.3,0,0.8         
    REAL    only in ours      OBST CRIB XB 0.5,1.5,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 2.59,3.59,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 2.59,3.59,2.3,3.3,0,0.8       
    REAL    only in ours      OBST CRIB XB 2.59,3.59,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 4.68,5.68,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 4.68,5.68,2.3,3.3,0,0.8       
    REAL    only in ours      OBST CRIB XB 4.68,5.68,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 6.77,7.77,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 6.77,7.77,2.3,3.3,0,0.8       
    REAL    only in ours      OBST CRIB XB 6.77,7.77,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 8.86,9.86,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 8.86,9.86,2.3,3.3,0,0.8       
    REAL    only in ours      OBST CRIB XB 8.86,9.86,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 10.95,11.95,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 10.95,11.95,2.3,3.3,0,0.8     
    REAL    only in ours      OBST CRIB XB 10.95,11.95,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 13.04,14.04,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 13.04,14.04,2.3,3.3,0,0.8     
    REAL    only in ours      OBST CRIB XB 13.04,14.04,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 15.13,16.13,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 15.13,16.13,2.3,3.3,0,0.8     
    REAL    only in ours      OBST CRIB XB 15.13,16.13,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 17.22,18.22,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 17.22,18.22,2.3,3.3,0,0.8     
    REAL    only in ours      OBST CRIB XB 17.22,18.22,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 19.31,20.31,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 19.31,20.31,2.3,3.3,0,0.8     
    REAL    only in ours      OBST CRIB XB 19.31,20.31,4.16667,5.16667,0,0.8 
    REAL    only in ours      OBST CRIB XB 21.4,22.4,0.433333,1.43333,0,0.8 
    REAL    only in ours      OBST CRIB XB 21.4,22.4,2.3,3.3,0,0.8       
    REAL    only in ours      OBST CRIB XB 21.4,22.4,4.16667,5.16667,0,0.8 
    REAL    only in ours      VENT WALL MB XMIN                          
    REAL    only in ours      VENT WALL MB YMIN                          
    REAL    only in ours      VENT WALL MB YMAX                          
    REAL    only in ours      VENT ROOF MB ZMAX                          
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 22.9,22.9,0,5.6,0,1.4         
    REAL    only in ours      VENT WALL XB 22.9,22.9,0,5.6,1.4,2.8       
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,0.433333,1.43333,0.8,0.8 
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,2.3,3.3,0.8,0.8    
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,4.16667,5.16667,0.8,0.8 
    REAL    only in ours      DEVC TC_L2_1                               
    REAL    only in ours      DEVC TC_L2_2                               
    REAL    only in ours      DEVC TC_L2_3                               
    REAL    only in ours      DEVC TC_L6_1                               
    REAL    only in ours      DEVC TC_L6_2                               
    REAL    only in ours      DEVC TC_L6_3                               
    REAL    only in ours      DEVC TC_L10_1                              
    REAL    only in ours      DEVC TC_L10_2                              
    REAL    only in ours      DEVC TC_L10_3                              
    REAL    only in ours      RAMP IGN_RAMP                              
    benign  ours only         REAC#1 WOOD GAS                            CO_YIELD=0.004
    benign  ours only         REAC#1 WOOD GAS                            EPUMO2=13100
    benign  ours only         REAC#1 WOOD GAS                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF ROOF                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF FLOOR                                 BACKING=VOID
    benign  ours only         SURF FLOOR                                 GEOMETRY=CARTESIAN
    benign  ours only         MATL CHAR                                  EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## BST_FRS_5.fds  -  308 real, 10 benign

    REAL    differs           TIME                                       T_END: ref=9600 ours=3600
    REAL    differs           MESH#1                                     ID: ref=MESH 1 ours=COMPARTMENT
    REAL    differs           MESH#1                                     IJK: ref=25,28,28 ours=114,28,14
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=0,2.5,0,2.8,0,2.8 ours=0,22.9,0,5.6,0,2.8
    REAL    only in reference MULT M1                                    
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT M2                                    
    REAL    differs           DUMP                                       DT_BNDF: ref=10 ours=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_RESTART=600
    REAL    differs           DUMP                                       DT_SLCF: ref=10 ours=0.1
    REAL    only in reference SPEC WOOD GAS                              
    REAL    ours only         REAC#1 WOOD GAS                            C=3.4
    REAL    reference only    REAC#1 WOOD GAS                            CRITICAL_FLAME_TEMPERATURE=1337
    REAL    ours only         REAC#1 WOOD GAS                            H=6.2
    REAL    reference only    REAC#1 WOOD GAS                            HEAT_OF_COMBUSTION=17500
    REAL    differs           REAC#1 WOOD GAS                            ID: ref=WOOD GAS ours=WOODGAS
    REAL    ours only         REAC#1 WOOD GAS                            O=2.5
    REAL    differs           REAC#1 WOOD GAS                            SOOT_YIELD: ref=0.01 ours=0.015
    REAL    only in reference MATL CWALLS                                
    REAL    only in reference MATL CSLABS                                
    REAL    only in reference MATL CERAMIC                               
    REAL    only in reference MATL FSAND                                 
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL CONCRETE                              
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 60 ours=GRAY
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC ours=CERAMIC FIBRE
    REAL    differs           SURF WALL                                  MATL_ID(2,1): ref=CWALLS ours=BLOCK
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.05,0.107 ours=0.05,0.215
    REAL    differs           SURF ROOF                                  COLOR: ref=GRAY 80 ours=GRAY
    REAL    differs           SURF ROOF                                  MATL_ID(1,1): ref=CERAMIC ours=CERAMIC FIBRE
    REAL    differs           SURF ROOF                                  MATL_ID(2,1): ref=CSLABS ours=AERATED CONCRETE
    REAL    differs           SURF ROOF                                  THICKNESS: ref=0.05,0.1 ours=0.05,0.2
    REAL    differs           SURF FLOOR                                 COLOR: ref=BROWN ours=BEIGE
    REAL    reference only    SURF FLOOR                                 DEFAULT=True
    REAL    differs           SURF FLOOR                                 MATL_ID(1,1): ref=FSAND ours=SAND
    REAL    reference only    SURF FLOOR                                 MATL_ID(2,1)=CONCRETE
    REAL    differs           SURF FLOOR                                 THICKNESS: ref=0.075,0.3 ours=0.125
    REAL    only in reference SURF I-FLANGE C                            
    REAL    only in reference SURF I-WEB C                               
    REAL    only in reference SURF FLANGE C                              
    REAL    only in reference SURF WEB C                                 
    REAL    only in reference SURF I-FLANGE B                            
    REAL    only in reference SURF I-WEB B                               
    REAL    only in reference SURF FLANGE B                              
    REAL    only in reference SURF WEB B                                 
    REAL    only in reference SURF WALL2                                 
    REAL    only in reference SURF WALL2O                                
    REAL    only in reference SURF IGNITOR                               
    REAL    only in reference SURF PINE_INIT                             
    REAL    only in reference SURF PINE                                  
    REAL    only in reference MATL PINE_INIT                             
    REAL    only in reference MATL MOISTURE_INIT                         
    REAL    only in reference MATL PINE                                  
    REAL    ours only         MATL CHAR                                  CONDUCTIVITY=0.1
    REAL    reference only    MATL CHAR                                  CONDUCTIVITY_RAMP=CHAR_K
    REAL    differs           MATL CHAR                                  DENSITY: ref=70.2 ours=100
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=CHAR_CP
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,0.4,1.4,0,0        
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,2.3,3.3,0,0        
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,4.2,5.2,0,0        
    REAL    only in reference VENT OPEN XB 23,23,0,5.6,2.8,5.6           
    REAL    only in reference VENT OPEN XB 25,25,0,5.6,0,5.6             
    REAL    only in reference VENT OPEN XB 23,25,0,5.6,5.6,5.6           
    REAL    only in reference VENT OPEN XB 23,25,0,0,0,5.6               
    REAL    only in reference VENT OPEN XB 23,25,5.6,5.6,0,5.6           
    REAL    only in reference VENT ROOF XB 0,23,0,5.6,2.8,2.8            
    REAL    only in reference VENT WALL XB 0,23,0,0,0,2.8                
    REAL    only in reference VENT WALL XB 0,23,5.6,5.6,0,2.8            
    REAL    only in reference VENT WALL XB 0,0,0,5.6,0,2.8               
    REAL    only in reference OBST WALL2 XB 22.7,23,0,5.6,0,2.8          
    REAL    only in reference HOLE  XB 22.6,23.1,1.5,4.1,1.1,2.8         
    REAL    only in reference MULT C1                                    
    REAL    only in reference MULT C2                                    
    REAL    only in reference OBST PINE_INIT XB 1,2,0.4,0.5,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,0.4,1.4,0.1,0.2    
    REAL    only in reference OBST PINE_INIT XB 1,2,2.3,2.4,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,2.3,3.3,0.1,0.2    
    REAL    only in reference OBST PINE_INIT XB 1,2,4.2,4.3,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,4.2,5.2,0.1,0.2    
    REAL    only in reference OBST PINE XB 3,4,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 3,4,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 3,4,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,0.4,0.5,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,2.3,2.4,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,4.2,4.3,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 11,12,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 11,12,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 11,12,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST I-FLANGE C XB 3.4,3.6,1.8,2,1.8,2.8   
    REAL    only in reference OBST FLANGE C XB 3.4,3.6,4.6,4.8,1.8,2.8   
    REAL    only in reference OBST I-FLANGE C XB 11.4,11.6,0.8,1,1.8,2.8 
    REAL    only in reference OBST FLANGE C XB 11.4,11.6,3.6,3.8,1.8,2.8 
    REAL    only in reference OBST I-FLANGE C XB 19.4,19.6,1.8,2,1.8,2.8 
    REAL    only in reference OBST FLANGE C XB 19.4,19.6,4.6,4.8,1.8,2.8 
    REAL    only in reference OBST I-WEB B XB 2,3,0.8,1,2.5,2.8          
    REAL    only in reference OBST WEB B XB 2,3,3.6,3.8,2.5,2.8          
    REAL    only in reference OBST I-WEB B XB 11,12,1.8,2,2.5,2.8        
    REAL    only in reference OBST WEB B XB 11,12,4.6,4.8,2.5,2.8        
    REAL    only in reference OBST I-WEB B XB 19,20,0.8,1,2.5,2.8        
    REAL    only in reference OBST WEB B XB 19,20,3.6,3.8,2.5,2.8        
    REAL    only in reference OBST I-FLANGE C XB 23,23.6,2.5,3.1,0,5.6   
    REAL    only in reference SLCF PBY=2.8 QUANTITY=TEMPERATURE          
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC C02_AVE                               
    REAL    only in reference DEVC C06_AVE                               
    REAL    only in reference DEVC C10_AVE                               
    REAL    only in reference DEVC C2N_AVE                               
    REAL    only in reference DEVC C2S_AVE                               
    REAL    only in reference DEVC C6N_AVE                               
    REAL    only in reference DEVC C6S_AVE                               
    REAL    only in reference DEVC C10N_AVE                              
    REAL    only in reference DEVC C10S_AVE                              
    REAL    only in reference DEVC B2N                                   
    REAL    only in reference DEVC B2S                                   
    REAL    only in reference DEVC B6N                                   
    REAL    only in reference DEVC B6S                                   
    REAL    only in reference DEVC B10N                                  
    REAL    only in reference DEVC B10S                                  
    REAL    only in reference CTRL ROW02_TC_AVE                          
    REAL    only in reference CTRL ROW06_TC_AVE                          
    REAL    only in reference CTRL ROW10_TC_AVE                          
    REAL    only in reference CTRL ROW02_TC_SUM                          
    REAL    only in reference CTRL ROW06_TC_SUM                          
    REAL    only in reference CTRL ROW10_TC_SUM                          
    REAL    only in reference DEVC C2-1                                  
    REAL    only in reference DEVC C2-2                                  
    REAL    only in reference DEVC C2-3                                  
    REAL    only in reference DEVC C2-4                                  
    REAL    only in reference DEVC C2-5                                  
    REAL    only in reference DEVC C2-6                                  
    REAL    only in reference DEVC C2-7                                  
    REAL    only in reference DEVC C2-8                                  
    REAL    only in reference DEVC C2-9                                  
    REAL    only in reference DEVC C2-10                                 
    REAL    only in reference DEVC C2-11                                 
    REAL    only in reference DEVC C6-1                                  
    REAL    only in reference DEVC C6-2                                  
    REAL    only in reference DEVC C6-3                                  
    REAL    only in reference DEVC C6-4                                  
    REAL    only in reference DEVC C6-5                                  
    REAL    only in reference DEVC C6-6                                  
    REAL    only in reference DEVC C6-7                                  
    REAL    only in reference DEVC C6-8                                  
    REAL    only in reference DEVC C6-9                                  
    REAL    only in reference DEVC C6-10                                 
    REAL    only in reference DEVC C6-11                                 
    REAL    only in reference DEVC C10-1                                 
    REAL    only in reference DEVC C10-2                                 
    REAL    only in reference DEVC C10-3                                 
    REAL    only in reference DEVC C10-4                                 
    REAL    only in reference DEVC C10-5                                 
    REAL    only in reference DEVC C10-6                                 
    REAL    only in reference DEVC C10-7                                 
    REAL    only in reference DEVC C10-8                                 
    REAL    only in reference DEVC C10-9                                 
    REAL    only in reference DEVC C10-10                                
    REAL    only in reference DEVC C10-11                                
    REAL    only in reference CTRL C2N_TC_AVE                            
    REAL    only in reference CTRL C2S_TC_AVE                            
    REAL    only in reference CTRL C6N_TC_AVE                            
    REAL    only in reference CTRL C6S_TC_AVE                            
    REAL    only in reference CTRL C10N_TC_AVE                           
    REAL    only in reference CTRL C10S_TC_AVE                           
    REAL    only in reference CTRL C2N_TC_SUM                            
    REAL    only in reference CTRL C2S_TC_SUM                            
    REAL    only in reference CTRL C6N_TC_SUM                            
    REAL    only in reference CTRL C6S_TC_SUM                            
    REAL    only in reference CTRL C10N_TC_SUM                           
    REAL    only in reference CTRL C10S_TC_SUM                           
    REAL    only in reference DEVC C2N-1                                 
    REAL    only in reference DEVC C2S-1                                 
    REAL    only in reference DEVC C2N-2                                 
    REAL    only in reference DEVC C2S-2                                 
    REAL    only in reference DEVC C6N-1                                 
    REAL    only in reference DEVC C6S-1                                 
    REAL    only in reference DEVC C6N-2                                 
    REAL    only in reference DEVC C6S-2                                 
    REAL    only in reference DEVC C10N-1                                
    REAL    only in reference DEVC C10S-1                                
    REAL    only in reference DEVC C10N-2                                
    REAL    only in reference DEVC C10S-2                                
    REAL    only in reference RAMP IRAMP                                 
    REAL    only in reference RAMP HRAMP                                 
    REAL    only in reference RAMP WOOD_K                                
    REAL    only in reference RAMP WOOD_CP                               
    REAL    only in reference RAMP H2O_CP                                
    REAL    only in reference RAMP H2O_K                                 
    REAL    only in reference RAMP CHAR_K                                
    REAL    only in reference RAMP CHAR_CP                               
    REAL    only in ours      MATL CERAMIC FIBRE                         
    REAL    only in ours      MATL AERATED CONCRETE                      
    REAL    only in ours      MATL BLOCK                                 
    REAL    only in ours      MATL SAND                                  
    REAL    only in ours      MATL WATER                                 
    REAL    only in ours      MATL WOOD                                  
    REAL    only in ours      SURF CRIB                                  
    REAL    only in ours      SURF IGNITER                               
    REAL    only in ours      OBST CRIB XB 0.5,1.5,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 0.5,1.5,2.3,3.3,0,0.4         
    REAL    only in ours      OBST CRIB XB 0.5,1.5,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 2.59,3.59,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 2.59,3.59,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 2.59,3.59,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 4.68,5.68,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 4.68,5.68,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 4.68,5.68,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 6.77,7.77,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 6.77,7.77,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 6.77,7.77,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 8.86,9.86,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 8.86,9.86,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 8.86,9.86,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 10.95,11.95,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 10.95,11.95,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 10.95,11.95,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 13.04,14.04,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 13.04,14.04,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 13.04,14.04,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 15.13,16.13,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 15.13,16.13,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 15.13,16.13,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 17.22,18.22,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 17.22,18.22,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 17.22,18.22,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 19.31,20.31,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 19.31,20.31,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 19.31,20.31,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 21.4,22.4,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 21.4,22.4,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 21.4,22.4,4.16667,5.16667,0,0.4 
    REAL    only in ours      VENT WALL MB XMIN                          
    REAL    only in ours      VENT WALL MB YMIN                          
    REAL    only in ours      VENT WALL MB YMAX                          
    REAL    only in ours      VENT ROOF MB ZMAX                          
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 22.9,22.9,0,5.6,0,0.7         
    REAL    only in ours      VENT WALL XB 22.9,22.9,0,5.6,0.7,2.8       
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,0.433333,1.43333,0.4,0.4 
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,2.3,3.3,0.4,0.4    
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,4.16667,5.16667,0.4,0.4 
    REAL    only in ours      DEVC TC_L2_1                               
    REAL    only in ours      DEVC TC_L2_2                               
    REAL    only in ours      DEVC TC_L2_3                               
    REAL    only in ours      DEVC TC_L6_1                               
    REAL    only in ours      DEVC TC_L6_2                               
    REAL    only in ours      DEVC TC_L6_3                               
    REAL    only in ours      DEVC TC_L10_1                              
    REAL    only in ours      DEVC TC_L10_2                              
    REAL    only in ours      DEVC TC_L10_3                              
    REAL    only in ours      RAMP IGN_RAMP                              
    benign  ours only         REAC#1 WOOD GAS                            CO_YIELD=0.004
    benign  ours only         REAC#1 WOOD GAS                            EPUMO2=13100
    benign  ours only         REAC#1 WOOD GAS                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF ROOF                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF FLOOR                                 BACKING=VOID
    benign  ours only         SURF FLOOR                                 GEOMETRY=CARTESIAN
    benign  ours only         MATL CHAR                                  EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## BST_FRS_6.fds  -  310 real, 10 benign

    REAL    differs           TIME                                       T_END: ref=27000 ours=3600
    REAL    differs           MESH#1                                     ID: ref=MESH1 ours=COMPARTMENT
    REAL    differs           MESH#1                                     IJK: ref=22,28,28 ours=114,28,14
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=0,2.2,0,2.8,0,2.8 ours=0,22.9,0,5.6,0,2.8
    REAL    only in reference MULT M1                                    
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT M2                                    
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MULT M4                                    
    REAL    differs           DUMP                                       DT_BNDF: ref=10 ours=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    reference only    DUMP                                       DT_RESTART=600
    REAL    differs           DUMP                                       DT_SLCF: ref=10 ours=0.1
    REAL    only in reference SPEC WOOD GAS                              
    REAL    ours only         REAC#1 WOOD GAS                            C=3.4
    REAL    reference only    REAC#1 WOOD GAS                            CRITICAL_FLAME_TEMPERATURE=1337
    REAL    ours only         REAC#1 WOOD GAS                            H=6.2
    REAL    reference only    REAC#1 WOOD GAS                            HEAT_OF_COMBUSTION=17500
    REAL    differs           REAC#1 WOOD GAS                            ID: ref=WOOD GAS ours=WOODGAS
    REAL    ours only         REAC#1 WOOD GAS                            O=2.5
    REAL    differs           REAC#1 WOOD GAS                            SOOT_YIELD: ref=0.01 ours=0.015
    REAL    only in reference MATL CWALLS                                
    REAL    only in reference MATL CSLABS                                
    REAL    only in reference MATL CERAMIC                               
    REAL    only in reference MATL FSAND                                 
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference MATL AIR                                   
    REAL    only in reference MATL CONCRETE                              
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 60 ours=GRAY
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC ours=CERAMIC FIBRE
    REAL    differs           SURF WALL                                  MATL_ID(2,1): ref=CWALLS ours=BLOCK
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.05,0.107 ours=0.05,0.215
    REAL    differs           SURF ROOF                                  COLOR: ref=GRAY 80 ours=GRAY
    REAL    differs           SURF ROOF                                  MATL_ID(1,1): ref=CERAMIC ours=CERAMIC FIBRE
    REAL    differs           SURF ROOF                                  MATL_ID(2,1): ref=CSLABS ours=AERATED CONCRETE
    REAL    differs           SURF ROOF                                  THICKNESS: ref=0.05,0.1 ours=0.05,0.2
    REAL    differs           SURF FLOOR                                 COLOR: ref=BROWN ours=BEIGE
    REAL    reference only    SURF FLOOR                                 DEFAULT=True
    REAL    differs           SURF FLOOR                                 MATL_ID(1,1): ref=FSAND ours=SAND
    REAL    reference only    SURF FLOOR                                 MATL_ID(2,1)=CONCRETE
    REAL    differs           SURF FLOOR                                 THICKNESS: ref=0.075,0.3 ours=0.125
    REAL    only in reference SURF I-FLANGE C                            
    REAL    only in reference SURF I-WEB C                               
    REAL    only in reference SURF FLANGE C                              
    REAL    only in reference SURF WEB C                                 
    REAL    only in reference SURF I-FLANGE B                            
    REAL    only in reference SURF I-WEB B                               
    REAL    only in reference SURF FLANGE B                              
    REAL    only in reference SURF WEB B                                 
    REAL    only in reference SURF WALL2                                 
    REAL    only in reference SURF WALL2O                                
    REAL    only in reference SURF IGNITOR                               
    REAL    only in reference SURF PINE_INIT                             
    REAL    only in reference SURF PINE                                  
    REAL    only in reference MATL PINE_INIT                             
    REAL    only in reference MATL MOISTURE_INIT                         
    REAL    only in reference MATL PINE                                  
    REAL    ours only         MATL CHAR                                  CONDUCTIVITY=0.1
    REAL    reference only    MATL CHAR                                  CONDUCTIVITY_RAMP=CHAR_K
    REAL    differs           MATL CHAR                                  DENSITY: ref=70.2 ours=100
    REAL    reference only    MATL CHAR                                  SPECIFIC_HEAT_RAMP=CHAR_CP
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,0.4,1.4,0,0        
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,2.3,3.3,0,0        
    REAL    only in reference VENT IGNITOR XB 1.4,1.7,4.2,5.2,0,0        
    REAL    only in reference VENT OPEN XB 23,23,0,5.6,2.8,5.6           
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN XB 23,25,0,5.6,5.6,5.6           
    REAL    only in reference VENT OPEN XB 23,25,0,0,0,5.6               
    REAL    only in reference VENT OPEN XB 23,25,5.6,5.6,0,5.6           
    REAL    only in reference VENT ROOF XB 0,23,0,5.6,2.8,2.8            
    REAL    only in reference VENT WALL XB 0,23,0,0,0,2.8                
    REAL    only in reference VENT WALL XB 0,23,5.6,5.6,0,2.8            
    REAL    only in reference VENT WALL XB 0,0,0,5.6,0,2.8               
    REAL    only in reference OBST WALL2 XB 22.7,23,0,5.6,0,2.4          
    REAL    only in reference MULT C1                                    
    REAL    only in reference MULT C2                                    
    REAL    only in reference OBST PINE_INIT XB 1,2,0.4,0.5,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,0.4,1.4,0.1,0.2    
    REAL    only in reference OBST PINE_INIT XB 1,2,2.3,2.4,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,2.3,3.3,0.1,0.2    
    REAL    only in reference OBST PINE_INIT XB 1,2,4.2,4.3,0,0.1        
    REAL    only in reference OBST PINE_INIT XB 1,1.1,4.2,5.2,0.1,0.2    
    REAL    only in reference OBST PINE XB 3,4,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 3,4,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 3,4,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 3,3.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 5,6,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 5,5.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,0.4,0.5,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,2.3,2.4,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 7,8,4.2,4.3,0,0.1             
    REAL    only in reference OBST PINE XB 7,7.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,0.4,0.5,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,0.4,1.4,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,2.3,2.4,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,2.3,3.3,0.1,0.2         
    REAL    only in reference OBST PINE XB 9,10,4.2,4.3,0,0.1            
    REAL    only in reference OBST PINE XB 9,9.1,4.2,5.2,0.1,0.2         
    REAL    only in reference OBST PINE XB 11,12,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 11,12,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 11,12,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 11,11.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 13,14,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 13,13.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 15,16,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 15,15.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 17,18,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 17,17.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 19,20,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 19,19.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,0.4,0.5,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,0.4,1.4,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,2.3,2.4,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,2.3,3.3,0.1,0.2       
    REAL    only in reference OBST PINE XB 21,22,4.2,4.3,0,0.1           
    REAL    only in reference OBST PINE XB 21,21.1,4.2,5.2,0.1,0.2       
    REAL    only in reference OBST I-FLANGE C XB 3.4,3.6,1.8,2,1.8,2.8   
    REAL    only in reference OBST FLANGE C XB 3.4,3.6,4.6,4.8,1.8,2.8   
    REAL    only in reference OBST I-FLANGE C XB 11.4,11.6,0.8,1,1.8,2.8 
    REAL    only in reference OBST FLANGE C XB 11.4,11.6,3.6,3.8,1.8,2.8 
    REAL    only in reference OBST I-FLANGE C XB 19.4,19.6,1.8,2,1.8,2.8 
    REAL    only in reference OBST FLANGE C XB 19.4,19.6,4.6,4.8,1.8,2.8 
    REAL    only in reference OBST I-WEB B XB 2,3,0.8,1,2.5,2.8          
    REAL    only in reference OBST WEB B XB 2,3,3.6,3.8,2.5,2.8          
    REAL    only in reference OBST I-WEB B XB 11,12,1.8,2,2.5,2.8        
    REAL    only in reference OBST WEB B XB 11,12,4.6,4.8,2.5,2.8        
    REAL    only in reference OBST I-WEB B XB 19,20,0.8,1,2.5,2.8        
    REAL    only in reference OBST WEB B XB 19,20,3.6,3.8,2.5,2.8        
    REAL    only in reference OBST I-FLANGE C XB 23,23.6,2.5,3.1,0,5.6   
    REAL    only in reference SLCF PBY=2.8 QUANTITY=TEMPERATURE          
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC C02_AVE                               
    REAL    only in reference DEVC C06_AVE                               
    REAL    only in reference DEVC C10_AVE                               
    REAL    only in reference DEVC C2N_AVE                               
    REAL    only in reference DEVC C2S_AVE                               
    REAL    only in reference DEVC C6N_AVE                               
    REAL    only in reference DEVC C6S_AVE                               
    REAL    only in reference DEVC C10N_AVE                              
    REAL    only in reference DEVC C10S_AVE                              
    REAL    only in reference DEVC B2N                                   
    REAL    only in reference DEVC B2S                                   
    REAL    only in reference DEVC B6N                                   
    REAL    only in reference DEVC B6S                                   
    REAL    only in reference DEVC B10N                                  
    REAL    only in reference DEVC B10S                                  
    REAL    only in reference CTRL ROW02_TC_AVE                          
    REAL    only in reference CTRL ROW06_TC_AVE                          
    REAL    only in reference CTRL ROW10_TC_AVE                          
    REAL    only in reference CTRL ROW02_TC_SUM                          
    REAL    only in reference CTRL ROW06_TC_SUM                          
    REAL    only in reference CTRL ROW10_TC_SUM                          
    REAL    only in reference DEVC C2-1                                  
    REAL    only in reference DEVC C2-2                                  
    REAL    only in reference DEVC C2-3                                  
    REAL    only in reference DEVC C2-4                                  
    REAL    only in reference DEVC C2-5                                  
    REAL    only in reference DEVC C2-6                                  
    REAL    only in reference DEVC C2-7                                  
    REAL    only in reference DEVC C2-8                                  
    REAL    only in reference DEVC C2-9                                  
    REAL    only in reference DEVC C2-10                                 
    REAL    only in reference DEVC C2-11                                 
    REAL    only in reference DEVC C6-1                                  
    REAL    only in reference DEVC C6-2                                  
    REAL    only in reference DEVC C6-3                                  
    REAL    only in reference DEVC C6-4                                  
    REAL    only in reference DEVC C6-5                                  
    REAL    only in reference DEVC C6-6                                  
    REAL    only in reference DEVC C6-7                                  
    REAL    only in reference DEVC C6-8                                  
    REAL    only in reference DEVC C6-9                                  
    REAL    only in reference DEVC C6-10                                 
    REAL    only in reference DEVC C6-11                                 
    REAL    only in reference DEVC C10-1                                 
    REAL    only in reference DEVC C10-2                                 
    REAL    only in reference DEVC C10-3                                 
    REAL    only in reference DEVC C10-4                                 
    REAL    only in reference DEVC C10-5                                 
    REAL    only in reference DEVC C10-6                                 
    REAL    only in reference DEVC C10-7                                 
    REAL    only in reference DEVC C10-8                                 
    REAL    only in reference DEVC C10-9                                 
    REAL    only in reference DEVC C10-10                                
    REAL    only in reference DEVC C10-11                                
    REAL    only in reference CTRL C2N_TC_AVE                            
    REAL    only in reference CTRL C2S_TC_AVE                            
    REAL    only in reference CTRL C6N_TC_AVE                            
    REAL    only in reference CTRL C6S_TC_AVE                            
    REAL    only in reference CTRL C10N_TC_AVE                           
    REAL    only in reference CTRL C10S_TC_AVE                           
    REAL    only in reference CTRL C2N_TC_SUM                            
    REAL    only in reference CTRL C2S_TC_SUM                            
    REAL    only in reference CTRL C6N_TC_SUM                            
    REAL    only in reference CTRL C6S_TC_SUM                            
    REAL    only in reference CTRL C10N_TC_SUM                           
    REAL    only in reference CTRL C10S_TC_SUM                           
    REAL    only in reference DEVC C2N-1                                 
    REAL    only in reference DEVC C2S-1                                 
    REAL    only in reference DEVC C2N-2                                 
    REAL    only in reference DEVC C2S-2                                 
    REAL    only in reference DEVC C6N-1                                 
    REAL    only in reference DEVC C6S-1                                 
    REAL    only in reference DEVC C6N-2                                 
    REAL    only in reference DEVC C6S-2                                 
    REAL    only in reference DEVC C10N-1                                
    REAL    only in reference DEVC C10S-1                                
    REAL    only in reference DEVC C10N-2                                
    REAL    only in reference DEVC C10S-2                                
    REAL    only in reference RAMP IRAMP                                 
    REAL    only in reference RAMP HRAMP                                 
    REAL    only in reference RAMP WOOD_K                                
    REAL    only in reference RAMP WOOD_CP                               
    REAL    only in reference RAMP H2O_CP                                
    REAL    only in reference RAMP H2O_K                                 
    REAL    only in reference RAMP CHAR_K                                
    REAL    only in reference RAMP CHAR_CP                               
    REAL    only in ours      MATL CERAMIC FIBRE                         
    REAL    only in ours      MATL AERATED CONCRETE                      
    REAL    only in ours      MATL BLOCK                                 
    REAL    only in ours      MATL SAND                                  
    REAL    only in ours      MATL WATER                                 
    REAL    only in ours      MATL WOOD                                  
    REAL    only in ours      SURF CRIB                                  
    REAL    only in ours      SURF IGNITER                               
    REAL    only in ours      OBST CRIB XB 0.5,1.5,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 0.5,1.5,2.3,3.3,0,0.4         
    REAL    only in ours      OBST CRIB XB 0.5,1.5,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 2.59,3.59,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 2.59,3.59,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 2.59,3.59,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 4.68,5.68,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 4.68,5.68,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 4.68,5.68,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 6.77,7.77,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 6.77,7.77,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 6.77,7.77,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 8.86,9.86,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 8.86,9.86,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 8.86,9.86,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 10.95,11.95,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 10.95,11.95,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 10.95,11.95,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 13.04,14.04,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 13.04,14.04,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 13.04,14.04,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 15.13,16.13,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 15.13,16.13,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 15.13,16.13,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 17.22,18.22,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 17.22,18.22,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 17.22,18.22,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 19.31,20.31,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 19.31,20.31,2.3,3.3,0,0.4     
    REAL    only in ours      OBST CRIB XB 19.31,20.31,4.16667,5.16667,0,0.4 
    REAL    only in ours      OBST CRIB XB 21.4,22.4,0.433333,1.43333,0,0.4 
    REAL    only in ours      OBST CRIB XB 21.4,22.4,2.3,3.3,0,0.4       
    REAL    only in ours      OBST CRIB XB 21.4,22.4,4.16667,5.16667,0,0.4 
    REAL    only in ours      VENT WALL MB XMIN                          
    REAL    only in ours      VENT WALL MB YMIN                          
    REAL    only in ours      VENT WALL MB YMAX                          
    REAL    only in ours      VENT ROOF MB ZMAX                          
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 22.9,22.9,0,5.6,0,0.35        
    REAL    only in ours      VENT WALL XB 22.9,22.9,0,5.6,0.35,2.8      
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,0.433333,1.43333,0.4,0.4 
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,2.3,3.3,0.4,0.4    
    REAL    only in ours      VENT IGNITER XB 0.5,1.5,4.16667,5.16667,0.4,0.4 
    REAL    only in ours      DEVC TC_L2_1                               
    REAL    only in ours      DEVC TC_L2_2                               
    REAL    only in ours      DEVC TC_L2_3                               
    REAL    only in ours      DEVC TC_L6_1                               
    REAL    only in ours      DEVC TC_L6_2                               
    REAL    only in ours      DEVC TC_L6_3                               
    REAL    only in ours      DEVC TC_L10_1                              
    REAL    only in ours      DEVC TC_L10_2                              
    REAL    only in ours      DEVC TC_L10_3                              
    REAL    only in ours      RAMP IGN_RAMP                              
    benign  ours only         REAC#1 WOOD GAS                            CO_YIELD=0.004
    benign  ours only         REAC#1 WOOD GAS                            EPUMO2=13100
    benign  ours only         REAC#1 WOOD GAS                            RADIATIVE_FRACTION=0.35
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF ROOF                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF FLOOR                                 BACKING=VOID
    benign  ours only         SURF FLOOR                                 GEOMETRY=CARTESIAN
    benign  ours only         MATL CHAR                                  EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       
