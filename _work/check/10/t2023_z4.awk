/^1+0*1$/ && /^110/ {OK= 1;}
 OK == 1  && /101$/ {print "OK";
                     OK=0; next;}
                    {print $0;}
