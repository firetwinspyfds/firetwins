# Frankman_Vegetation: FireTwins-generated vs firemodels/fds Validation input files

## frankman.fds  -  70 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=20,11,7 ours=20,12,16
    REAL    differs           MESH#1                                     XB: ref=0,0.6,-0.165,0.165,-0.105,0.105 ours=0,1,-0.3,0.3,0,0.8
    REAL    differs           TIME                                       T_END: ref=100 ours=300
    REAL    only in reference SURF BURNER                                
    REAL    only in reference VENT BURNER MB XMIN                        
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference SURF SM EX                                 
    REAL    only in reference SURF LG EX                                 
    REAL    differs           SURF PINE                                  LENGTH: ref=0.05 ours=0.1
    REAL    only in reference PART SMALL EXCELSIOR                       
    REAL    only in reference PART LARGE EXCELSIOR                       
    REAL    only in reference PART POND. PINE                            
    REAL    only in reference INIT SM EX 15                              
    REAL    only in reference INIT SM EX 25                              
    REAL    only in reference INIT SM EX 35                              
    REAL    only in reference INIT SM EX 45                              
    REAL    only in reference INIT LG EX 15                              
    REAL    only in reference INIT LG EX 25                              
    REAL    only in reference INIT LG EX 35                              
    REAL    only in reference INIT LG EX 45                              
    REAL    only in reference INIT PINE 15                               
    REAL    only in reference INIT PINE 25                               
    REAL    only in reference INIT PINE 35                               
    REAL    only in reference INIT PINE 45                               
    REAL    only in reference DEVC SMEX15                                
    REAL    only in reference DEVC SMEX25                                
    REAL    only in reference DEVC SMEX35                                
    REAL    only in reference DEVC SMEX45                                
    REAL    only in reference DEVC LGEX15                                
    REAL    only in reference DEVC LGEX25                                
    REAL    only in reference DEVC LGEX35                                
    REAL    only in reference DEVC LGEX45                                
    REAL    only in reference DEVC PINE15                                
    REAL    only in reference DEVC PINE25                                
    REAL    only in reference DEVC PINE35                                
    REAL    only in reference DEVC PINE45                                
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=VELOCITY 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF PLATE                                 
    REAL    only in ours      SURF SMALL_EXCELSIOR                       
    REAL    only in ours      SURF LARGE_EXCELSIOR                       
    REAL    only in ours      OBST PLATE XB 0,0.02,-0.115,0.115,0.525,0.675 
    REAL    only in ours      INIT SMALL_EXCELSIOR_15                    
    REAL    only in ours      INIT SMALL_EXCELSIOR_25                    
    REAL    only in ours      INIT SMALL_EXCELSIOR_35                    
    REAL    only in ours      INIT SMALL_EXCELSIOR_45                    
    REAL    only in ours      INIT LARGE_EXCELSIOR_15                    
    REAL    only in ours      INIT LARGE_EXCELSIOR_25                    
    REAL    only in ours      INIT LARGE_EXCELSIOR_35                    
    REAL    only in ours      INIT LARGE_EXCELSIOR_45                    
    REAL    only in ours      INIT PINE_15                               
    REAL    only in ours      INIT PINE_25                               
    REAL    only in ours      INIT PINE_35                               
    REAL    only in ours      INIT PINE_45                               
    REAL    only in ours      PART SMALL_EXCELSIOR                       
    REAL    only in ours      PART LARGE_EXCELSIOR                       
    REAL    only in ours      PART PINE                                  
    REAL    only in ours      DEVC TMP_SMALL_EXCELSIOR_15                
    REAL    only in ours      DEVC TMP_SMALL_EXCELSIOR_25                
    REAL    only in ours      DEVC TMP_SMALL_EXCELSIOR_35                
    REAL    only in ours      DEVC TMP_SMALL_EXCELSIOR_45                
    REAL    only in ours      DEVC TMP_LARGE_EXCELSIOR_15                
    REAL    only in ours      DEVC TMP_LARGE_EXCELSIOR_25                
    REAL    only in ours      DEVC TMP_LARGE_EXCELSIOR_35                
    REAL    only in ours      DEVC TMP_LARGE_EXCELSIOR_45                
    REAL    only in ours      DEVC TMP_PINE_15                           
    REAL    only in ours      DEVC TMP_PINE_25                           
    REAL    only in ours      DEVC TMP_PINE_35                           
    REAL    only in ours      DEVC TMP_PINE_45                           
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         SURF PINE                                  BACKING=VOID
    benign  ours only         SURF PINE                                  COLOR=BROWN
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       
