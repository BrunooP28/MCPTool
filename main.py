
import subprocess
import os
import sys
import time

from src.startup import Startup
from src.decoration.print_banner import print_banner
from src.utilities.check_utilities import CheckUtilities


if __name__ == '__main__':
    try:
        pickaxe_banner_name = (
            'pickaxe'
            if not CheckUtilities.check_termux()
            else 'pickaxe_termux'
        )

        if os.name == 'nt':
            subprocess.run(
                'title MCPTool / By @wrrulos',
                shell=True
            )

        print_banner(pickaxe_banner_name)
        time.sleep(1)

        Startup.run()

    except KeyboardInterrupt:
        sys.exit()
