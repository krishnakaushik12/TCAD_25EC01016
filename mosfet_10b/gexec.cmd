# project name
name mosfet_10b
# execution graph
job 1   -post { extract_vars "$nodedir" n1_dvs.out 1 }  -o n1_dvs "sde -e -l n1_dvs.cmd"
job 2 -d "1"  -post { extract_vars "$nodedir" n2_des.out 2 }  -o n2_des "sdevice pp2_des.cmd"
job 3 -d "1"  -post { extract_vars "$nodedir" n3_des.out 3 }  -o n3_des "sdevice pp3_des.cmd"
job 13 -d "1"  -post { extract_vars "$nodedir" n13_des.out 13 }  -o n13_des "sdevice pp13_des.cmd"
job 16 -d "1"  -post { extract_vars "$nodedir" n16_des.out 16 }  -o n16_des "sdevice pp16_des.cmd"
job 17 -d "1"  -post { extract_vars "$nodedir" n17_des.out 17 }  -o n17_des "sdevice pp17_des.cmd"
job 21 -d "1"  -post { extract_vars "$nodedir" n21_des.out 21 }  -o n21_des "sdevice pp21_des.cmd"
job 22 -d "1"  -post { extract_vars "$nodedir" n22_des.out 22 }  -o n22_des "sdevice pp22_des.cmd"
job 23 -d "1"  -post { extract_vars "$nodedir" n23_des.out 23 }  -o n23_des "sdevice pp23_des.cmd"
job 25 -d "1"  -post { extract_vars "$nodedir" n25_des.out 25 }  -o n25_des "sdevice pp25_des.cmd"
job 26 -d "1"  -post { extract_vars "$nodedir" n26_des.out 26 }  -o n26_des "sdevice pp26_des.cmd"
job 14 -d "1"  -post { extract_vars "$nodedir" n14_des.out 14 }  -o n14_des "sdevice pp14_des.cmd"
job 10 -d "1"  -post { extract_vars "$nodedir" n10_des.out 10 }  -o n10_des "sdevice pp10_des.cmd"
job 11 -d "1"  -post { extract_vars "$nodedir" n11_des.out 11 }  -o n11_des "sdevice pp11_des.cmd"
job 12 -d "1"  -post { extract_vars "$nodedir" n12_des.out 12 }  -o n12_des "sdevice pp12_des.cmd"
job 5 -d "1"  -post { extract_vars "$nodedir" n5_des.out 5 }  -o n5_des "sdevice pp5_des.cmd"
check MOS_dvs.cmd 1788790226
check Breakdown_des.cmd 1788790514
check EQUI_des.cmd 1788790515
check Id_Vgs_des.cmd 1788790604
check Id_Vd_des.cmd 1788790581
check global_tooldb 1697803711
check gtree.dat 1788790845
check brkdown_des.cmd 1788782619
# included files
