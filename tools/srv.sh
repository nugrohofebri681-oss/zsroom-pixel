#!/bin/bash
# run one command with the local server up, then stop that server again
cd /home/user/zsroom-pixel/site; python3 -m http.server 8123 >/dev/null 2>&1 & S=$!; cd /home/user/zsroom-pixel/tools; sleep .6; (eval "$1"); kill $S
