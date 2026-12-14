/call/                  {next;}
NF > 2 && $NF ~/[^0-9]/ {$NF= "cx";
                         print $0;
                         next;}
                        {print $0;}
