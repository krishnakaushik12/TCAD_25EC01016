#!/bin/sh


shopt -s extglob
shopt -s dotglob
if mkdir "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~";
then
     exec 3<>/dev/tcp/localhost/38815
     echo -e "1|/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~|localhost|--|1|REFRESH_EXPLORER|" >&3 
     rsync -lrv --exclude={'.nfs*','core core.*','.project','mongo*.conf','mongo*.lock','mongo*.pid','mongod.log','WiredTigerLog*','WiredTigerPreplog.*','WiredTiger.lock'} "/home/cdsllab/ieda_lab_11/mosfet/"  "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~" 
    if [ -f /home/cdsllab/ieda_lab_11/mosfet/.project ]; then
      cp "/home/cdsllab/ieda_lab_11/mosfet/.project" "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~"
    fi
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/gsteps.dat"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/gparams.dat"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.lock"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/gcmds.dat"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/gpp.log"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/gligvars.dat"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.gview"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.gindex"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/run_map.dat"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.listeners"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/run_map_lock.lck"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/obsolete.dat"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/gtcl.dat"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.nfs*"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/core"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/core.*"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/n_tclResults*"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/enigma/mongodb.conf"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/enigma/db/mongod.lock"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/enigma/db/mongod.pid"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.projectdata/db/mongo*.conf"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.projectdata/db/mongo*.lock"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.projectdata/db/mongo*.pid"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.projectdata/db/mongod.log"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.projectdata/db/journal/WiredTigerLog*"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.projectdata/db/journal/WiredTigerPreplog.*"
    rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.projectdata/db/WiredTiger.lock"
    if [ -f /home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.isSWBdb ]; then
      if [ -f /home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.status ]; then
        if grep "running" "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.status"; then
          gpythonsh --vanilla -c "from swbutils.mongo.mongomon import MongoMon;MongoMon().Connect('/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~');MongoMon().GetSwbOperations('/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~').ResetNodeActiveStatuses();MongoMon().GetSwbOperations('/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~').DeleteData('Project')"
          rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.status"
        fi
      fi
      rm -rf "/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~/.projectdata/mongomon.conf"
    fi
directory="/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~"


      grep -rEils --include "*.sta" --include ".status" "pending|ready|running|queued" "$directory" | xargs rm -f
        echo -e "1|/home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~|localhost|--|1|REFRESH_EXPLORER|" >&3 
    mv /home/cdsllab/ieda_lab_11/mosfet_Copy1.~copy~ /home/cdsllab/ieda_lab_11/mosfet_Copy1
    echo -e "1|/home/cdsllab/ieda_lab_11/mosfet_Copy1|localhost|--|1|REFRESH_EXPLORER|" >&3 
fi

