/un/        {OK= 1;}
OK && /[;]/ {OK=0; }
OK          {print $3, $2;}
            {OK= 0;}
