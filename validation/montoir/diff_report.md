# Montoir_LNG_Fires: FireTwins-generated vs firemodels/fds Validation input files

## Montoir01.fds  -  285 real, 14 benign

    REAL    differs           TIME                                       T_END: ref=60 ours=190
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    reference only    DUMP                                       DT_HRR=5
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=100,80,40
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-25,25,-25,25,0,50 ours=-100,150,-100,100,0,100
    REAL    only in reference MULT MESH                                  
    REAL    ours only         WIND#1                                     DIRECTION=59
    REAL    differs           WIND#1                                     RAMP_DIRECTION_T: ref=DIRECTION ours=WDIR
    REAL    differs           WIND#1                                     RAMP_SPEED_T: ref=SPEED ours=WSPD
    REAL    differs           WIND#1                                     SPEED: ref=1 ours=2.5
    REAL    only in reference VENT BURNER XB -20,20,-20,20,0,0           
    REAL    only in reference SURF BURNER                                
    REAL    only in reference DEVC HF_P1_0                               
    REAL    only in reference DEVC HF_P2_0                               
    REAL    only in reference DEVC HF_P1_33                              
    REAL    only in reference DEVC HF_P2_33                              
    REAL    only in reference DEVC HF_P1_61                              
    REAL    only in reference DEVC HF_P2_61                              
    REAL    only in reference DEVC HF_P1_90                              
    REAL    only in reference DEVC HF_P2_90                              
    REAL    only in reference DEVC HF_P1_120                             
    REAL    only in reference DEVC HF_P2_120                             
    REAL    only in reference DEVC HF_P1_225                             
    REAL    only in reference DEVC HF_P2_225                             
    REAL    only in reference DEVC HF_P1_270                             
    REAL    only in reference DEVC HF_P2_270                             
    REAL    only in reference DEVC HF_P1_315                             
    REAL    only in reference DEVC HF_P2_315                             
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC X_MAX                                 
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL X2                                    
    REAL    only in reference CTRL Y2                                    
    REAL    only in reference CTRL D2                                    
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/50                                  
    REAL    only in reference CTRL TILT_RAD                              
    REAL    only in reference CTRL TILT_DEG                              
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L_F                                   
    REAL    only in reference DEVC L_F_P1                                
    REAL    only in reference DEVC L_F_P2                                
    REAL    only in reference DEVC TILT_P1                               
    REAL    only in reference DEVC TILT_P2                               
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL R+DELTA                               
    REAL    only in reference CTRL 2R+DELTA                              
    REAL    only in reference CTRL RATIO                                 
    REAL    only in reference CTRL RATIO_MAX                             
    REAL    only in reference DEVC DRAG_P1                               
    REAL    only in reference DEVC DRAG_P2                               
    REAL    only in reference SURF PAN                                   
    REAL    only in reference OBST PAN XB 17.5,17.75,-1.25001,1.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 17.25,17.5,1.24999,3.50001,0,0.50001 
    REAL    only in reference OBST PAN XB 17.25,17.5,-3.50001,-1.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 17,17.25,3.49999,4.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 17,17.25,-4.25001,-3.49999,0,0.50001 
    REAL    only in reference OBST PAN XB 16.75,17,4.49999,5.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 16.75,17.25,4.24999,4.50001,0,0.50001 
    REAL    only in reference OBST PAN XB 16.75,17.25,-4.50001,-4.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 16.75,17,-5.25001,-4.49999,0,0.50001 
    REAL    only in reference OBST PAN XB 16.5,16.75,5.24999,6.00001,0,0.50001 
    REAL    only in reference OBST PAN XB 16.5,16.75,-6.00001,-5.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 16.25,16.5,5.99999,6.75001,0,0.50001 
    REAL    only in reference OBST PAN XB 16.25,16.5,-6.75001,-5.99999,0,0.50001 
    REAL    only in reference OBST PAN XB 16,16.25,6.74999,7.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 16,16.25,-7.25001,-6.74999,0,0.50001 
    REAL    only in reference OBST PAN XB 15.75,16,7.24999,7.75001,0,0.50001 
    REAL    only in reference OBST PAN XB 15.75,16,-7.75001,-7.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 15.5,15.75,7.74999,8.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 15.5,15.75,-8.25001,-7.74999,0,0.50001 
    REAL    only in reference OBST PAN XB 15.25,15.5,8.24999,8.75001,0,0.50001 
    REAL    only in reference OBST PAN XB 15.25,15.5,-8.75001,-8.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 15,15.25,8.74999,9.00001,0,0.50001 
    REAL    only in reference OBST PAN XB 15,15.25,-9.00001,-8.74999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.75,15,9.24999,9.50001,0,0.50001 
    REAL    only in reference OBST PAN XB 14.75,15.25,8.99999,9.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 14.75,15.25,-9.25001,-8.99999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.75,15,-9.50001,-9.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.5,14.75,9.74999,10,0,0.50001 
    REAL    only in reference OBST PAN XB 14.5,15,9.49999,9.75001,0,0.50001 
    REAL    only in reference OBST PAN XB 14.5,15,-9.75001,-9.49999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.5,14.75,-10,-9.74999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.25,14.5,9.99999,10.25,0,0.50001 
    REAL    only in reference OBST PAN XB 14.25,14.5,-10.25,-9.99999,0,0.50001 
    REAL    only in reference OBST PAN XB 14,14.25,10.25,10.5,0,0.50001  
    REAL    only in reference OBST PAN XB 14,14.25,-10.5,-10.25,0,0.50001 
    REAL    only in reference OBST PAN XB 13.75,14.25,10.5,10.75,0,0.50001 
    REAL    only in reference OBST PAN XB 13.75,14.25,-10.75,-10.5,0,0.50001 
    REAL    only in reference OBST PAN XB 13.5,13.75,11,11.25,0,0.50001  
    REAL    only in reference OBST PAN XB 13.5,14,10.75,11,0,0.50001     
    REAL    only in reference OBST PAN XB 13.5,14,-11,-10.75,0,0.50001   
    REAL    only in reference OBST PAN XB 13.5,13.75,-11.25,-11,0,0.50001 
    REAL    only in reference OBST PAN XB 13.25,13.5,11.25,11.5,0,0.50001 
    REAL    only in reference OBST PAN XB 13.25,13.5,-11.5,-11.25,0,0.50001 
    REAL    only in reference OBST PAN XB 13,13.25,11.5,11.75,0,0.50001  
    REAL    only in reference OBST PAN XB 13,13.25,-11.75,-11.5,0,0.50001 
    REAL    only in reference OBST PAN XB 12.75,13,11.75,12,0,0.50001    
    REAL    only in reference OBST PAN XB 12.75,13,-12,-11.75,0,0.50001  
    REAL    only in reference OBST PAN XB 12.5,13,12,12.25,0,0.50001     
    REAL    only in reference OBST PAN XB 12.5,13,-12.25,-12,0,0.50001   
    REAL    only in reference OBST PAN XB 12.25,12.75,12.25,12.5,0,0.50001 
    REAL    only in reference OBST PAN XB 12.25,12.75,-12.5,-12.25,0,0.50001 
    REAL    only in reference OBST PAN XB 12,12.5,12.5,12.75,0,0.50001   
    REAL    only in reference OBST PAN XB 12,12.5,-12.75,-12.5,0,0.50001 
    REAL    only in reference OBST PAN XB 11.75,12.25,12.75,13,0,0.50001 
    REAL    only in reference OBST PAN XB 11.75,12.25,-13,-12.75,0,0.50001 
    REAL    only in reference OBST PAN XB 11.5,11.75,13,13.25,0,0.50001  
    REAL    only in reference OBST PAN XB 11.5,11.75,-13.25,-13,0,0.50001 
    REAL    only in reference OBST PAN XB 11.25,11.5,13.25,13.5,0,0.50001 
    REAL    only in reference OBST PAN XB 11.25,11.5,-13.5,-13.25,0,0.50001 
    REAL    only in reference OBST PAN XB 10.75,11.25,13.5,13.75,0,0.50001 
    REAL    only in reference OBST PAN XB 10.75,11.25,-13.75,-13.5,0,0.50001 
    REAL    only in reference OBST PAN XB 10.5,11,13.75,14,0,0.50001     
    REAL    only in reference OBST PAN XB 10.5,11,-14,-13.75,0,0.50001   
    REAL    only in reference OBST PAN XB 10.25,10.75,14,14.25,0,0.50001 
    REAL    only in reference OBST PAN XB 10.25,10.75,-14.25,-14,0,0.50001 
    REAL    only in reference OBST PAN XB 9.99999,10.25,14.25,14.5,0,0.50001 
    REAL    only in reference OBST PAN XB 9.99999,10.25,-14.5,-14.25,0,0.50001 
    REAL    only in reference OBST PAN XB 9.49999,10,14.5,14.75,0,0.50001 
    REAL    only in reference OBST PAN XB 9.49999,10,-14.75,-14.5,0,0.50001 
    REAL    only in reference OBST PAN XB 8.99999,9.75001,14.75,15,0,0.50001 
    REAL    only in reference OBST PAN XB 8.99999,9.75001,-15,-14.75,0,0.50001 
    REAL    only in reference OBST PAN XB 8.74999,9.25001,15,15.25,0,0.50001 
    REAL    only in reference OBST PAN XB 8.74999,9.25001,-15.25,-15,0,0.50001 
    REAL    only in reference OBST PAN XB 8.24999,8.75001,15.25,15.5,0,0.50001 
    REAL    only in reference OBST PAN XB 8.24999,8.75001,-15.5,-15.25,0,0.50001 
    REAL    only in reference OBST PAN XB 7.74999,8.25001,15.5,15.75,0,0.50001 
    REAL    only in reference OBST PAN XB 7.74999,8.25001,-15.75,-15.5,0,0.50001 
    REAL    only in reference OBST PAN XB 7.24999,7.75001,15.75,16,0,0.50001 
    REAL    only in reference OBST PAN XB 7.24999,7.75001,-16,-15.75,0,0.50001 
    REAL    only in reference OBST PAN XB 6.74999,7.25001,16,16.25,0,0.50001 
    REAL    only in reference OBST PAN XB 6.74999,7.25001,-16.25,-16,0,0.50001 
    REAL    only in reference OBST PAN XB 5.99999,6.75001,16.25,16.5,0,0.50001 
    REAL    only in reference OBST PAN XB 5.99999,6.75001,-16.5,-16.25,0,0.50001 
    REAL    only in reference OBST PAN XB 5.24999,6.00001,16.5,16.75,0,0.50001 
    REAL    only in reference OBST PAN XB 5.24999,6.00001,-16.75,-16.5,0,0.50001 
    REAL    only in reference OBST PAN XB 4.24999,5.25001,16.75,17,0,0.50001 
    REAL    only in reference OBST PAN XB 4.24999,5.25001,-17,-16.75,0,0.50001 
    REAL    only in reference OBST PAN XB 3.49999,4.50001,17,17.25,0,0.50001 
    REAL    only in reference OBST PAN XB 3.49999,4.50001,-17.25,-17,0,0.50001 
    REAL    only in reference OBST PAN XB 1.24999,3.50001,17.25,17.5,0,0.50001 
    REAL    only in reference OBST PAN XB 1.24999,3.50001,-17.5,-17.25,0,0.50001 
    REAL    only in reference OBST PAN XB -1.25001,1.25001,17.5,17.75,0,0.50001 
    REAL    only in reference OBST PAN XB -1.25001,1.25001,-17.75,-17.5,0,0.50001 
    REAL    only in reference OBST PAN XB -3.50001,-1.24999,17.25,17.5,0,0.50001 
    REAL    only in reference OBST PAN XB -3.50001,-1.24999,-17.5,-17.25,0,0.50001 
    REAL    only in reference OBST PAN XB -4.50001,-3.49999,17,17.25,0,0.50001 
    REAL    only in reference OBST PAN XB -4.50001,-3.49999,-17.25,-17,0,0.50001 
    REAL    only in reference OBST PAN XB -5.25001,-4.24999,16.75,17,0,0.50001 
    REAL    only in reference OBST PAN XB -5.25001,-4.24999,-17,-16.75,0,0.50001 
    REAL    only in reference OBST PAN XB -6.00001,-5.24999,16.5,16.75,0,0.50001 
    REAL    only in reference OBST PAN XB -6.00001,-5.24999,-16.75,-16.5,0,0.50001 
    REAL    only in reference OBST PAN XB -6.75001,-5.99999,16.25,16.5,0,0.50001 
    REAL    only in reference OBST PAN XB -6.75001,-5.99999,-16.5,-16.25,0,0.50001 
    REAL    only in reference OBST PAN XB -7.25001,-6.74999,16,16.25,0,0.50001 
    REAL    only in reference OBST PAN XB -7.25001,-6.74999,-16.25,-16,0,0.50001 
    REAL    only in reference OBST PAN XB -7.75001,-7.24999,15.75,16,0,0.50001 
    REAL    only in reference OBST PAN XB -7.75001,-7.24999,-16,-15.75,0,0.50001 
    REAL    only in reference OBST PAN XB -8.25001,-7.74999,15.5,15.75,0,0.50001 
    REAL    only in reference OBST PAN XB -8.25001,-7.74999,-15.75,-15.5,0,0.50001 
    REAL    only in reference OBST PAN XB -8.75001,-8.24999,15.25,15.5,0,0.50001 
    REAL    only in reference OBST PAN XB -8.75001,-8.24999,-15.5,-15.25,0,0.50001 
    REAL    only in reference OBST PAN XB -9.25001,-8.74999,15,15.25,0,0.50001 
    REAL    only in reference OBST PAN XB -9.25001,-8.74999,-15.25,-15,0,0.50001 
    REAL    only in reference OBST PAN XB -9.75001,-8.99999,14.75,15,0,0.50001 
    REAL    only in reference OBST PAN XB -9.75001,-8.99999,-15,-14.75,0,0.50001 
    REAL    only in reference OBST PAN XB -10,-9.49999,14.5,14.75,0,0.50001 
    REAL    only in reference OBST PAN XB -10,-9.49999,-14.75,-14.5,0,0.50001 
    REAL    only in reference OBST PAN XB -10.25,-9.99999,14.25,14.5,0,0.50001 
    REAL    only in reference OBST PAN XB -10.25,-9.99999,-14.5,-14.25,0,0.50001 
    REAL    only in reference OBST PAN XB -10.75,-10.25,14,14.25,0,0.50001 
    REAL    only in reference OBST PAN XB -10.75,-10.25,-14.25,-14,0,0.50001 
    REAL    only in reference OBST PAN XB -11,-10.5,13.75,14,0,0.50001   
    REAL    only in reference OBST PAN XB -11,-10.5,-14,-13.75,0,0.50001 
    REAL    only in reference OBST PAN XB -11.25,-10.75,13.5,13.75,0,0.50001 
    REAL    only in reference OBST PAN XB -11.25,-10.75,-13.75,-13.5,0,0.50001 
    REAL    only in reference OBST PAN XB -11.5,-11.25,13.25,13.5,0,0.50001 
    REAL    only in reference OBST PAN XB -11.5,-11.25,-13.5,-13.25,0,0.50001 
    REAL    only in reference OBST PAN XB -11.75,-11.5,13,13.25,0,0.50001 
    REAL    only in reference OBST PAN XB -11.75,-11.5,-13.25,-13,0,0.50001 
    REAL    only in reference OBST PAN XB -12.25,-11.75,12.75,13,0,0.50001 
    REAL    only in reference OBST PAN XB -12.25,-11.75,-13,-12.75,0,0.50001 
    REAL    only in reference OBST PAN XB -12.5,-12,12.5,12.75,0,0.50001 
    REAL    only in reference OBST PAN XB -12.5,-12,-12.75,-12.5,0,0.50001 
    REAL    only in reference OBST PAN XB -12.75,-12.25,12.25,12.5,0,0.50001 
    REAL    only in reference OBST PAN XB -12.75,-12.25,-12.5,-12.25,0,0.50001 
    REAL    only in reference OBST PAN XB -13,-12.5,12,12.25,0,0.50001   
    REAL    only in reference OBST PAN XB -13,-12.75,11.75,12,0,0.50001  
    REAL    only in reference OBST PAN XB -13,-12.75,-12,-11.75,0,0.50001 
    REAL    only in reference OBST PAN XB -13,-12.5,-12.25,-12,0,0.50001 
    REAL    only in reference OBST PAN XB -13.25,-13,11.5,11.75,0,0.50001 
    REAL    only in reference OBST PAN XB -13.25,-13,-11.75,-11.5,0,0.50001 
    REAL    only in reference OBST PAN XB -13.5,-13.25,11.25,11.5,0,0.50001 
    REAL    only in reference OBST PAN XB -13.5,-13.25,-11.5,-11.25,0,0.50001 
    REAL    only in reference OBST PAN XB -13.75,-13.5,11,11.25,0,0.50001 
    REAL    only in reference OBST PAN XB -13.75,-13.5,-11.25,-11,0,0.50001 
    REAL    only in reference OBST PAN XB -14,-13.5,10.75,11,0,0.50001   
    REAL    only in reference OBST PAN XB -14,-13.5,-11,-10.75,0,0.50001 
    REAL    only in reference OBST PAN XB -14.25,-13.75,10.5,10.75,0,0.50001 
    REAL    only in reference OBST PAN XB -14.25,-14,10.25,10.5,0,0.50001 
    REAL    only in reference OBST PAN XB -14.25,-14,-10.5,-10.25,0,0.50001 
    REAL    only in reference OBST PAN XB -14.25,-13.75,-10.75,-10.5,0,0.50001 
    REAL    only in reference OBST PAN XB -14.5,-14.25,9.99999,10.25,0,0.50001 
    REAL    only in reference OBST PAN XB -14.5,-14.25,-10.25,-9.99999,0,0.50001 
    REAL    only in reference OBST PAN XB -14.75,-14.5,9.74999,10,0,0.50001 
    REAL    only in reference OBST PAN XB -14.75,-14.5,-10,-9.74999,0,0.50001 
    REAL    only in reference OBST PAN XB -15,-14.5,9.49999,9.75001,0,0.50001 
    REAL    only in reference OBST PAN XB -15,-14.75,9.24999,9.50001,0,0.50001 
    REAL    only in reference OBST PAN XB -15,-14.75,-9.50001,-9.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -15,-14.5,-9.75001,-9.49999,0,0.50001 
    REAL    only in reference OBST PAN XB -15.25,-14.75,8.99999,9.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -15.25,-15,8.74999,9.00001,0,0.50001 
    REAL    only in reference OBST PAN XB -15.25,-15,-9.00001,-8.74999,0,0.50001 
    REAL    only in reference OBST PAN XB -15.25,-14.75,-9.25001,-8.99999,0,0.50001 
    REAL    only in reference OBST PAN XB -15.5,-15.25,8.24999,8.75001,0,0.50001 
    REAL    only in reference OBST PAN XB -15.5,-15.25,-8.75001,-8.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -15.75,-15.5,7.74999,8.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -15.75,-15.5,-8.25001,-7.74999,0,0.50001 
    REAL    only in reference OBST PAN XB -16,-15.75,7.24999,7.75001,0,0.50001 
    REAL    only in reference OBST PAN XB -16,-15.75,-7.75001,-7.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -16.25,-16,6.74999,7.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -16.25,-16,-7.25001,-6.74999,0,0.50001 
    REAL    only in reference OBST PAN XB -16.5,-16.25,5.99999,6.75001,0,0.50001 
    REAL    only in reference OBST PAN XB -16.5,-16.25,-6.75001,-5.99999,0,0.50001 
    REAL    only in reference OBST PAN XB -16.75,-16.5,5.24999,6.00001,0,0.50001 
    REAL    only in reference OBST PAN XB -16.75,-16.5,-6.00001,-5.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -17,-16.75,4.49999,5.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -17,-16.75,-5.25001,-4.49999,0,0.50001 
    REAL    only in reference OBST PAN XB -17.25,-16.75,4.24999,4.50001,0,0.50001 
    REAL    only in reference OBST PAN XB -17.25,-17,3.49999,4.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -17.25,-17,-4.25001,-3.49999,0,0.50001 
    REAL    only in reference OBST PAN XB -17.25,-16.75,-4.50001,-4.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -17.5,-17.25,1.24999,3.50001,0,0.50001 
    REAL    only in reference OBST PAN XB -17.5,-17.25,-3.50001,-1.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -17.75,-17.5,-1.25001,1.25001,0,0.50001 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=0.1 QUANTITY=VELOCITY             
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference RAMP SPEED                                 
    REAL    only in reference RAMP DIRECTION                             
    REAL    only in reference RAMP MF_RAMP                               
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      SURF BUND                                  
    REAL    only in ours      OBST BUND XB 16.9037,20,0,5.17638,0,1      
    REAL    only in ours      OBST BUND XB 15.1554,19.3185,4.52933,10,0,1 
    REAL    only in ours      OBST BUND XB 12.3744,17.3205,8.75,14.1421,0,1 
    REAL    only in ours      OBST BUND XB 8.75,14.1421,12.3744,17.3205,0,1 
    REAL    only in ours      OBST BUND XB 4.52933,10,15.1554,19.3185,0,1 
    REAL    only in ours      OBST BUND XB 1.07157e-15,5.17638,16.9037,20,0,1 
    REAL    only in ours      OBST BUND XB -5.17638,1.22465e-15,16.9037,20,0,1 
    REAL    only in ours      OBST BUND XB -10,-4.52933,15.1554,19.3185,0,1 
    REAL    only in ours      OBST BUND XB -14.1421,-8.75,12.3744,17.3205,0,1 
    REAL    only in ours      OBST BUND XB -17.3205,-12.3744,8.75,14.1421,0,1 
    REAL    only in ours      OBST BUND XB -19.3185,-15.1554,4.52933,10,0,1 
    REAL    only in ours      OBST BUND XB -20,-16.9037,2.14313e-15,5.17638,0,1 
    REAL    only in ours      OBST BUND XB -20,-16.9037,-5.17638,2.44929e-15,0,1 
    REAL    only in ours      OBST BUND XB -19.3185,-15.1554,-10,-4.52933,0,1 
    REAL    only in ours      OBST BUND XB -17.3205,-12.3744,-14.1421,-8.75,0,1 
    REAL    only in ours      OBST BUND XB -14.1421,-8.75,-17.3205,-12.3744,0,1 
    REAL    only in ours      OBST BUND XB -10,-4.52933,-19.3185,-15.1554,0,1 
    REAL    only in ours      OBST BUND XB -5.17638,-3.2147e-15,-20,-16.9037,0,1 
    REAL    only in ours      OBST BUND XB -3.67394e-15,5.17638,-20,-16.9037,0,1 
    REAL    only in ours      OBST BUND XB 4.52933,10,-19.3185,-15.1554,0,1 
    REAL    only in ours      OBST BUND XB 8.75,14.1421,-17.3205,-12.3744,0,1 
    REAL    only in ours      OBST BUND XB 12.3744,17.3205,-14.1421,-8.75,0,1 
    REAL    only in ours      OBST BUND XB 15.1554,19.3185,-10,-4.52933,0,1 
    REAL    only in ours      OBST BUND XB 16.9037,20,-5.17638,-4.28626e-15,0,1 
    REAL    only in ours      VENT LNG XB -17.5,17.5,-17.5,17.5,0,0      
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      RAMP BURN                                  
    REAL    only in ours      RAMP WSPD                                  
    REAL    only in ours      RAMP WDIR                                  
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1

