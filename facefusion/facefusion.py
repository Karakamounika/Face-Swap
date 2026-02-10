#!/usr/bin/env python3

import os

os.environ['OMP_NUM_THREADS'] = '1'

from facefusion import core

if __name__ == '__main__':
	try:
		core.cli()
	except BaseException as _e:
		try:
			import traceback
			traceback.print_exc()
		except Exception:
			pass
		try:
			# also print SystemExit info if present
			print('Exit reason:', repr(_e))
		except Exception:
			pass
		try:
			input('Press Enter to exit...')
		except Exception:
			pass
