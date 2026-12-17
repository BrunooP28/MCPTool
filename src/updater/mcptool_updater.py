
import requests
import sys
import time

from src.decoration.print_banner import print_banner
from src.managers.json_manager import JsonManager
from src.utilities.get_utilities import GetUtilities
from src.utilities.check_utilities import CheckUtilities


class MCPToolUpdater:

    UPDATE_URL = (
        'https://raw.githubusercontent.com/'
        'wrrulos/MCPTool/main/config/config.json'
    )

    @staticmethod
    def show_banner_update():
        """
        Display the update banner and check for updates.
        """
        try:
            update_banner_name = (
                'update'
                if not CheckUtilities.check_termux()
                else 'update_termux'
            )

            print_banner(
                update_banner_name,
                GetUtilities.get_translated_text(
                    ['banners', 'update', 'title']
                ),
                GetUtilities.get_translated_text(
                    ['banners', 'update', 'checkingUpdates']
                ),
                '', '', '', '', ''
            )

            time.sleep(1)

            if MCPToolUpdater.check_update():

                print_banner(
                    update_banner_name,
                    GetUtilities.get_translated_text(
                        ['banners', 'update', 'title']
                    ),
                    GetUtilities.get_translated_text(
                        ['banners', 'update', 'checkingUpdates']
                    ),
                    GetUtilities.get_translated_text(
                        ['banners', 'update', 'newVersion']
                    ),
                    '', '', '', ''
                )

                time.sleep(1)

                print_banner(
                    update_banner_name,
                    GetUtilities.get_translated_text(
                        ['banners', 'update', 'title']
                    ),
                    GetUtilities.get_translated_text(
                        ['banners', 'update', 'checkingUpdates']
                    ),
                    GetUtilities.get_translated_text(
                        ['banners', 'update', 'newVersion']
                    ),
                    GetUtilities.get_translated_text(
                        ['banners', 'update', 'url']
                    ),
                    '&a&lhttps://github.com/wrrulos/MCPTool',
                    ''
                )

                time.sleep(10)
                sys.exit()

            else:
                print_banner(
                    update_banner_name,
                    GetUtilities.get_translated_text(
                        ['banners', 'update', 'title']
                    ),
                    GetUtilities.get_translated_text(
                        ['banners', 'update', 'checkingUpdates']
                    ),
                    GetUtilities.get_translated_text(
                        ['banners', 'update', 'notFound']
                    ),
                    '', '', ''
                )

                time.sleep(2)

        except KeyboardInterrupt:
            return

        except Exception as e:
            print(f'\n[!] Update checker error: {e}')
            print('[!] Continuing MCPTool startup...')
            time.sleep(1)

    @staticmethod
    def check_update():
        """
        Compare the installed version with the latest remote version.
        """
        try:
            current_version = JsonManager.get('currentVersion')

            if not current_version:
                print('[!] Could not read the installed version.')
                return False

            latest_version = MCPToolUpdater.get_latest_version()

            if not latest_version:
                return False

            return str(current_version).strip() != str(
                latest_version
            ).strip()

        except Exception as e:
            print(f'[!] Update comparison failed: {e}')
            return False

    @staticmethod
    def get_latest_version():
        """
        Retrieve the latest version from GitHub safely.
        """

        try:
            response = requests.get(
                MCPToolUpdater.UPDATE_URL,
                timeout=10,
                headers={
                    'User-Agent': 'MCPTool-Updater',
                    'Accept': 'application/json'
                }
            )

            response.raise_for_status()

            data = response.json()

            if not isinstance(data, dict):
                raise ValueError('Invalid JSON configuration.')

            latest_version = data.get('currentVersion')

            if not isinstance(latest_version, str):
                raise ValueError(
                    'currentVersion is missing or invalid.'
                )

            latest_version = latest_version.strip()

            if not latest_version:
                raise ValueError('Empty version received.')

            return latest_version

        except requests.exceptions.Timeout:
            print('[!] GitHub update check timed out.')

        except requests.exceptions.ConnectionError:
            print('[!] Could not connect to GitHub.')

        except requests.exceptions.HTTPError as e:
            print(f'[!] GitHub HTTP error: {e}')

        except requests.exceptions.RequestException as e:
            print(f'[!] Network error: {e}')

        except (ValueError, TypeError) as e:
            print(f'[!] Invalid update configuration: {e}')

        except Exception as e:
            print(f'[!] Unexpected updater error: {e}')

        print('[!] Using installed version.')
        return JsonManager.get('currentVersion')