## Montoir02.fds  -  307 real, 14 benign

    REAL    differs           TIME                                       T_END: ref=120 ours=205
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    reference only    DUMP                                       DT_HRR=5
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=100,80,40
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-25,25,-25,25,0,50 ours=-100,150,-100,100,0,100
    REAL    only in reference MULT MESH                                  
    REAL    ours only         WIND#1                                     DIRECTION=268
    REAL    differs           WIND#1                                     RAMP_DIRECTION_T: ref=DIRECTION ours=WDIR
    REAL    differs           WIND#1                                     RAMP_SPEED_T: ref=SPEED ours=WSPD
    REAL    differs           WIND#1                                     SPEED: ref=1 ours=6.8
    REAL    only in reference VENT BURNER XB -20,20,-20,20,0,0           
    REAL    only in reference SURF BURNER                                
    REAL    only in reference DEVC HF_P1_0                               
    REAL    only in reference DEVC HF_P2_0                               
    REAL    only in reference DEVC HF_P3_0                               
    REAL    only in reference DEVC HF_P4_0                               
    REAL    only in reference DEVC HF_P1_33                              
    REAL    only in reference DEVC HF_P2_33                              
    REAL    only in reference DEVC HF_P3_33                              
    REAL    only in reference DEVC HF_P4_33                              
    REAL    only in reference DEVC HF_P1_61                              
    REAL    only in reference DEVC HF_P2_61                              
    REAL    only in reference DEVC HF_P3_61                              
    REAL    only in reference DEVC HF_P4_61                              
    REAL    only in reference DEVC HF_P1_90                              
    REAL    only in reference DEVC HF_P2_90                              
    REAL    only in reference DEVC HF_P3_90                              
    REAL    only in reference DEVC HF_P4_90                              
    REAL    only in reference DEVC HF_P1_120                             
    REAL    only in reference DEVC HF_P2_120                             
    REAL    only in reference DEVC HF_P3_120                             
    REAL    only in reference DEVC HF_P4_120                             
    REAL    only in reference DEVC HF_P1_225                             
    REAL    only in reference DEVC HF_P2_225                             
    REAL    only in reference DEVC HF_P3_225                             
    REAL    only in reference DEVC HF_P4_225                             
    REAL    only in reference DEVC HF_P1_270                             
    REAL    only in reference DEVC HF_P2_270                             
    REAL    only in reference DEVC HF_P3_270                             
    REAL    only in reference DEVC HF_P4_270                             
    REAL    only in reference DEVC HF_P1_315                             
    REAL    only in reference DEVC HF_P2_315                             
    REAL    only in reference DEVC HF_P3_315                             
    REAL    only in reference DEVC HF_P4_315                             
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC X_MAX                                 
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL X2                                    
    REAL    only in reference CTRL Y2                                    
    REAL    only in reference CTRL D2                                    
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/50                                  
    REAL    only in reference CTRL TILT_RAD                              
    REAL    only in reference CTRL TILT_DEG                              
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L_F                                   
    REAL    only in reference DEVC L_F_P1                                
    REAL    only in reference DEVC L_F_P2                                
    REAL    only in reference DEVC L_F_P3                                
    REAL    only in reference DEVC L_F_P4                                
    REAL    only in reference DEVC TILT_P1                               
    REAL    only in reference DEVC TILT_P2                               
    REAL    only in reference DEVC TILT_P3                               
    REAL    only in reference DEVC TILT_P4                               
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL R+DELTA                               
    REAL    only in reference CTRL 2R+DELTA                              
    REAL    only in reference CTRL RATIO                                 
    REAL    only in reference CTRL RATIO_MAX                             
    REAL    only in reference DEVC DRAG_P1                               
    REAL    only in reference DEVC DRAG_P2                               
    REAL    only in reference DEVC DRAG_P3                               
    REAL    only in reference DEVC DRAG_P4                               
    REAL    only in reference SURF PAN                                   
    REAL    only in reference OBST PAN XB 17.5,17.75,-1.25001,1.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 17.25,17.5,1.24999,3.50001,0,0.50001 
    REAL    only in reference OBST PAN XB 17.25,17.5,-3.50001,-1.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 17,17.25,3.49999,4.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 17,17.25,-4.25001,-3.49999,0,0.50001 
    REAL    only in reference OBST PAN XB 16.75,17,4.49999,5.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 16.75,17.25,4.24999,4.50001,0,0.50001 
    REAL    only in reference OBST PAN XB 16.75,17.25,-4.50001,-4.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 16.75,17,-5.25001,-4.49999,0,0.50001 
    REAL    only in reference OBST PAN XB 16.5,16.75,5.24999,6.00001,0,0.50001 
    REAL    only in reference OBST PAN XB 16.5,16.75,-6.00001,-5.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 16.25,16.5,5.99999,6.75001,0,0.50001 
    REAL    only in reference OBST PAN XB 16.25,16.5,-6.75001,-5.99999,0,0.50001 
    REAL    only in reference OBST PAN XB 16,16.25,6.74999,7.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 16,16.25,-7.25001,-6.74999,0,0.50001 
    REAL    only in reference OBST PAN XB 15.75,16,7.24999,7.75001,0,0.50001 
    REAL    only in reference OBST PAN XB 15.75,16,-7.75001,-7.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 15.5,15.75,7.74999,8.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 15.5,15.75,-8.25001,-7.74999,0,0.50001 
    REAL    only in reference OBST PAN XB 15.25,15.5,8.24999,8.75001,0,0.50001 
    REAL    only in reference OBST PAN XB 15.25,15.5,-8.75001,-8.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 15,15.25,8.74999,9.00001,0,0.50001 
    REAL    only in reference OBST PAN XB 15,15.25,-9.00001,-8.74999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.75,15,9.24999,9.50001,0,0.50001 
    REAL    only in reference OBST PAN XB 14.75,15.25,8.99999,9.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 14.75,15.25,-9.25001,-8.99999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.75,15,-9.50001,-9.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.5,14.75,9.74999,10,0,0.50001 
    REAL    only in reference OBST PAN XB 14.5,15,9.49999,9.75001,0,0.50001 
    REAL    only in reference OBST PAN XB 14.5,15,-9.75001,-9.49999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.5,14.75,-10,-9.74999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.25,14.5,9.99999,10.25,0,0.50001 
    REAL    only in reference OBST PAN XB 14.25,14.5,-10.25,-9.99999,0,0.50001 
    REAL    only in reference OBST PAN XB 14,14.25,10.25,10.5,0,0.50001  
    REAL    only in reference OBST PAN XB 14,14.25,-10.5,-10.25,0,0.50001 
    REAL    only in reference OBST PAN XB 13.75,14.25,10.5,10.75,0,0.50001 
    REAL    only in reference OBST PAN XB 13.75,14.25,-10.75,-10.5,0,0.50001 
    REAL    only in reference OBST PAN XB 13.5,13.75,11,11.25,0,0.50001  
    REAL    only in reference OBST PAN XB 13.5,14,10.75,11,0,0.50001     
    REAL    only in reference OBST PAN XB 13.5,14,-11,-10.75,0,0.50001   
    REAL    only in reference OBST PAN XB 13.5,13.75,-11.25,-11,0,0.50001 
    REAL    only in reference OBST PAN XB 13.25,13.5,11.25,11.5,0,0.50001 
    REAL    only in reference OBST PAN XB 13.25,13.5,-11.5,-11.25,0,0.50001 
    REAL    only in reference OBST PAN XB 13,13.25,11.5,11.75,0,0.50001  
    REAL    only in reference OBST PAN XB 13,13.25,-11.75,-11.5,0,0.50001 
    REAL    only in reference OBST PAN XB 12.75,13,11.75,12,0,0.50001    
    REAL    only in reference OBST PAN XB 12.75,13,-12,-11.75,0,0.50001  
    REAL    only in reference OBST PAN XB 12.5,13,12,12.25,0,0.50001     
    REAL    only in reference OBST PAN XB 12.5,13,-12.25,-12,0,0.50001   
    REAL    only in reference OBST PAN XB 12.25,12.75,12.25,12.5,0,0.50001 
    REAL    only in reference OBST PAN XB 12.25,12.75,-12.5,-12.25,0,0.50001 
    REAL    only in reference OBST PAN XB 12,12.5,12.5,12.75,0,0.50001   
    REAL    only in reference OBST PAN XB 12,12.5,-12.75,-12.5,0,0.50001 
    REAL    only in reference OBST PAN XB 11.75,12.25,12.75,13,0,0.50001 
    REAL    only in reference OBST PAN XB 11.75,12.25,-13,-12.75,0,0.50001 
    REAL    only in reference OBST PAN XB 11.5,11.75,13,13.25,0,0.50001  
    REAL    only in reference OBST PAN XB 11.5,11.75,-13.25,-13,0,0.50001 
    REAL    only in reference OBST PAN XB 11.25,11.5,13.25,13.5,0,0.50001 
    REAL    only in reference OBST PAN XB 11.25,11.5,-13.5,-13.25,0,0.50001 
    REAL    only in reference OBST PAN XB 10.75,11.25,13.5,13.75,0,0.50001 
    REAL    only in reference OBST PAN XB 10.75,11.25,-13.75,-13.5,0,0.50001 
    REAL    only in reference OBST PAN XB 10.5,11,13.75,14,0,0.50001     
    REAL    only in reference OBST PAN XB 10.5,11,-14,-13.75,0,0.50001   
    REAL    only in reference OBST PAN XB 10.25,10.75,14,14.25,0,0.50001 
    REAL    only in reference OBST PAN XB 10.25,10.75,-14.25,-14,0,0.50001 
    REAL    only in reference OBST PAN XB 9.99999,10.25,14.25,14.5,0,0.50001 
    REAL    only in reference OBST PAN XB 9.99999,10.25,-14.5,-14.25,0,0.50001 
    REAL    only in reference OBST PAN XB 9.49999,10,14.5,14.75,0,0.50001 
    REAL    only in reference OBST PAN XB 9.49999,10,-14.75,-14.5,0,0.50001 
    REAL    only in reference OBST PAN XB 8.99999,9.75001,14.75,15,0,0.50001 
    REAL    only in reference OBST PAN XB 8.99999,9.75001,-15,-14.75,0,0.50001 
    REAL    only in reference OBST PAN XB 8.74999,9.25001,15,15.25,0,0.50001 
    REAL    only in reference OBST PAN XB 8.74999,9.25001,-15.25,-15,0,0.50001 
    REAL    only in reference OBST PAN XB 8.24999,8.75001,15.25,15.5,0,0.50001 
    REAL    only in reference OBST PAN XB 8.24999,8.75001,-15.5,-15.25,0,0.50001 
    REAL    only in reference OBST PAN XB 7.74999,8.25001,15.5,15.75,0,0.50001 
    REAL    only in reference OBST PAN XB 7.74999,8.25001,-15.75,-15.5,0,0.50001 
    REAL    only in reference OBST PAN XB 7.24999,7.75001,15.75,16,0,0.50001 
    REAL    only in reference OBST PAN XB 7.24999,7.75001,-16,-15.75,0,0.50001 
    REAL    only in reference OBST PAN XB 6.74999,7.25001,16,16.25,0,0.50001 
    REAL    only in reference OBST PAN XB 6.74999,7.25001,-16.25,-16,0,0.50001 
    REAL    only in reference OBST PAN XB 5.99999,6.75001,16.25,16.5,0,0.50001 
    REAL    only in reference OBST PAN XB 5.99999,6.75001,-16.5,-16.25,0,0.50001 
    REAL    only in reference OBST PAN XB 5.24999,6.00001,16.5,16.75,0,0.50001 
    REAL    only in reference OBST PAN XB 5.24999,6.00001,-16.75,-16.5,0,0.50001 
    REAL    only in reference OBST PAN XB 4.24999,5.25001,16.75,17,0,0.50001 
    REAL    only in reference OBST PAN XB 4.24999,5.25001,-17,-16.75,0,0.50001 
    REAL    only in reference OBST PAN XB 3.49999,4.50001,17,17.25,0,0.50001 
    REAL    only in reference OBST PAN XB 3.49999,4.50001,-17.25,-17,0,0.50001 
    REAL    only in reference OBST PAN XB 1.24999,3.50001,17.25,17.5,0,0.50001 
    REAL    only in reference OBST PAN XB 1.24999,3.50001,-17.5,-17.25,0,0.50001 
    REAL    only in reference OBST PAN XB -1.25001,1.25001,17.5,17.75,0,0.50001 
    REAL    only in reference OBST PAN XB -1.25001,1.25001,-17.75,-17.5,0,0.50001 
    REAL    only in reference OBST PAN XB -3.50001,-1.24999,17.25,17.5,0,0.50001 
    REAL    only in reference OBST PAN XB -3.50001,-1.24999,-17.5,-17.25,0,0.50001 
    REAL    only in reference OBST PAN XB -4.50001,-3.49999,17,17.25,0,0.50001 
    REAL    only in reference OBST PAN XB -4.50001,-3.49999,-17.25,-17,0,0.50001 
    REAL    only in reference OBST PAN XB -5.25001,-4.24999,16.75,17,0,0.50001 
    REAL    only in reference OBST PAN XB -5.25001,-4.24999,-17,-16.75,0,0.50001 
    REAL    only in reference OBST PAN XB -6.00001,-5.24999,16.5,16.75,0,0.50001 
    REAL    only in reference OBST PAN XB -6.00001,-5.24999,-16.75,-16.5,0,0.50001 
    REAL    only in reference OBST PAN XB -6.75001,-5.99999,16.25,16.5,0,0.50001 
    REAL    only in reference OBST PAN XB -6.75001,-5.99999,-16.5,-16.25,0,0.50001 
    REAL    only in reference OBST PAN XB -7.25001,-6.74999,16,16.25,0,0.50001 
    REAL    only in reference OBST PAN XB -7.25001,-6.74999,-16.25,-16,0,0.50001 
    REAL    only in reference OBST PAN XB -7.75001,-7.24999,15.75,16,0,0.50001 
    REAL    only in reference OBST PAN XB -7.75001,-7.24999,-16,-15.75,0,0.50001 
    REAL    only in reference OBST PAN XB -8.25001,-7.74999,15.5,15.75,0,0.50001 
    REAL    only in reference OBST PAN XB -8.25001,-7.74999,-15.75,-15.5,0,0.50001 
    REAL    only in reference OBST PAN XB -8.75001,-8.24999,15.25,15.5,0,0.50001 
    REAL    only in reference OBST PAN XB -8.75001,-8.24999,-15.5,-15.25,0,0.50001 
    REAL    only in reference OBST PAN XB -9.25001,-8.74999,15,15.25,0,0.50001 
    REAL    only in reference OBST PAN XB -9.25001,-8.74999,-15.25,-15,0,0.50001 
    REAL    only in reference OBST PAN XB -9.75001,-8.99999,14.75,15,0,0.50001 
    REAL    only in reference OBST PAN XB -9.75001,-8.99999,-15,-14.75,0,0.50001 
    REAL    only in reference OBST PAN XB -10,-9.49999,14.5,14.75,0,0.50001 
    REAL    only in reference OBST PAN XB -10,-9.49999,-14.75,-14.5,0,0.50001 
    REAL    only in reference OBST PAN XB -10.25,-9.99999,14.25,14.5,0,0.50001 
    REAL    only in reference OBST PAN XB -10.25,-9.99999,-14.5,-14.25,0,0.50001 
    REAL    only in reference OBST PAN XB -10.75,-10.25,14,14.25,0,0.50001 
    REAL    only in reference OBST PAN XB -10.75,-10.25,-14.25,-14,0,0.50001 
    REAL    only in reference OBST PAN XB -11,-10.5,13.75,14,0,0.50001   
    REAL    only in reference OBST PAN XB -11,-10.5,-14,-13.75,0,0.50001 
    REAL    only in reference OBST PAN XB -11.25,-10.75,13.5,13.75,0,0.50001 
    REAL    only in reference OBST PAN XB -11.25,-10.75,-13.75,-13.5,0,0.50001 
    REAL    only in reference OBST PAN XB -11.5,-11.25,13.25,13.5,0,0.50001 
    REAL    only in reference OBST PAN XB -11.5,-11.25,-13.5,-13.25,0,0.50001 
    REAL    only in reference OBST PAN XB -11.75,-11.5,13,13.25,0,0.50001 
    REAL    only in reference OBST PAN XB -11.75,-11.5,-13.25,-13,0,0.50001 
    REAL    only in reference OBST PAN XB -12.25,-11.75,12.75,13,0,0.50001 
    REAL    only in reference OBST PAN XB -12.25,-11.75,-13,-12.75,0,0.50001 
    REAL    only in reference OBST PAN XB -12.5,-12,12.5,12.75,0,0.50001 
    REAL    only in reference OBST PAN XB -12.5,-12,-12.75,-12.5,0,0.50001 
    REAL    only in reference OBST PAN XB -12.75,-12.25,12.25,12.5,0,0.50001 
    REAL    only in reference OBST PAN XB -12.75,-12.25,-12.5,-12.25,0,0.50001 
    REAL    only in reference OBST PAN XB -13,-12.5,12,12.25,0,0.50001   
    REAL    only in reference OBST PAN XB -13,-12.75,11.75,12,0,0.50001  
    REAL    only in reference OBST PAN XB -13,-12.75,-12,-11.75,0,0.50001 
    REAL    only in reference OBST PAN XB -13,-12.5,-12.25,-12,0,0.50001 
    REAL    only in reference OBST PAN XB -13.25,-13,11.5,11.75,0,0.50001 
    REAL    only in reference OBST PAN XB -13.25,-13,-11.75,-11.5,0,0.50001 
    REAL    only in reference OBST PAN XB -13.5,-13.25,11.25,11.5,0,0.50001 
    REAL    only in reference OBST PAN XB -13.5,-13.25,-11.5,-11.25,0,0.50001 
    REAL    only in reference OBST PAN XB -13.75,-13.5,11,11.25,0,0.50001 
    REAL    only in reference OBST PAN XB -13.75,-13.5,-11.25,-11,0,0.50001 
    REAL    only in reference OBST PAN XB -14,-13.5,10.75,11,0,0.50001   
    REAL    only in reference OBST PAN XB -14,-13.5,-11,-10.75,0,0.50001 
    REAL    only in reference OBST PAN XB -14.25,-13.75,10.5,10.75,0,0.50001 
    REAL    only in reference OBST PAN XB -14.25,-14,10.25,10.5,0,0.50001 
    REAL    only in reference OBST PAN XB -14.25,-14,-10.5,-10.25,0,0.50001 
    REAL    only in reference OBST PAN XB -14.25,-13.75,-10.75,-10.5,0,0.50001 
    REAL    only in reference OBST PAN XB -14.5,-14.25,9.99999,10.25,0,0.50001 
    REAL    only in reference OBST PAN XB -14.5,-14.25,-10.25,-9.99999,0,0.50001 
    REAL    only in reference OBST PAN XB -14.75,-14.5,9.74999,10,0,0.50001 
    REAL    only in reference OBST PAN XB -14.75,-14.5,-10,-9.74999,0,0.50001 
    REAL    only in reference OBST PAN XB -15,-14.5,9.49999,9.75001,0,0.50001 
    REAL    only in reference OBST PAN XB -15,-14.75,9.24999,9.50001,0,0.50001 
    REAL    only in reference OBST PAN XB -15,-14.75,-9.50001,-9.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -15,-14.5,-9.75001,-9.49999,0,0.50001 
    REAL    only in reference OBST PAN XB -15.25,-14.75,8.99999,9.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -15.25,-15,8.74999,9.00001,0,0.50001 
    REAL    only in reference OBST PAN XB -15.25,-15,-9.00001,-8.74999,0,0.50001 
    REAL    only in reference OBST PAN XB -15.25,-14.75,-9.25001,-8.99999,0,0.50001 
    REAL    only in reference OBST PAN XB -15.5,-15.25,8.24999,8.75001,0,0.50001 
    REAL    only in reference OBST PAN XB -15.5,-15.25,-8.75001,-8.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -15.75,-15.5,7.74999,8.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -15.75,-15.5,-8.25001,-7.74999,0,0.50001 
    REAL    only in reference OBST PAN XB -16,-15.75,7.24999,7.75001,0,0.50001 
    REAL    only in reference OBST PAN XB -16,-15.75,-7.75001,-7.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -16.25,-16,6.74999,7.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -16.25,-16,-7.25001,-6.74999,0,0.50001 
    REAL    only in reference OBST PAN XB -16.5,-16.25,5.99999,6.75001,0,0.50001 
    REAL    only in reference OBST PAN XB -16.5,-16.25,-6.75001,-5.99999,0,0.50001 
    REAL    only in reference OBST PAN XB -16.75,-16.5,5.24999,6.00001,0,0.50001 
    REAL    only in reference OBST PAN XB -16.75,-16.5,-6.00001,-5.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -17,-16.75,4.49999,5.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -17,-16.75,-5.25001,-4.49999,0,0.50001 
    REAL    only in reference OBST PAN XB -17.25,-16.75,4.24999,4.50001,0,0.50001 
    REAL    only in reference OBST PAN XB -17.25,-17,3.49999,4.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -17.25,-17,-4.25001,-3.49999,0,0.50001 
    REAL    only in reference OBST PAN XB -17.25,-16.75,-4.50001,-4.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -17.5,-17.25,1.24999,3.50001,0,0.50001 
    REAL    only in reference OBST PAN XB -17.5,-17.25,-3.50001,-1.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -17.75,-17.5,-1.25001,1.25001,0,0.50001 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=0.1 QUANTITY=VELOCITY             
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference RAMP SPEED                                 
    REAL    only in reference RAMP DIRECTION                             
    REAL    only in reference RAMP MF_RAMP                               
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      SURF BUND                                  
    REAL    only in ours      OBST BUND XB 16.9037,20,0,5.17638,0,1      
    REAL    only in ours      OBST BUND XB 15.1554,19.3185,4.52933,10,0,1 
    REAL    only in ours      OBST BUND XB 12.3744,17.3205,8.75,14.1421,0,1 
    REAL    only in ours      OBST BUND XB 8.75,14.1421,12.3744,17.3205,0,1 
    REAL    only in ours      OBST BUND XB 4.52933,10,15.1554,19.3185,0,1 
    REAL    only in ours      OBST BUND XB 1.07157e-15,5.17638,16.9037,20,0,1 
    REAL    only in ours      OBST BUND XB -5.17638,1.22465e-15,16.9037,20,0,1 
    REAL    only in ours      OBST BUND XB -10,-4.52933,15.1554,19.3185,0,1 
    REAL    only in ours      OBST BUND XB -14.1421,-8.75,12.3744,17.3205,0,1 
    REAL    only in ours      OBST BUND XB -17.3205,-12.3744,8.75,14.1421,0,1 
    REAL    only in ours      OBST BUND XB -19.3185,-15.1554,4.52933,10,0,1 
    REAL    only in ours      OBST BUND XB -20,-16.9037,2.14313e-15,5.17638,0,1 
    REAL    only in ours      OBST BUND XB -20,-16.9037,-5.17638,2.44929e-15,0,1 
    REAL    only in ours      OBST BUND XB -19.3185,-15.1554,-10,-4.52933,0,1 
    REAL    only in ours      OBST BUND XB -17.3205,-12.3744,-14.1421,-8.75,0,1 
    REAL    only in ours      OBST BUND XB -14.1421,-8.75,-17.3205,-12.3744,0,1 
    REAL    only in ours      OBST BUND XB -10,-4.52933,-19.3185,-15.1554,0,1 
    REAL    only in ours      OBST BUND XB -5.17638,-3.2147e-15,-20,-16.9037,0,1 
    REAL    only in ours      OBST BUND XB -3.67394e-15,5.17638,-20,-16.9037,0,1 
    REAL    only in ours      OBST BUND XB 4.52933,10,-19.3185,-15.1554,0,1 
    REAL    only in ours      OBST BUND XB 8.75,14.1421,-17.3205,-12.3744,0,1 
    REAL    only in ours      OBST BUND XB 12.3744,17.3205,-14.1421,-8.75,0,1 
    REAL    only in ours      OBST BUND XB 15.1554,19.3185,-10,-4.52933,0,1 
    REAL    only in ours      OBST BUND XB 16.9037,20,-5.17638,-4.28626e-15,0,1 
    REAL    only in ours      VENT LNG XB -17.5,17.5,-17.5,17.5,0,0      
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      RAMP BURN                                  
    REAL    only in ours      RAMP WSPD                                  
    REAL    only in ours      RAMP WDIR                                  
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1

