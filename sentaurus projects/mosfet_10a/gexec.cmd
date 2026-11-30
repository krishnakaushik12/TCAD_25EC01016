# project name
name mosfet_Copy
# execution graph
job 13 -d "1"  -post { extract_vars "$nodedir" n13_des.out 13 }  -o n13_des "sdevice pp13_des.cmd"
job 19 -d "18"  -post { extract_vars "$nodedir" n19_des.out 19 }  -o n19_des "sdevice pp19_des.cmd"
job 3 -d "1"  -post { extract_vars "$nodedir" n3_des.out 3 }  -o n3_des "sdevice pp3_des.cmd"
job 21 -d "18"  -post { extract_vars "$nodedir" n21_des.out 21 }  -o n21_des "sdevice pp21_des.cmd"
job 1   -post { extract_vars "$nodedir" n1_dvs.out 1 }  -o n1_dvs "sde -e -l n1_dvs.cmd"
job 2 -d "1"  -post { extract_vars "$nodedir" n2_des.out 2 }  -o n2_des "sdevice pp2_des.cmd"
job 9 -d "1"  -post { extract_vars "$nodedir" n9_des.out 9 }  -o n9_des "sdevice pp9_des.cmd"
job 16 -d "1"  -post { extract_vars "$nodedir" n16_des.out 16 }  -o n16_des "sdevice pp16_des.cmd"
job 18   -post { extract_vars "$nodedir" n18_dvs.out 18 }  -o n18_dvs "sde -e -l n18_dvs.cmd"
job 20 -d "18"  -post { extract_vars "$nodedir" n20_des.out 20 }  -o n20_des "sdevice pp20_des.cmd"
job 23 -d "18"  -post { extract_vars "$nodedir" n23_des.out 23 }  -o n23_des "sdevice pp23_des.cmd"
job 24 -d "18"  -post { extract_vars "$nodedir" n24_des.out 24 }  -o n24_des "sdevice pp24_des.cmd"
job 14 -d "1"  -post { extract_vars "$nodedir" n14_des.out 14 }  -o n14_des "sdevice pp14_des.cmd"
job 10 -d "1"  -post { extract_vars "$nodedir" n10_des.out 10 }  -o n10_des "sdevice pp10_des.cmd"
job 11 -d "1"  -post { extract_vars "$nodedir" n11_des.out 11 }  -o n11_des "sdevice pp11_des.cmd"
job 12 -d "1"  -post { extract_vars "$nodedir" n12_des.out 12 }  -o n12_des "sdevice pp12_des.cmd"
job 5 -d "1"  -post { extract_vars "$nodedir" n5_des.out 5 }  -o n5_des "sdevice pp5_des.cmd"
check MOS_dvs.cmd 1788786234
check Breakdown_des.cmd 1788789160
check EQUI_des.cmd 1788786234
check Id_Vgs_des.cmd 1788788677
check Id_Vd_des.cmd 1788786975
check global_tooldb 1697803711
check gtree.dat 1788788689
check brkdown_des.cmd 1788782619
# included files
