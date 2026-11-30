# project name
name mosfet
# execution graph
job 13 -d "1"  -post { extract_vars "$nodedir" n13_des.out 13 }  -o n13_des "sdevice pp13_des.cmd"
job 14 -d "1"  -post { extract_vars "$nodedir" n14_des.out 14 }  -o n14_des "sdevice pp14_des.cmd"
job 3 -d "1"  -post { extract_vars "$nodedir" n3_des.out 3 }  -o n3_des "sdevice pp3_des.cmd"
job 10 -d "1"  -post { extract_vars "$nodedir" n10_des.out 10 }  -o n10_des "sdevice pp10_des.cmd"
job 11 -d "1"  -post { extract_vars "$nodedir" n11_des.out 11 }  -o n11_des "sdevice pp11_des.cmd"
job 12 -d "1"  -post { extract_vars "$nodedir" n12_des.out 12 }  -o n12_des "sdevice pp12_des.cmd"
job 5 -d "1"  -post { extract_vars "$nodedir" n5_des.out 5 }  -o n5_des "sdevice pp5_des.cmd"
job 2 -d "1"  -post { extract_vars "$nodedir" n2_des.out 2 }  -o n2_des "sdevice pp2_des.cmd"
job 1   -post { extract_vars "$nodedir" n1_dvs.out 1 }  -o n1_dvs "sde -e -l n1_dvs.cmd"
check MOS_dvs.cmd 1788786101
check brkdown_des.cmd 1788782619
check Breakdown_des.cmd 1788789177
check EQUI_des.cmd 1788770981
check Id_Vgs_des.cmd 1788777832
check Id_Vd_des.cmd 1788776753
check global_tooldb 1697803711
check gtree.dat 1788789657
# included files