## Montoir03.fds  -  298 real, 14 benign

    REAL    differs           TIME                                       T_END: ref=90 ours=180
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=5 ours=1
    REAL    reference only    DUMP                                       DT_HRR=5
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=50,50,50 ours=100,80,40
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-25,25,-25,25,0,50 ours=-100,150,-100,100,0,100
    REAL    only in reference MULT MESH                                  
    REAL    differs           MISC                                       HUMIDITY: ref=89 ours=85
    REAL    differs           MISC                                       P_INF: ref=101900 ours=100900
    REAL    ours only         WIND#1                                     DIRECTION=87
    REAL    differs           WIND#1                                     RAMP_DIRECTION_T: ref=DIRECTION ours=WDIR
    REAL    differs           WIND#1                                     RAMP_SPEED_T: ref=SPEED ours=WSPD
    REAL    differs           WIND#1                                     SPEED: ref=1 ours=1.9
    REAL    only in reference VENT BURNER XB -20,20,-20,20,0,0           
    REAL    only in reference SURF BURNER                                
    REAL    only in reference DEVC HF_P1_0                               
    REAL    only in reference DEVC HF_P2_0                               
    REAL    only in reference DEVC HF_P3_0                               
    REAL    only in reference DEVC HF_P1_33                              
    REAL    only in reference DEVC HF_P2_33                              
    REAL    only in reference DEVC HF_P3_33                              
    REAL    only in reference DEVC HF_P1_61                              
    REAL    only in reference DEVC HF_P2_61                              
    REAL    only in reference DEVC HF_P3_61                              
    REAL    only in reference DEVC HF_P1_90                              
    REAL    only in reference DEVC HF_P2_90                              
    REAL    only in reference DEVC HF_P3_90                              
    REAL    only in reference DEVC HF_P1_120                             
    REAL    only in reference DEVC HF_P2_120                             
    REAL    only in reference DEVC HF_P3_120                             
    REAL    only in reference DEVC HF_P1_225                             
    REAL    only in reference DEVC HF_P2_225                             
    REAL    only in reference DEVC HF_P3_225                             
    REAL    only in reference DEVC HF_P1_270                             
    REAL    only in reference DEVC HF_P2_270                             
    REAL    only in reference DEVC HF_P3_270                             
    REAL    only in reference DEVC HF_P1_315                             
    REAL    only in reference DEVC HF_P2_315                             
    REAL    only in reference DEVC HF_P3_315                             
    REAL    only in reference DEVC HRRPUL                                
    REAL    only in reference DEVC X_MAX                                 
    REAL    only in reference DEVC Y_MAX                                 
    REAL    only in reference CTRL X2                                    
    REAL    only in reference CTRL Y2                                    
    REAL    only in reference CTRL D2                                    
    REAL    only in reference CTRL D                                     
    REAL    only in reference CTRL H                                     
    REAL    only in reference CTRL D/50                                  
    REAL    only in reference CTRL TILT_RAD                              
    REAL    only in reference CTRL TILT_DEG                              
    REAL    only in reference CTRL COS_THETA                             
    REAL    only in reference CTRL L_F                                   
    REAL    only in reference DEVC L_F_P1                                
    REAL    only in reference DEVC L_F_P2                                
    REAL    only in reference DEVC L_F_P3                                
    REAL    only in reference DEVC TILT_P1                               
    REAL    only in reference DEVC TILT_P2                               
    REAL    only in reference DEVC TILT_P3                               
    REAL    only in reference DEVC HRR                                   
    REAL    only in reference CTRL R+DELTA                               
    REAL    only in reference CTRL 2R+DELTA                              
    REAL    only in reference CTRL RATIO                                 
    REAL    only in reference CTRL RATIO_MAX                             
    REAL    only in reference DEVC DRAG_P1                               
    REAL    only in reference DEVC DRAG_P2                               
    REAL    only in reference DEVC DRAG_P3                               
    REAL    only in reference SURF PAN                                   
    REAL    only in reference OBST PAN XB 17.5,17.75,-1.25001,1.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 17.25,17.5,1.24999,3.50001,0,0.50001 
    REAL    only in reference OBST PAN XB 17.25,17.5,-3.50001,-1.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 17,17.25,3.49999,4.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 17,17.25,-4.25001,-3.49999,0,0.50001 
    REAL    only in reference OBST PAN XB 16.75,17,4.49999,5.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 16.75,17.25,4.24999,4.50001,0,0.50001 
    REAL    only in reference OBST PAN XB 16.75,17.25,-4.50001,-4.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 16.75,17,-5.25001,-4.49999,0,0.50001 
    REAL    only in reference OBST PAN XB 16.5,16.75,5.24999,6.00001,0,0.50001 
    REAL    only in reference OBST PAN XB 16.5,16.75,-6.00001,-5.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 16.25,16.5,5.99999,6.75001,0,0.50001 
    REAL    only in reference OBST PAN XB 16.25,16.5,-6.75001,-5.99999,0,0.50001 
    REAL    only in reference OBST PAN XB 16,16.25,6.74999,7.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 16,16.25,-7.25001,-6.74999,0,0.50001 
    REAL    only in reference OBST PAN XB 15.75,16,7.24999,7.75001,0,0.50001 
    REAL    only in reference OBST PAN XB 15.75,16,-7.75001,-7.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 15.5,15.75,7.74999,8.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 15.5,15.75,-8.25001,-7.74999,0,0.50001 
    REAL    only in reference OBST PAN XB 15.25,15.5,8.24999,8.75001,0,0.50001 
    REAL    only in reference OBST PAN XB 15.25,15.5,-8.75001,-8.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 15,15.25,8.74999,9.00001,0,0.50001 
    REAL    only in reference OBST PAN XB 15,15.25,-9.00001,-8.74999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.75,15,9.24999,9.50001,0,0.50001 
    REAL    only in reference OBST PAN XB 14.75,15.25,8.99999,9.25001,0,0.50001 
    REAL    only in reference OBST PAN XB 14.75,15.25,-9.25001,-8.99999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.75,15,-9.50001,-9.24999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.5,14.75,9.74999,10,0,0.50001 
    REAL    only in reference OBST PAN XB 14.5,15,9.49999,9.75001,0,0.50001 
    REAL    only in reference OBST PAN XB 14.5,15,-9.75001,-9.49999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.5,14.75,-10,-9.74999,0,0.50001 
    REAL    only in reference OBST PAN XB 14.25,14.5,9.99999,10.25,0,0.50001 
    REAL    only in reference OBST PAN XB 14.25,14.5,-10.25,-9.99999,0,0.50001 
    REAL    only in reference OBST PAN XB 14,14.25,10.25,10.5,0,0.50001  
    REAL    only in reference OBST PAN XB 14,14.25,-10.5,-10.25,0,0.50001 
    REAL    only in reference OBST PAN XB 13.75,14.25,10.5,10.75,0,0.50001 
    REAL    only in reference OBST PAN XB 13.75,14.25,-10.75,-10.5,0,0.50001 
    REAL    only in reference OBST PAN XB 13.5,13.75,11,11.25,0,0.50001  
    REAL    only in reference OBST PAN XB 13.5,14,10.75,11,0,0.50001     
    REAL    only in reference OBST PAN XB 13.5,14,-11,-10.75,0,0.50001   
    REAL    only in reference OBST PAN XB 13.5,13.75,-11.25,-11,0,0.50001 
    REAL    only in reference OBST PAN XB 13.25,13.5,11.25,11.5,0,0.50001 
    REAL    only in reference OBST PAN XB 13.25,13.5,-11.5,-11.25,0,0.50001 
    REAL    only in reference OBST PAN XB 13,13.25,11.5,11.75,0,0.50001  
    REAL    only in reference OBST PAN XB 13,13.25,-11.75,-11.5,0,0.50001 
    REAL    only in reference OBST PAN XB 12.75,13,11.75,12,0,0.50001    
    REAL    only in reference OBST PAN XB 12.75,13,-12,-11.75,0,0.50001  
    REAL    only in reference OBST PAN XB 12.5,13,12,12.25,0,0.50001     
    REAL    only in reference OBST PAN XB 12.5,13,-12.25,-12,0,0.50001   
    REAL    only in reference OBST PAN XB 12.25,12.75,12.25,12.5,0,0.50001 
    REAL    only in reference OBST PAN XB 12.25,12.75,-12.5,-12.25,0,0.50001 
    REAL    only in reference OBST PAN XB 12,12.5,12.5,12.75,0,0.50001   
    REAL    only in reference OBST PAN XB 12,12.5,-12.75,-12.5,0,0.50001 
    REAL    only in reference OBST PAN XB 11.75,12.25,12.75,13,0,0.50001 
    REAL    only in reference OBST PAN XB 11.75,12.25,-13,-12.75,0,0.50001 
    REAL    only in reference OBST PAN XB 11.5,11.75,13,13.25,0,0.50001  
    REAL    only in reference OBST PAN XB 11.5,11.75,-13.25,-13,0,0.50001 
    REAL    only in reference OBST PAN XB 11.25,11.5,13.25,13.5,0,0.50001 
    REAL    only in reference OBST PAN XB 11.25,11.5,-13.5,-13.25,0,0.50001 
    REAL    only in reference OBST PAN XB 10.75,11.25,13.5,13.75,0,0.50001 
    REAL    only in reference OBST PAN XB 10.75,11.25,-13.75,-13.5,0,0.50001 
    REAL    only in reference OBST PAN XB 10.5,11,13.75,14,0,0.50001     
    REAL    only in reference OBST PAN XB 10.5,11,-14,-13.75,0,0.50001   
    REAL    only in reference OBST PAN XB 10.25,10.75,14,14.25,0,0.50001 
    REAL    only in reference OBST PAN XB 10.25,10.75,-14.25,-14,0,0.50001 
    REAL    only in reference OBST PAN XB 9.99999,10.25,14.25,14.5,0,0.50001 
    REAL    only in reference OBST PAN XB 9.99999,10.25,-14.5,-14.25,0,0.50001 
    REAL    only in reference OBST PAN XB 9.49999,10,14.5,14.75,0,0.50001 
    REAL    only in reference OBST PAN XB 9.49999,10,-14.75,-14.5,0,0.50001 
    REAL    only in reference OBST PAN XB 8.99999,9.75001,14.75,15,0,0.50001 
    REAL    only in reference OBST PAN XB 8.99999,9.75001,-15,-14.75,0,0.50001 
    REAL    only in reference OBST PAN XB 8.74999,9.25001,15,15.25,0,0.50001 
    REAL    only in reference OBST PAN XB 8.74999,9.25001,-15.25,-15,0,0.50001 
    REAL    only in reference OBST PAN XB 8.24999,8.75001,15.25,15.5,0,0.50001 
    REAL    only in reference OBST PAN XB 8.24999,8.75001,-15.5,-15.25,0,0.50001 
    REAL    only in reference OBST PAN XB 7.74999,8.25001,15.5,15.75,0,0.50001 
    REAL    only in reference OBST PAN XB 7.74999,8.25001,-15.75,-15.5,0,0.50001 
    REAL    only in reference OBST PAN XB 7.24999,7.75001,15.75,16,0,0.50001 
    REAL    only in reference OBST PAN XB 7.24999,7.75001,-16,-15.75,0,0.50001 
    REAL    only in reference OBST PAN XB 6.74999,7.25001,16,16.25,0,0.50001 
    REAL    only in reference OBST PAN XB 6.74999,7.25001,-16.25,-16,0,0.50001 
    REAL    only in reference OBST PAN XB 5.99999,6.75001,16.25,16.5,0,0.50001 
    REAL    only in reference OBST PAN XB 5.99999,6.75001,-16.5,-16.25,0,0.50001 
    REAL    only in reference OBST PAN XB 5.24999,6.00001,16.5,16.75,0,0.50001 
    REAL    only in reference OBST PAN XB 5.24999,6.00001,-16.75,-16.5,0,0.50001 
    REAL    only in reference OBST PAN XB 4.24999,5.25001,16.75,17,0,0.50001 
    REAL    only in reference OBST PAN XB 4.24999,5.25001,-17,-16.75,0,0.50001 
    REAL    only in reference OBST PAN XB 3.49999,4.50001,17,17.25,0,0.50001 
    REAL    only in reference OBST PAN XB 3.49999,4.50001,-17.25,-17,0,0.50001 
    REAL    only in reference OBST PAN XB 1.24999,3.50001,17.25,17.5,0,0.50001 
    REAL    only in reference OBST PAN XB 1.24999,3.50001,-17.5,-17.25,0,0.50001 
    REAL    only in reference OBST PAN XB -1.25001,1.25001,17.5,17.75,0,0.50001 
    REAL    only in reference OBST PAN XB -1.25001,1.25001,-17.75,-17.5,0,0.50001 
    REAL    only in reference OBST PAN XB -3.50001,-1.24999,17.25,17.5,0,0.50001 
    REAL    only in reference OBST PAN XB -3.50001,-1.24999,-17.5,-17.25,0,0.50001 
    REAL    only in reference OBST PAN XB -4.50001,-3.49999,17,17.25,0,0.50001 
    REAL    only in reference OBST PAN XB -4.50001,-3.49999,-17.25,-17,0,0.50001 
    REAL    only in reference OBST PAN XB -5.25001,-4.24999,16.75,17,0,0.50001 
    REAL    only in reference OBST PAN XB -5.25001,-4.24999,-17,-16.75,0,0.50001 
    REAL    only in reference OBST PAN XB -6.00001,-5.24999,16.5,16.75,0,0.50001 
    REAL    only in reference OBST PAN XB -6.00001,-5.24999,-16.75,-16.5,0,0.50001 
    REAL    only in reference OBST PAN XB -6.75001,-5.99999,16.25,16.5,0,0.50001 
    REAL    only in reference OBST PAN XB -6.75001,-5.99999,-16.5,-16.25,0,0.50001 
    REAL    only in reference OBST PAN XB -7.25001,-6.74999,16,16.25,0,0.50001 
    REAL    only in reference OBST PAN XB -7.25001,-6.74999,-16.25,-16,0,0.50001 
    REAL    only in reference OBST PAN XB -7.75001,-7.24999,15.75,16,0,0.50001 
    REAL    only in reference OBST PAN XB -7.75001,-7.24999,-16,-15.75,0,0.50001 
    REAL    only in reference OBST PAN XB -8.25001,-7.74999,15.5,15.75,0,0.50001 
    REAL    only in reference OBST PAN XB -8.25001,-7.74999,-15.75,-15.5,0,0.50001 
    REAL    only in reference OBST PAN XB -8.75001,-8.24999,15.25,15.5,0,0.50001 
    REAL    only in reference OBST PAN XB -8.75001,-8.24999,-15.5,-15.25,0,0.50001 
    REAL    only in reference OBST PAN XB -9.25001,-8.74999,15,15.25,0,0.50001 
    REAL    only in reference OBST PAN XB -9.25001,-8.74999,-15.25,-15,0,0.50001 
    REAL    only in reference OBST PAN XB -9.75001,-8.99999,14.75,15,0,0.50001 
    REAL    only in reference OBST PAN XB -9.75001,-8.99999,-15,-14.75,0,0.50001 
    REAL    only in reference OBST PAN XB -10,-9.49999,14.5,14.75,0,0.50001 
    REAL    only in reference OBST PAN XB -10,-9.49999,-14.75,-14.5,0,0.50001 
    REAL    only in reference OBST PAN XB -10.25,-9.99999,14.25,14.5,0,0.50001 
    REAL    only in reference OBST PAN XB -10.25,-9.99999,-14.5,-14.25,0,0.50001 
    REAL    only in reference OBST PAN XB -10.75,-10.25,14,14.25,0,0.50001 
    REAL    only in reference OBST PAN XB -10.75,-10.25,-14.25,-14,0,0.50001 
    REAL    only in reference OBST PAN XB -11,-10.5,13.75,14,0,0.50001   
    REAL    only in reference OBST PAN XB -11,-10.5,-14,-13.75,0,0.50001 
    REAL    only in reference OBST PAN XB -11.25,-10.75,13.5,13.75,0,0.50001 
    REAL    only in reference OBST PAN XB -11.25,-10.75,-13.75,-13.5,0,0.50001 
    REAL    only in reference OBST PAN XB -11.5,-11.25,13.25,13.5,0,0.50001 
    REAL    only in reference OBST PAN XB -11.5,-11.25,-13.5,-13.25,0,0.50001 
    REAL    only in reference OBST PAN XB -11.75,-11.5,13,13.25,0,0.50001 
    REAL    only in reference OBST PAN XB -11.75,-11.5,-13.25,-13,0,0.50001 
    REAL    only in reference OBST PAN XB -12.25,-11.75,12.75,13,0,0.50001 
    REAL    only in reference OBST PAN XB -12.25,-11.75,-13,-12.75,0,0.50001 
    REAL    only in reference OBST PAN XB -12.5,-12,12.5,12.75,0,0.50001 
    REAL    only in reference OBST PAN XB -12.5,-12,-12.75,-12.5,0,0.50001 
    REAL    only in reference OBST PAN XB -12.75,-12.25,12.25,12.5,0,0.50001 
    REAL    only in reference OBST PAN XB -12.75,-12.25,-12.5,-12.25,0,0.50001 
    REAL    only in reference OBST PAN XB -13,-12.5,12,12.25,0,0.50001   
    REAL    only in reference OBST PAN XB -13,-12.75,11.75,12,0,0.50001  
    REAL    only in reference OBST PAN XB -13,-12.75,-12,-11.75,0,0.50001 
    REAL    only in reference OBST PAN XB -13,-12.5,-12.25,-12,0,0.50001 
    REAL    only in reference OBST PAN XB -13.25,-13,11.5,11.75,0,0.50001 
    REAL    only in reference OBST PAN XB -13.25,-13,-11.75,-11.5,0,0.50001 
    REAL    only in reference OBST PAN XB -13.5,-13.25,11.25,11.5,0,0.50001 
    REAL    only in reference OBST PAN XB -13.5,-13.25,-11.5,-11.25,0,0.50001 
    REAL    only in reference OBST PAN XB -13.75,-13.5,11,11.25,0,0.50001 
    REAL    only in reference OBST PAN XB -13.75,-13.5,-11.25,-11,0,0.50001 
    REAL    only in reference OBST PAN XB -14,-13.5,10.75,11,0,0.50001   
    REAL    only in reference OBST PAN XB -14,-13.5,-11,-10.75,0,0.50001 
    REAL    only in reference OBST PAN XB -14.25,-13.75,10.5,10.75,0,0.50001 
    REAL    only in reference OBST PAN XB -14.25,-14,10.25,10.5,0,0.50001 
    REAL    only in reference OBST PAN XB -14.25,-14,-10.5,-10.25,0,0.50001 
    REAL    only in reference OBST PAN XB -14.25,-13.75,-10.75,-10.5,0,0.50001 
    REAL    only in reference OBST PAN XB -14.5,-14.25,9.99999,10.25,0,0.50001 
    REAL    only in reference OBST PAN XB -14.5,-14.25,-10.25,-9.99999,0,0.50001 
    REAL    only in reference OBST PAN XB -14.75,-14.5,9.74999,10,0,0.50001 
    REAL    only in reference OBST PAN XB -14.75,-14.5,-10,-9.74999,0,0.50001 
    REAL    only in reference OBST PAN XB -15,-14.5,9.49999,9.75001,0,0.50001 
    REAL    only in reference OBST PAN XB -15,-14.75,9.24999,9.50001,0,0.50001 
    REAL    only in reference OBST PAN XB -15,-14.75,-9.50001,-9.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -15,-14.5,-9.75001,-9.49999,0,0.50001 
    REAL    only in reference OBST PAN XB -15.25,-14.75,8.99999,9.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -15.25,-15,8.74999,9.00001,0,0.50001 
    REAL    only in reference OBST PAN XB -15.25,-15,-9.00001,-8.74999,0,0.50001 
    REAL    only in reference OBST PAN XB -15.25,-14.75,-9.25001,-8.99999,0,0.50001 
    REAL    only in reference OBST PAN XB -15.5,-15.25,8.24999,8.75001,0,0.50001 
    REAL    only in reference OBST PAN XB -15.5,-15.25,-8.75001,-8.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -15.75,-15.5,7.74999,8.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -15.75,-15.5,-8.25001,-7.74999,0,0.50001 
    REAL    only in reference OBST PAN XB -16,-15.75,7.24999,7.75001,0,0.50001 
    REAL    only in reference OBST PAN XB -16,-15.75,-7.75001,-7.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -16.25,-16,6.74999,7.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -16.25,-16,-7.25001,-6.74999,0,0.50001 
    REAL    only in reference OBST PAN XB -16.5,-16.25,5.99999,6.75001,0,0.50001 
    REAL    only in reference OBST PAN XB -16.5,-16.25,-6.75001,-5.99999,0,0.50001 
    REAL    only in reference OBST PAN XB -16.75,-16.5,5.24999,6.00001,0,0.50001 
    REAL    only in reference OBST PAN XB -16.75,-16.5,-6.00001,-5.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -17,-16.75,4.49999,5.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -17,-16.75,-5.25001,-4.49999,0,0.50001 
    REAL    only in reference OBST PAN XB -17.25,-16.75,4.24999,4.50001,0,0.50001 
    REAL    only in reference OBST PAN XB -17.25,-17,3.49999,4.25001,0,0.50001 
    REAL    only in reference OBST PAN XB -17.25,-17,-4.25001,-3.49999,0,0.50001 
    REAL    only in reference OBST PAN XB -17.25,-16.75,-4.50001,-4.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -17.5,-17.25,1.24999,3.50001,0,0.50001 
    REAL    only in reference OBST PAN XB -17.5,-17.25,-3.50001,-1.24999,0,0.50001 
    REAL    only in reference OBST PAN XB -17.75,-17.5,-1.25001,1.25001,0,0.50001 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=0.1 QUANTITY=VELOCITY             
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=HRRPUV 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.1 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference RAMP SPEED                                 
    REAL    only in reference RAMP DIRECTION                             
    REAL    only in reference RAMP MF_RAMP                               
    REAL    only in ours      SURF LNG                                   
    REAL    only in ours      SURF BUND                                  
    REAL    only in ours      OBST BUND XB 16.9037,20,0,5.17638,0,1      
    REAL    only in ours      OBST BUND XB 15.1554,19.3185,4.52933,10,0,1 
    REAL    only in ours      OBST BUND XB 12.3744,17.3205,8.75,14.1421,0,1 
    REAL    only in ours      OBST BUND XB 8.75,14.1421,12.3744,17.3205,0,1 
    REAL    only in ours      OBST BUND XB 4.52933,10,15.1554,19.3185,0,1 
    REAL    only in ours      OBST BUND XB 1.07157e-15,5.17638,16.9037,20,0,1 
    REAL    only in ours      OBST BUND XB -5.17638,1.22465e-15,16.9037,20,0,1 
    REAL    only in ours      OBST BUND XB -10,-4.52933,15.1554,19.3185,0,1 
    REAL    only in ours      OBST BUND XB -14.1421,-8.75,12.3744,17.3205,0,1 
    REAL    only in ours      OBST BUND XB -17.3205,-12.3744,8.75,14.1421,0,1 
    REAL    only in ours      OBST BUND XB -19.3185,-15.1554,4.52933,10,0,1 
    REAL    only in ours      OBST BUND XB -20,-16.9037,2.14313e-15,5.17638,0,1 
    REAL    only in ours      OBST BUND XB -20,-16.9037,-5.17638,2.44929e-15,0,1 
    REAL    only in ours      OBST BUND XB -19.3185,-15.1554,-10,-4.52933,0,1 
    REAL    only in ours      OBST BUND XB -17.3205,-12.3744,-14.1421,-8.75,0,1 
    REAL    only in ours      OBST BUND XB -14.1421,-8.75,-17.3205,-12.3744,0,1 
    REAL    only in ours      OBST BUND XB -10,-4.52933,-19.3185,-15.1554,0,1 
    REAL    only in ours      OBST BUND XB -5.17638,-3.2147e-15,-20,-16.9037,0,1 
    REAL    only in ours      OBST BUND XB -3.67394e-15,5.17638,-20,-16.9037,0,1 
    REAL    only in ours      OBST BUND XB 4.52933,10,-19.3185,-15.1554,0,1 
    REAL    only in ours      OBST BUND XB 8.75,14.1421,-17.3205,-12.3744,0,1 
    REAL    only in ours      OBST BUND XB 12.3744,17.3205,-14.1421,-8.75,0,1 
    REAL    only in ours      OBST BUND XB 15.1554,19.3185,-10,-4.52933,0,1 
    REAL    only in ours      OBST BUND XB 16.9037,20,-5.17638,-4.28626e-15,0,1 
    REAL    only in ours      VENT LNG XB -17.5,17.5,-17.5,17.5,0,0      
    REAL    only in ours      DEVC HF1                                   
    REAL    only in ours      DEVC HF2                                   
    REAL    only in ours      DEVC HF3                                   
    REAL    only in ours      DEVC HF4                                   
    REAL    only in ours      RAMP BURN                                  
    REAL    only in ours      RAMP WSPD                                  
    REAL    only in ours      RAMP WDIR                                  
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=DOMAIN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=R1
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
